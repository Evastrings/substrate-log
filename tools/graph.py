#!/usr/bin/env python3
"""graph.py: mastery gating + spaced review over graph.yaml / progress.yaml.

  python tools/graph.py validate            check the graph (unknown ids, cycles)
  python tools/graph.py frontier [--track]  what you are allowed to work on now
  python tools/graph.py start LA            begin a node (refuses if prereqs unmastered)
  python tools/graph.py gate LA L1 --evidence "notes + 8/8 closed-book, commit abc123"
  python tools/graph.py gate LA L2 --evidence "tests pass, parity with numpy, commit abc123"
  python tools/graph.py gate LA L3 --evidence "twist: ..."   (>= 3 days after L2) -> MASTERED
  python tools/graph.py due                 reviews due today
  python tools/graph.py review LA 0-3       score a review (>=2 advances, <=1 sets back two steps)
  python tools/graph.py place LA CALC       diagnostic placement: mastered, first review tomorrow
  python tools/graph.py show LA
  python tools/graph.py mermaid > GRAPH.md  colored diagram (GitHub renders it)
  python tools/graph.py lockcheck           for pre-commit: fail if staged files touch an unstarted node
Requires: pip install pyyaml
"""
import argparse, datetime as dt, subprocess, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
GRAPH, PROG = ROOT / "graph.yaml", ROOT / "progress.yaml"
TODAY = dt.date.today()


def load():
    g = yaml.safe_load(GRAPH.read_text())
    p = (yaml.safe_load(PROG.read_text()) if PROG.exists() else None) or {}
    p.setdefault("nodes", {})
    p.setdefault("overrides", [])
    return g, p


def save(p):
    PROG.write_text(yaml.safe_dump(p, sort_keys=False, default_flow_style=False))


def d(x):
    return x if isinstance(x, dt.date) else dt.date.fromisoformat(str(x))


def status(p, n):
    return p["nodes"].get(n, {}).get("status", "none")


def missing(g, p, n):
    return [q for q in g["nodes"][n].get("needs", []) if status(p, q) != "mastered"]


def due_date(g, step):
    iv = g["meta"]["intervals_days"]
    return str(TODAY + dt.timedelta(days=iv[min(step, len(iv) - 1)]))


def need(g, n):
    if n not in g["nodes"]:
        sys.exit(f"unknown node {n}")


def cmd_validate(g, p, a):
    ns, bad = g["nodes"], 0
    for n, v in ns.items():
        for q in v.get("needs", []) + v.get("covers", []):
            if q not in ns:
                print(f"{n}: unknown reference {q}"); bad += 1
        for q in v.get("covers", []):
            if q not in v.get("needs", []):
                print(f"{n}: covers {q} but does not need it"); bad += 1
    state = {}
    def visit(n, path):
        nonlocal bad
        if state.get(n) == 2: return
        if state.get(n) == 1:
            print("cycle:", " -> ".join(path + [n])); bad += 1; return
        state[n] = 1
        for q in ns[n].get("needs", []):
            if q in ns: visit(q, path + [n])
        state[n] = 2
    for n in ns: visit(n, [])
    print(f"{len(ns)} nodes, {bad} problems")
    return 1 if bad else 0


def cmd_frontier(g, p, a):
    for n, v in g["nodes"].items():
        if status(p, n) == "mastered" or missing(g, p, n):
            continue
        if a.track and v["track"] not in ("core", a.track):
            continue
        s = status(p, n)
        print(f"{n:13} {'in progress' if s != 'none' else 'READY':12} [{v['track']}] {v['name']}")


def cmd_start(g, p, a):
    need(g, a.node)
    m = missing(g, p, a.node)
    if m and not a.override:
        sys.exit(f"BLOCKED: master these first: {', '.join(m)}  (or --override 'reason', which is logged)")
    if m:
        p["overrides"].append({"node": a.node, "date": str(TODAY), "missing": m, "reason": a.override})
    p["nodes"].setdefault(a.node, {}).update(status="learning", started=str(TODAY))
    save(p); print(f"{a.node}: learning")


def credit(g, p, n):
    for c in g["nodes"][n].get("covers", []):
        if status(p, c) == "mastered":
            r = p["nodes"][c]
            r["step"] = min(r.get("step", 0) + 1, len(g["meta"]["intervals_days"]) - 1)
            r["due"] = due_date(g, r["step"])
            print(f"  implicit review credit -> {c} (next due {r['due']})")


