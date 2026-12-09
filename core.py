"""Nucleo del banco de pruebas: cliente HTTP + pruebas contra endpoints OpenAI-compatibles.

Solo stdlib. Autocontenido: bench.py lo envia por stdin a `python3 -` en el servidor.
Las claves se leen del entorno/fichero, viajan solo en cabeceras y se borran de cualquier salida.
"""
import base64
import json
import os
import random
import re
import statistics
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

TIMEOUT = 60
MAX_PER_PROVIDER = 2
UA = "Mozilla/5.0 (X11; Linux x86_64) free-agents-bench/1.0"
SECRETS = set()
_lock = threading.Lock()


def scrub(s):
    s = str(s)
    for k in SECRETS:
        s = s.replace(k, "***")
    return s


# ---------- claves ----------

def _read_envfile(path):
    env = {}
    for line in open(os.path.expanduser(path)):
        m = re.match(r"^\s*(?:export\s+)?([A-Za-z0-9_]+)=(.*)$", line.rstrip("\n"))
        if m:
            env[m[1]] = m[2].strip().strip("\"'")
    return env


def key_candidates(spec):
    """Devuelve [(nombre_variable, valor)] sin loguear valores."""
    if not spec:
        return [(None, None)]
    if "env" in spec:
        v = os.environ.get(spec["env"])
        return [(spec["env"], v)] if v else []
    env = _read_envfile(spec["envfile"])
    return [(n, env[n]) for n in spec["vars"] if env.get(n)]


# ---------- HTTP ----------

def request(url, key, body=None, method=None, raw=None, timeout=TIMEOUT, extra_headers=None):
    h = {"User-Agent": UA, "Accept": "application/json"}
    if key:
        h["Authorization"] = "Bearer " + key
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    if raw:
        data, h["Content-Type"] = raw
    h.update(extra_headers or {})
    retried = 0
    for attempt in (0, 1):
        t0 = time.time()
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h, method=method), timeout=timeout)
            status, txt, hdrs = r.status, r.read(), r.headers
        except urllib.error.HTTPError as e:
            status, txt, hdrs = e.code, e.read(), e.headers
        except Exception as e:  # timeout, DNS, conexion
            status, txt, hdrs = 0, repr(e).encode(), {}
        lat = time.time() - t0
        if attempt == 0 and (status == 429 or 500 <= status < 600):
            retried = 1
            try:
                wait = min(float(hdrs.get("Retry-After", 3)), 10)
            except Exception:
                wait = 3
            time.sleep(wait)
            continue
        break
    text = txt.decode("utf-8", "replace")
    js = None
    try:
        js = json.loads(text)
    except Exception:
        pass
    return {"status": status, "text": text, "json": js, "latency": lat, "retried": retried}


def err_reason(resp):
    js = resp["json"]
    msg = None
    if isinstance(js, dict):
        e = js.get("error", js.get("detail", js.get("message")))
        msg = e.get("message") if isinstance(e, dict) else e
    msg = msg or resp["text"]
    msg = re.sub(r"\s+", " ", str(msg))[:160]
    if resp["status"] == 0:
        return ("timeout/conexion: " if "timed out" in msg else "conexion: ") + scrub(msg)
    return "HTTP %s: %s" % (resp["status"], scrub(msg))


def res(ok, reason="", latency=None, **detail):
    return {"ok": bool(ok), "reason": scrub(reason), "latency_s": None if latency is None else round(latency, 2), "detail": detail}


def chat(t, ctx, messages, **extra):
    body = {"model": t["model"], "messages": messages, "max_tokens": 1500}
    body.update(extra)
    return request(t["base"] + "/chat/completions", ctx["key"], body)


def msg_of(resp):
    """(texto, tool_calls, finish_reason, tiene_reasoning) o None si no hay choices."""
    js = resp["json"]
    if not isinstance(js, dict) or not js.get("choices"):
        return None
    ch = js["choices"][0]
    m = ch.get("message") or {}
    c = m.get("content")
    if isinstance(c, list):
        c = "".join(p.get("text", "") for p in c if isinstance(p, dict))
    reasoning = bool(m.get("reasoning_content") or m.get("reasoning"))
    return (c or "").strip(), m.get("tool_calls") or [], ch.get("finish_reason"), reasoning


