# GAwain

Daily study task prioritizer using a genetic algorithm (GA). Given a list of tasks and a daily hour cap, GAwain picks which work to do today so that urgent, high-impact tasks are covered without exceeding the cap.

Author: Raven L. Cosning, BSCS 3, MSU-IIT. Course project for CSC171 Introduction to Artificial Intelligence.

## How it works

- Each task is split into 2-hour parts (the last part can be shorter). Each part is one gene, and a plan for the day is a 0/1 list over all parts (1 = do today).
- Urgency = task hours / max(days left, 0.5).
- Part score = (urgency x grade weight x units) / largest such value in the list, so every score is between 0 and 1.
- Fitness = sum of chosen part scores - 2 x hours over the cap.
- GA settings: population 100, 200 generations, mutation 0.03 (per bit), crossover 0.9 (one-point), 2 elites, tournament of 3.
- The plan is recalculated every day: planned hours are subtracted, days left drops by 1, and expired tasks are dropped.

## Input format

A JSON list of tasks. Each task has six fields:

```json
[
  {"name": "Quiz review", "subject": "CSC171", "hours": 3, "days_left": 2, "grade_weight": 10, "units": 3}
]
```

`grade_weight` is the task's percentage of its course grade, and `units` is the subject's units.

## Usage

Requires Python 3. The scripts also need `numpy` and `matplotlib` (`pip install numpy matplotlib`).

```
# Plan today for a task list (default cap 6 hours)
python -m gawain.planner data/exam_week.json --cap 6

# Day-by-day simulation with replanning (checks the GA against exact search)
python -m gawain.simulate data/exam_week.json --days 7
```

## Reproducing the results

Fixed seeds, so the fitness values repeat on any machine (run times differ).

```
python -m scripts.table2          # Table II: GA vs exact, 3 scenarios
python -m scripts.table3_fig1     # daily cap test and Fig. 1 (convergence)
python -m scripts.table4          # 7-day simulation
python -m scripts.random_test     # 200 random task lists
python -m scripts.reliability     # success rate vs search effort
```

Outputs are written to `docs/`.

## Results

10 GA runs per scenario, daily cap 6 hours. The exact reference is brute force over all 2^n plans.

| Scenario | Parts | Exact best | GA best | Runs matching exact | GA time (s) | Exact time (s) |
| --- | --- | --- | --- | --- | --- | --- |
| normal | 11 | 3.1250 | 3.1250 | 10/10 | 0.20 | 0.0 |
| exam_week | 21 | 2.9921 | 2.9921 | 10/10 | 0.21 | 0.0 |
| overloaded | 30 | 3.1310 | 3.1310 | 10/10 | 0.24 | 15.5 |

- The GA matched exact search in every run of all three scenarios.
- In the 7-day exam-week simulation, the GA equaled the exact best on every day (`docs/table4.md`).
- On 200 random task lists (13 to 20 parts), the GA matched the exact best on 198 (`docs/random_test.md`).
- Success depends on search effort: 100 plans and 200 generations matched on all 100 lists tested, while smaller settings often missed (`docs/reliability.md`).

Times were measured on a desktop PC (AMD Ryzen 5 3500X, 16 GB RAM).

## Limitations

- The three scenarios are illustrative, built from the author's subjects. Hours are estimates, and grade weights and units are partly assumed. No data was collected from students.
- Brute force is already fast at these sizes, so the results show that the GA finds the best plan where this can be checked, not that it beats other methods. No other algorithm was compared.
- Planning is one day at a time and does not guarantee that every deadline is met.
- There are no user preferences, and the interface is the command line.

## Novelty note

No prior work was found that uses a GA to choose which deadline-driven tasks to do today under a daily hour cap, scored by urgency, grade weight and units, and checks it against exhaustive search. This does not claim that none exists. Earlier GA study-planning work exists (Jatoba and Lacerda; Sun).

## Related work

- pagkAIn: meal selection under a student budget (Sistona and Llantos, 2026).
- Bundle AI: product bundling under cost and weight limits (Carloman et al., 2024).
- Solving the binary puzzle with a GA (Balagbis and Llantos, 2024).

## Project layout

```
data/      scenario task lists (JSON)
docs/      frozen results, convergence figure, design notes
gawain/    core code: task, parts, scoring, fitness, ga, exact, planner, simulate
scripts/   scripts that reproduce the paper's results
```