def cmd_gate(g, p, a):
    need(g, a.node)
    if missing(g, p, a.node) and status(p, a.node) == "none":
        sys.exit("start the node first (prereqs unmet)")
    r = p["nodes"].setdefault(a.node, {"status": "learning"})
    gates = r.setdefault("gates", {})
    if a.level == "L3":
        if "L1" not in gates or "L2" not in gates:
            sys.exit("L3 needs L1 and L2 first")
        gap = (TODAY - d(gates["L2"]["date"])).days
        if gap < g["meta"]["l3_min_gap_days"]:
            sys.exit(f"L3 must be >= {g['meta']['l3_min_gap_days']} days after L2 (it is {gap}); come back later")
    gates[a.level] = {"date": str(TODAY), "evidence": a.evidence}
    if a.level == "L3":
        r.update(status="mastered", step=1, last=str(TODAY), due=due_date(g, 1))
        print(f"{a.node}: MASTERED. first review {r['due']}"); credit(g, p, a.node)
    elif "L1" in gates and "L2" in gates:
        r["status"] = "provisional"; print(f"{a.node}: provisional. L3 opens in {g['meta']['l3_min_gap_days']} days")
    else:
        print(f"{a.node}: {a.level} recorded")
    save(p)


def cmd_due(g, p, a):
    rows = [(r["due"], n) for n, r in p["nodes"].items() if r.get("status") == "mastered" and d(r["due"]) <= TODAY]
    for due, n in sorted(rows):
        print(f"{n:13} due {due}  step {p['nodes'][n].get('step', 0)}  {g['nodes'][n]['name']}")
    if not rows: print("nothing due")


def cmd_review(g, p, a):
    r = p["nodes"].get(a.node)
    if not r or r.get("status") != "mastered": sys.exit("only mastered nodes are reviewed")
    top = len(g["meta"]["intervals_days"]) - 1
    if a.score >= 2: r["step"] = min(r.get("step", 0) + 1, top)
    else:
        r["step"] = max(r.get("step", 0) - 2, 0)
        print("set back. remediate the weakest prerequisite:", ", ".join(g["nodes"][a.node].get("needs", [])) or "none")
    r["last"], r["due"] = str(TODAY), due_date(g, r["step"])
    save(p); print(f"{a.node}: next review {r['due']} (step {r['step']})")


def cmd_place(g, p, a):
    for n in a.nodes:
        need(g, n)
        p["nodes"][n] = {"status": "mastered", "placed": True, "step": 0, "last": str(TODAY),
                         "due": str(TODAY + dt.timedelta(days=1))}
    save(p); print("placed:", ", ".join(a.nodes), "(confirm with reviews tomorrow)")


def cmd_show(g, p, a):
    need(g, a.node); v = g["nodes"][a.node]
    print(f"{a.node}: {v['name']} [{v['track']}, conf {v['conf']}]\nneeds: {v.get('needs', [])}"
          f"\nmissing: {missing(g, p, a.node)}\ngate: {v['gate']}\nprogress: {p['nodes'].get(a.node, 'none')}")


def cmd_mermaid(g, p, a):
    ns = g["nodes"]
    print("```mermaid\nflowchart TD")
    for n, v in ns.items():
        print(f'  {n}["{n}: {v["name"]}"]')
    for n, v in ns.items():
        for q in v.get("needs", []): print(f"  {q} --> {n}")
    print("  classDef mastered fill:#2da44e,color:#fff\n  classDef active fill:#d4a72c,color:#000"
          "\n  classDef ready fill:#0969da,color:#fff\n  classDef locked fill:#6e7781,color:#fff\n  classDef guess stroke-dasharray:5 3")
    for n, v in ns.items():
        s = status(p, n)
        cls = "mastered" if s == "mastered" else "active" if s != "none" else "ready" if not missing(g, p, n) else "locked"
        print(f"  class {n} {cls}" + (f"\n  class {n} guess" if v["conf"] == "G" else ""))
    print("```")


def cmd_lockcheck(g, p, a):
    files = subprocess.run(["git", "diff", "--cached", "--name-only"], capture_output=True, text=True, cwd=ROOT).stdout.split()
    bad = 0
    for n, v in g["nodes"].items():
        path = v.get("path")
        if path and any(f.startswith(path + "/") for f in files) and status(p, n) == "none":
            print(f"commit touches {path}/ but {n} is not started (run: graph.py start {n})"); bad += 1
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("validate", "due", "mermaid", "lockcheck"): sp.add_parser(name)
    f = sp.add_parser("frontier"); f.add_argument("--track")
    s = sp.add_parser("start"); s.add_argument("node"); s.add_argument("--override")
    gt = sp.add_parser("gate"); gt.add_argument("node"); gt.add_argument("level", choices=["L1", "L2", "L3"]); gt.add_argument("--evidence", required=True)
    r = sp.add_parser("review"); r.add_argument("node"); r.add_argument("score", type=int, choices=[0, 1, 2, 3])
    pl = sp.add_parser("place"); pl.add_argument("nodes", nargs="+")
    sh = sp.add_parser("show"); sh.add_argument("node")
    a = ap.parse_args(); g, p = load()
    sys.exit(globals()["cmd_" + a.cmd](g, p, a) or 0)


if __name__ == "__main__":
    main()