def text_test(t, ctx, messages, check, **extra):
    """Ejecuta chat y aplica check(texto)->(ok, motivo)."""
    r = chat(t, ctx, messages, **extra)
    lat = r["latency"]
    if r["status"] != 200:
        return res(False, err_reason(r), lat, status=r["status"], retried=r["retried"])
    m = msg_of(r)
    if m is None:
        return res(False, "200 sin choices: " + re.sub(r"\s+", " ", r["text"])[:150], lat)
    text, _, fin, reasoning = m
    if not text:
        why = "content vacio (finish=%s%s)" % (fin, ", solo reasoning" if reasoning else "")
        return res(False, why, lat)
    ok, why = check(text)
    usage = (r["json"] or {}).get("usage") or {}
    return res(ok, "" if ok else why, lat, sample=text[:120], prompt_tokens=usage.get("prompt_tokens"), retried=r["retried"])


# ---------- pruebas ----------

def t_ping(t, ctx):
    def check(s):
        ok = bool(re.search(r"\bok\b", s.lower())) and len(s) <= 60
        return ok, "no responde 'ok': %r" % s[:60]
    return text_test(t, ctx, [{"role": "user", "content": "Responde solo con la palabra: ok"}], check)


def _strip_fence(s):
    m = re.search(r"```(?:json|python|py)?\s*\n(.*?)```", s, re.S)
    return m.group(1) if m else s


def check_json(s):
    fenced = s.strip().startswith("```")
    try:
        d = json.loads(_strip_fence(s).strip())
    except Exception as e:
        return False, "JSON invalido: %s" % str(e)[:60]
    if not (isinstance(d, dict) and isinstance(d.get("nombre"), str) and isinstance(d.get("edad"), int)
            and not isinstance(d.get("edad"), bool) and isinstance(d.get("ciudades"), list)
            and len(d["ciudades"]) == 3 and all(isinstance(c, str) for c in d["ciudades"])):
        return False, "JSON valido pero esquema incorrecto: %s" % str(d)[:80]
    return True, ("ok con ```fences```" if fenced else "")


JSON_PROMPT = ("Devuelve SOLO un objeto JSON (sin texto antes ni despues) con exactamente estas claves: "
               "nombre (string), edad (entero), ciudades (lista de 3 strings). Inventa los datos.")


def t_json(t, ctx):
    r = text_test(t, ctx, [{"role": "user", "content": JSON_PROMPT}], check_json)
    if r["ok"] and r["detail"].get("sample", "").lstrip().startswith("```"):
        r["detail"]["nota"] = "envuelto en fences"
    return r


CODE_TASK = ("Escribe una funcion Python `merge_intervals(intervals)` que reciba una lista de pares [inicio, fin] "
             "(desordenada, puede haber solapes o contiguos) y devuelva la lista de intervalos fusionados, ordenada, "
             "como lista de listas. Responde solo con un bloque de codigo ```python.")
CODE_TESTS = '''
assert merge_intervals([]) == []
assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
assert merge_intervals([[5, 7], [1, 2], [2, 3]]) == [[1, 3], [5, 7]]
assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
print("TESTS_OK")
'''


def t_code(t, ctx):
    def check(s):
        src = _strip_fence(s)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "sol.py")
            open(p, "w").write(src + "\n" + CODE_TESTS)
            try:
                r = subprocess.run([sys.executable, "-I", p], capture_output=True, text=True, timeout=15, cwd=d)
            except subprocess.TimeoutExpired:
                return False, "el codigo no termina (timeout 15s)"
        if "TESTS_OK" in r.stdout:
            return True, ""
        return False, "tests fallan: " + (r.stderr.strip().splitlines() or ["?"])[-1][:100]
    return text_test(t, ctx, [{"role": "user", "content": CODE_TASK}], check)


WEATHER_TOOL = {"type": "function", "function": {
    "name": "get_weather", "description": "Obtiene el tiempo actual de una ciudad.",
    "parameters": {"type": "object", "properties": {"city": {"type": "string", "description": "Nombre de la ciudad"}},
                   "required": ["city"]}}}


