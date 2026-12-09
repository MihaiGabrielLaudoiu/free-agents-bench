#!/usr/bin/env python3
"""Banco de pruebas de modelos/agentes gratis. Uso: python3 bench.py [--phase local|server|agents|all] [--only TEXTO]"""
import argparse
import base64
import json
import os
import subprocess
import sys
import threading
import time

import agent
import core
import report
import targets

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results.json")  # datos en bruto: no se publican
SSH_HOST = os.environ.get("BENCH_SSH_HOST", "")  # p. ej. usuario@tu-servidor; vacio = no ejecutar la fase server


def assets():
    with open(os.path.join(HERE, "assets", "vision.png"), "rb") as f:
        return {"vision_png_b64": base64.b64encode(f.read()).decode()}


def run_server(tl, a):
    """Ejecuta core.py en el servidor via ssh (stdin); las claves nunca salen de alli."""
    spec = {"targets": tl, "assets": a}
    prog = open(os.path.join(HERE, "core.py")).read() + "\nimport json as _j\nmain_spec(_j.loads(%r))\n" % json.dumps(spec)
    p = subprocess.run(["ssh", "-o", "BatchMode=yes", SSH_HOST, "python3", "-"], input=prog, capture_output=True, text=True, timeout=3600)
    sys.stderr.write(p.stderr)
    for line in p.stdout.splitlines():
        if line.startswith("@@RESULTS@@"):
            return json.loads(line[11:])
    raise RuntimeError("ssh sin resultados (rc=%s): %s" % (p.returncode, p.stderr[-300:]))


def load():
    try:
        return json.load(open(RESULTS))
    except Exception:
        return {"records": []}


def save(recs, extra=None):
    d = load()
    d.setdefault("extra", {}).update(extra or {})
    new = {(r["target"], r["test"]) for r in recs}
    d["records"] = [r for r in d["records"] if (r["target"], r["test"]) not in new] + recs
    d["meta"] = {"updated": time.strftime("%Y-%m-%d %H:%M:%S"), "timeout_s": core.TIMEOUT, "max_per_provider": core.MAX_PER_PROVIDER}
    json.dump(d, open(RESULTS, "w"), indent=1, ensure_ascii=False)
    os.makedirs(os.path.join(HERE, "docs"), exist_ok=True)
    report.write(d, os.path.join(HERE, "docs", "RESULTS.md"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", default="all", choices=["all", "local", "server", "agents"])
    ap.add_argument("--only", default="", help="filtra por subcadena del nombre del objetivo")
    args = ap.parse_args()
    keep = lambda t: args.only in t["name"]
    a = assets()
    if args.phase in ("all", "local"):
        tl = [t for t in targets.omniroute() + targets.nvidia() if keep(t)]
        save(core.run_targets(tl, a))
    out = {}

    def srv():
        tl = [t for t in targets.server() if keep(t)] if SSH_HOST else []
        out["server"] = run_server(tl, a) if tl else []

    def ag():
        ms = [m for m in targets.OPENCODE if args.only in m]
        out["agents"] = agent.run_models(ms) if ms else []

    th = []
    if args.phase in ("all", "server"):
        th.append(threading.Thread(target=srv))
    if args.phase in ("all", "agents"):
        th.append(threading.Thread(target=ag))
    for t in th:
        t.start()
    for t in th:
        t.join()
    if "server" in out:
        save(out["server"])
    if "agents" in out:
        save(out["agents"])


if __name__ == "__main__":
    main()
