"""Table IV: 7-day simulation on exam week (cap 6h, GA vs exact each day). Run once, then freeze."""
from gawain.loader import load_tasks
from gawain.simulate import simulate

CAP, DAYS = 6, 7
log = simulate(load_tasks("data/exam_week.json"), CAP, DAYS, seed=0)
L = ["| Day | Hours planned | GA fitness | Exact best | Match | Work left before plan (h) |",
     "| --- | --- | --- | --- | --- | --- |"]
dropped = []
for d in log:
    p = d["plan"]
    ok = "n/a" if d["exact"] is None else ("yes" if abs(d["exact"] - p["fitness"]) < 1e-6 else "NO")
    ex = "n/a" if d["exact"] is None else f"{d['exact']:.4f}"
    L.append(f"| {d['day']} | {p['total_hours']:g} | {p['fitness']:.4f} | {ex} | {ok} | {d['remaining']:g} |")
    dropped += [(d["day"], n) for n in d["dropped"]]
table = "\n".join(L)
extra = "\n".join(f"- Day {day}: dropped (deadline passed): {n}" for day, n in dropped)
print(table); print(extra)
open("docs/table4.md", "w", encoding="utf-8").write(
    f"# Table IV: 7-day simulation, exam week (cap {CAP}h)\n\n{table}\n\n{extra}\n")