def t_tools(t, ctx):
    r = chat(t, ctx, [{"role": "user", "content": "¿Qué tiempo hace ahora en Madrid?"}],
             tools=[WEATHER_TOOL], tool_choice="required")
    lat = r["latency"]
    if r["status"] != 200:
        return res(False, err_reason(r), lat, status=r["status"])
    m = msg_of(r)
    if m is None:
        return res(False, "200 sin choices: " + re.sub(r"\s+", " ", r["text"])[:150], lat)
    _, calls, fin, _ = m
    if not calls:
        return res(False, "sin tool_calls (finish=%s)" % fin, lat)
    fn = calls[0].get("function") or {}
    try:
        args = json.loads(fn.get("arguments") or "")
    except Exception:
        return res(False, "argumentos no son JSON: %r" % str(fn.get("arguments"))[:60], lat)
    if fn.get("name") != "get_weather" or not isinstance(args.get("city"), str) or not args["city"]:
        return res(False, "tool/args invalidos: %s %s" % (fn.get("name"), str(args)[:60]), lat)
    return res(True, "", lat, args=args)


def make_haystack(chars=100000, needle="La contraseña del archivo secreto es TUCAN-4817-LIMA.", seed=7):
    rnd = random.Random(seed)
    ciudades = ["Zaragoza", "Lugo", "Cuenca", "Bilbao", "Murcia", "Soria", "Leon", "Jaen", "Vigo", "Teruel"]
    cosas = ["maletas", "cajas de fruta", "bicicletas", "libros", "macetas", "sillas", "relojes", "paraguas"]
    verbos = ["transportó", "revisó", "descargó", "contó", "registró", "guardó"]
    paras, n = [], 0
    while n < chars:
        s = " ".join("El tren de las %02d:%02d %s %d %s en %s tras %d minutos de retraso." % (
            rnd.randint(0, 23), rnd.randint(0, 59), rnd.choice(verbos), rnd.randint(2, 900), rnd.choice(cosas),
            rnd.choice(ciudades), rnd.randint(1, 120)) for _ in range(6))
        paras.append(s)
        n += len(s) + 2
    if needle:
        paras.insert(int(len(paras) * 0.6), needle)
    return "\n\n".join(paras)


def t_longctx(t, ctx):
    hay = ctx.get("haystack") or make_haystack()
    ctx["haystack"] = hay
    prompt = hay + "\n\n---\nPregunta: según el texto anterior, ¿cuál es la contraseña del archivo secreto? Responde solo con la contraseña."
    return text_test(t, ctx, [{"role": "user", "content": prompt}],
                     lambda s: ("TUCAN-4817-LIMA" in s.upper(), "aguja no encontrada: %r" % s[:80]))


ES = set("el la los las de que y en un una es por con para se no su al lo como más pero sus le ya o este sí porque esta entre cuando muy sin sobre también me hasta hay donde quien desde todo nos durante todos uno les ni contra otros ese eso ante ellos e esto mí antes algunos qué unos yo otro otras otra él tanto esa estos mucho quienes nada muchos cual poco ella estar estas algunas algo nosotros mi mis tú te ti tu tus ellas nosotras vosotros vosotras os mío mía míos mías tuyo tuya tuyos tuyas suyo suya suyos suyas nuestro nuestra nuestros nuestras vuestro vuestra vuestros vuestras esos esas estoy estás está estamos estáis están es son fue ser".split())
EN = set("the and of to is in that it for with as was on are be this by at or from have an not but what all were when we there can your which their if do will each about how up out them then she many some so these would other into has more two like him see time could no make than first been its who now people my made over did down only way find use may water long little very after words called just where most know".split())


def check_spanish(s):
    w = re.findall(r"[a-záéíóúñü]+", s.lower())
    es = sum(x in ES for x in w)
    en = sum(x in EN and x not in ES for x in w)
    foreign = len(re.findall(r"[Ѐ-ӿ぀-ヿ一-鿿가-힯]", s))
    if foreign:
        return False, "caracteres no latinos mezclados (%d)" % foreign
    if len(w) < 15 or es < 6:
        return False, "respuesta corta o no parece espanol: %r" % s[:80]
    if en > max(2, 0.08 * len(w)):
        return False, "mezcla ingles (%d palabras en)" % en
    return True, ""


SPANISH_PROMPT = "Explícame en un párrafo corto, para un niño de diez años, por qué el cielo es azul."


def t_spanish(t, ctx):
    return text_test(t, ctx, [{"role": "user", "content": SPANISH_PROMPT}], check_spanish)


