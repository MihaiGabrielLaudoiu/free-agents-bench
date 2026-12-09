"""Genera docs/RESULTS.md a partir de results.json (solo grupos de catalogo, sin pruebas de bots propios)."""
import json
import re
import statistics
from collections import OrderedDict

ORDER = ["models", "ping", "json", "code", "tools", "longctx", "spanish", "stream", "vision", "embed",
         "genai_image", "genai_asr", "ping_opencode", "agent"]
GROUPS = {"omniroute": "A) OmniRoute local", "nvidia": "B) NVIDIA directa", "opencode": "C) OpenCode (agente real)",
          "server": "D) Claves directas de proveedores (desde un servidor propio)"}

NOTES = """## Notas

- `/models` responde 200 en varias claves probadas: **200 en /models no implica que el chat funcione**.
- Varios proveedores devuelven 402 (sin saldo o sin suscripcion API) o 404 (modelo archivado): se registran como FAIL con su motivo.
- Errores de cola o 503 del router se reintentan una vez; los que persisten quedan como FAIL.
- OpenCode: algunos modelos gratuitos no figuran en `opencode models` y fallan con error de servidor.
- Limitaciones: los modelos de cada proveedor son una muestra del catalogo, no el catalogo completo. Los resultados son una foto de un dia concreto.
"""

REDACT = [
    (re.compile(r"org_[A-Za-z0-9]+"), "org_<REDACTED>"),
    (re.compile(r"https?://[^\s)\"'`]+"), "<URL>"),
    (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b"), "<IP>"),
]


def redact(s):
    for rx, rep in REDACT:
        s = rx.sub(rep, s)
    return s


def cell(r):
    if r is None:
        return "·"
    lat = "" if r["latency_s"] is None else " %.1fs" % r["latency_s"]
    return ("OK" if r["ok"] else "FAIL") + lat


def verdict(rs):
    scored = [r for r in rs if r["test"] != "models"]
    if not scored:
        return None
    ok = sum(r["ok"] for r in scored)
    fails = [r["test"] for r in scored if not r["ok"]]
    ping = next((r for r in scored if r["test"] in ("ping", "ping_opencode", "embed", "genai_image", "genai_asr")), None)
    ratio = ok / len(scored)
    if ping is not None and not ping["ok"] and ok == 0:
        v = "NO USAR"
    elif ratio >= 0.85:
        v = "USAR"
    elif ratio >= 0.5:
        v = "USAR CON CAUTELA"
    else:
        v = "NO USAR"
    if fails and v != "NO USAR":
        v += " (falla: %s)" % ", ".join(fails)
    return ok, len(scored), v


def write(data, path):
    by = OrderedDict()
    for r in data["records"]:
        if r["group"] not in GROUPS:
            continue
        by.setdefault(r["group"], OrderedDict()).setdefault(r["target"], []).append(r)
    L = ["# Resultados — free-agents-bench", "",
         "Generado: %s · timeout %ss por llamada · max %s peticiones simultaneas por proveedor · 1 reintento ante 429/5xx" % (
             data["meta"]["updated"], data["meta"]["timeout_s"], data["meta"]["max_per_provider"]), "",
         "Celdas: `OK <latencia>` / `FAIL <latencia>` / `·` = no aplica. Latencia = de la llamada de esa prueba.", ""]
    summary = []
    for g in GROUPS:
        if g not in by:
            continue
        tests = [t for t in ORDER if any(r["test"] == t for ts in by[g].values() for r in ts)]
        L += ["## " + GROUPS[g], "", "| objetivo | " + " | ".join(tests) + " |", "|---|" + "---|" * len(tests)]
        for name, rs in by[g].items():
            d = {r["test"]: r for r in rs}
            L.append("| `%s` | " % name + " | ".join(cell(d.get(t)) for t in tests) + " |")
            v = verdict(rs)
            if v:
                lats = [r["latency_s"] for r in rs if r["ok"] and r["latency_s"] is not None and r["test"] != "models"]
                summary.append((name, v, statistics.median(lats) if lats else None))
        L.append("")
        fails = [r for rs in by[g].values() for r in rs if not r["ok"]]
        if fails:
            L += ["<details><summary>Motivos de fallo (%d)</summary>" % len(fails), "", "| objetivo | prueba | motivo |", "|---|---|---|"]
            L += ["| `%s` | %s | %s |" % (r["target"], r["test"], redact((r["reason"] or "?").replace("|", "\\|")[:160])) for r in fails]
            L += ["", "</details>", ""]
    L += ["## Resumen usar / no usar", "", "| modelo | pruebas OK de N | latencia mediana (OK) | veredicto |", "|---|---|---|---|"]
    for name, (ok, n, v), med in summary:
        L.append("| `%s` | %d de %d | %s | %s |" % (name, ok, n, "—" if med is None else "%.1fs" % med, v))
    L += ["", NOTES]
    open(path, "w").write("\n".join(L) + "\n")
