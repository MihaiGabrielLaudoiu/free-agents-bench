"""Prueba 9: agente real con `opencode run` en un directorio temporal; se verifica ejecutando el test."""
import glob
import os
import re
import subprocess
import sys
import tempfile
import time

TASK = ("Crea un archivo fizzbuzz.py con una funcion fizzbuzz(n) y un archivo test_fizzbuzz.py con tests unittest "
        "(stdlib) que pasen. No instales nada.")
AGENT_TIMEOUT = 300


def _opencode(model, msg, cwd, timeout):
    t0 = time.time()
    try:
        r = subprocess.run(["opencode", "run", "--auto", "--dir", cwd, "-m", model, msg], cwd=cwd, capture_output=True, text=True,
                           timeout=timeout, stdin=subprocess.DEVNULL, env=dict(os.environ, PWD=cwd))
        return r.returncode, r.stdout + r.stderr, time.time() - t0
    except subprocess.TimeoutExpired as e:
        return None, (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or ""), time.time() - t0


def _clean(s):
    return re.sub(r"\s+", " ", re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", s)).strip()


def run_ping(model):
    with tempfile.TemporaryDirectory() as d:
        rc, out, lat = _opencode(model, "Responde solo con la palabra: ok", d, 90)
    o = _clean(out)
    ok = rc == 0 and bool(re.search(r"\bok\b", o.lower()))
    why = "" if ok else ("timeout 90s" if rc is None else "rc=%s: %s" % (rc, o[-150:]))
    return ok, why, lat


def run_agent(model):
    with tempfile.TemporaryDirectory() as d:
        rc, out, lat = _opencode(model, TASK, d, AGENT_TIMEOUT)
        if rc is None:
            return False, "timeout %ss" % AGENT_TIMEOUT, lat
        if not os.path.exists(os.path.join(d, "fizzbuzz.py")):
            return False, "no creo fizzbuzz.py (rc=%s): %s" % (rc, _clean(out)[-150:]), lat
        tests = glob.glob(os.path.join(d, "test*.py"))
        if not tests:
            return False, "no creo ningun test*.py", lat
        r = subprocess.run([sys.executable, "-I", "-m", "unittest", "discover", "-s", d, "-t", d],
                           capture_output=True, text=True, timeout=60, cwd=d)
        last = (r.stderr.strip().splitlines() or ["?"])[-1]
        if r.returncode != 0 or "OK" not in last:
            return False, "el test no pasa: " + last[:120], lat
        # evita tests vacios: debe haber al menos 1 test ejecutado
        m = re.search(r"Ran (\d+) test", r.stderr)
        if not m or int(m[1]) < 1:
            return False, "0 tests ejecutados", lat
        return True, "", lat


def run_models(models, log=sys.stderr, workers_per_provider=2):
    """Devuelve registros en el formato de core. Max 2 opencode simultaneos por proveedor."""
    import threading
    from concurrent.futures import ThreadPoolExecutor
    sems, recs, lock = {}, [], threading.Lock()
    for m in models:
        sems.setdefault(m.split("/")[0], threading.Semaphore(workers_per_provider))

    def job(m, test, fn):
        with sems[m.split("/")[0]]:
            try:
                ok, why, lat = fn(m)
            except Exception as e:
                ok, why, lat = False, "excepcion: %r" % e, None
        rec = {"target": "opencode:" + m, "provider": "opencode", "group": "opencode", "test": test, "model": m,
               "ok": ok, "reason": why, "latency_s": None if lat is None else round(lat, 2), "detail": {}}
        print("%-8s %-44s %-8s %s %s" % ("opencode", m[:44], test, "OK  " if ok else "FAIL", why[:70]), file=log, flush=True)
        with lock:
            recs.append(rec)

    with ThreadPoolExecutor(max_workers=6) as ex:
        fs = [ex.submit(job, m, "ping_opencode", run_ping) for m in models] + [ex.submit(job, m, "agent", run_agent) for m in models]
        for f in fs:
            f.result()
    return recs