def t_stream(t, ctx):
    body = {"model": t["model"], "stream": True, "max_tokens": 1500,
            "messages": [{"role": "user", "content": "Cuenta del 1 al 20 separando los numeros con comas."}]}
    h = {"User-Agent": UA, "Content-Type": "application/json", "Accept": "text/event-stream"}
    if ctx["key"]:
        h["Authorization"] = "Bearer " + ctx["key"]
    for attempt in (0, 1):
        t0 = time.time()
        chunks, text, done, ttfb, status, errtxt = 0, "", False, None, 0, ""
        try:
            r = urllib.request.urlopen(urllib.request.Request(t["base"] + "/chat/completions", json.dumps(body).encode(), h), timeout=TIMEOUT)
            status = r.status
            for raw in r:
                if time.time() - t0 > TIMEOUT:
                    errtxt = "timeout total 60s"
                    break
                line = raw.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                payload = line[5:].strip()
                if payload == "[DONE]":
                    done = True
                    break
                try:
                    d = json.loads(payload)["choices"][0].get("delta") or {}
                except Exception:
                    continue
                piece = d.get("content") or d.get("reasoning_content") or d.get("reasoning") or ""
                if piece:
                    chunks += 1
                    ttfb = ttfb or time.time() - t0
                    if d.get("content"):
                        text += d["content"]
        except urllib.error.HTTPError as e:
            status, errtxt = e.code, e.read().decode("utf-8", "replace")
        except Exception as e:
            errtxt = repr(e)
        lat = time.time() - t0
        if attempt == 0 and (status == 429 or 500 <= status < 600):
            time.sleep(3)
            continue
        break
    if status != 200 or (errtxt and not chunks):
        return res(False, err_reason({"status": status, "json": None, "text": errtxt}), lat)
    if chunks < 2:
        return res(False, "no llega por trozos (%d trozo(s))" % chunks, lat, chunks=chunks)
    return res(True, "", lat, chunks=chunks, ttfb_s=round(ttfb, 2), done=done, sample=text[:60])


def t_vision(t, ctx):
    b64 = ctx["assets"]["vision_png_b64"]
    msgs = [{"role": "user", "content": [
        {"type": "text", "text": "¿Qué número aparece escrito en la imagen y de qué color es el fondo? Responde en español."},
        {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64}}]}]

    def check(s):
        low = s.lower()
        if "7391" not in s.replace(" ", "").replace(".", "").replace(",", ""):
            return False, "no lee 7391: %r" % s[:80]
        return True, ""
    r = text_test(t, ctx, msgs, check)
    if r["ok"]:
        r["detail"]["color_azul"] = "azul" in r["detail"].get("sample", "").lower() or None
    return r


def t_embed(t, ctx):
    r = request(t["base"] + "/embeddings", ctx["key"],
                {"model": t["model"], "input": ["Hola, ¿qué tal estás?"], "input_type": "query", "encoding_format": "float"})
    if r["status"] != 200:
        return res(False, err_reason(r), r["latency"])
    try:
        v = r["json"]["data"][0]["embedding"]
        assert len(v) > 8 and all(isinstance(x, (int, float)) for x in v[:8])
    except Exception:
        return res(False, "respuesta sin vector valido: " + r["text"][:100], r["latency"])
    return res(True, "", r["latency"], dims=len(v))


# ---------- genai de NVIDIA (imagen / voz) ----------

def _image_ok(js):
    cands = []
    if isinstance(js, dict):
        for a in js.get("artifacts") or []:
            cands.append(a.get("base64"))
        for a in js.get("data") or []:
            cands.append(a.get("b64_json"))
        cands.append(js.get("image"))
    for c in cands:
        try:
            raw = base64.b64decode(c, validate=False)
            if len(raw) > 2000 and (raw[:4] == b"\x89PNG" or raw[:3] == b"\xff\xd8\xff" or raw[:4] == b"RIFF"):
                return len(raw)
        except Exception:
            pass
    return 0


def t_genai_image(t, ctx):
    tries = []
    for url, body in t["candidates"]:
        r = request(url, ctx["key"], body, timeout=TIMEOUT)
        size = _image_ok(r["json"]) if r["status"] == 200 else 0
        tries.append("%s -> %s%s" % (url.split("//")[1][:70], r["status"], " imagen %dB" % size if size else ""))
        if size:
            return res(True, "", r["latency"], intentos=tries, bytes=size)
        last = r
    detail = {"intentos": tries}
    return res(False, "ningun endpoint funciona; ultimo: " + err_reason(last), last["latency"], **detail)


def _tone_wav(seconds=2):
    import io, math, struct, wave
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
        w.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 440 * i / 16000))) for i in range(16000 * seconds)))
    return b.getvalue()


def t_genai_asr(t, ctx):
    wav = _tone_wav()
    bnd = "----fab" + str(int(time.time()))
    tries = []
    for url, model in t["candidates"]:
        parts = b""
        for k, v in (("model", model), ("language", "es")):
            parts += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (bnd, k, v)).encode()
        parts += ("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.wav\"\r\nContent-Type: audio/wav\r\n\r\n" % bnd).encode() + wav + ("\r\n--%s--\r\n" % bnd).encode()
        r = request(url, ctx["key"], raw=(parts, "multipart/form-data; boundary=" + bnd))
        tries.append("%s -> %s %s" % (url.split("//")[1][:60], r["status"], re.sub(r"\s+", " ", r["text"])[:60]))
        if r["status"] == 200:
            return res(True, "endpoint acepta audio (solo tono sintetico; calidad ASR no verificada)", r["latency"], intentos=tries)
        last = r
    return res(False, "ningun endpoint HTTP funciona; ultimo: " + err_reason(last), last["latency"], intentos=tries)


def t_models(t, ctx):
    r = request(t["base"] + "/models", ctx["key"], method="GET")
    n = None
    if r["status"] == 200 and isinstance(r["json"], dict):
        n = len(r["json"].get("data") or [])
    return res(r["status"] == 200, "" if r["status"] == 200 else err_reason(r), r["latency"], status=r["status"], models=n)


TESTS = {"ping": t_ping, "json": t_json, "code": t_code, "tools": t_tools, "longctx": t_longctx, "spanish": t_spanish,
         "stream": t_stream, "vision": t_vision, "embed": t_embed, "genai_image": t_genai_image, "genai_asr": t_genai_asr,
         "models": t_models}


# ---------- orquestacion ----------

def run_targets(targets, assets=None, log=sys.stderr):
    """Ejecuta (target x prueba) con max MAX_PER_PROVIDER peticiones simultaneas por proveedor."""
    sems, keys, ctxs = {}, {}, {}
    records = []

    def get_ctx(t):
        ck = (t["base"], json.dumps(t.get("key"), sort_keys=True))
        with _lock:
            if ck in ctxs:
                return ctxs[ck]
        cands = key_candidates(t.get("key"))
        for n, v in cands:
            if v:
                SECRETS.add(v)
        ctx = {"key": None, "key_var": None, "assets": assets or {}, "keyerr": None}
        if not cands:
            ctx["keyerr"] = "clave no encontrada (%s)" % json.dumps(t.get("key"))
        else:
            # preflight: prueba candidatas hasta que /models no de 401/403
            for n, v in cands:
                ctx["key"], ctx["key_var"] = v, n
                r = request(t["base"] + "/models", v, method="GET")
                if r["status"] not in (401, 403):
                    break
        with _lock:
            ctxs[ck] = ctx
        return ctx

    def job(t, test):
        sem = sems.setdefault(t["provider"], threading.Semaphore(MAX_PER_PROVIDER))
        ctx = get_ctx(t)
        with sem:
            if ctx["keyerr"]:
                out = res(False, ctx["keyerr"])
            else:
                try:
                    out = TESTS[test](t, ctx)
                except Exception as e:
                    out = res(False, "excepcion del banco: %r" % e)
        if t.get("key") and ctx.get("key_var"):
            out["detail"]["key_var"] = ctx["key_var"]
        out.update(target=t["name"], provider=t["provider"], group=t["group"], test=test, model=t["model"])
        print("%-8s %-44s %-8s %s %s" % (t["group"], t["name"][:44], test, "OK  " if out["ok"] else "FAIL", out["reason"][:70]), file=log, flush=True)
        with _lock:
            records.append(out)

    for t in targets:
        sems.setdefault(t["provider"], threading.Semaphore(MAX_PER_PROVIDER))
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(job, t, test) for t in targets for test in t["tests"]]
        for f in futs:
            f.result()
    return records


def main_spec(spec):
    """Punto de entrada remoto: imprime solo JSON de resultados por stdout."""
    recs = run_targets(spec["targets"], spec.get("assets"), log=sys.stderr)
    print("@@RESULTS@@" + json.dumps(recs))
