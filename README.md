# GAwain

GAwain uses a genetic algorithm to choose which study tasks to do today. It favors urgent, high-grade-impact work while staying within a daily hour cap. The core runs from the command line, and a simple Streamlit interface may be added later. Built for CSC171 (Introduction to Artificial Intelligence) at MSU-IIT as an exploratory test of whether a genetic algorithm is a feasible approach to this problem.

## How it works

- **Gene:** one study part (a task is split into 2-hour parts that share its deadline, grade weight, and units).
- **Chromosome:** a 0/1 list over all parts (1 = do today).
- **Fitness:** sum of chosen part scores minus 2 × hours over the daily cap.
- **Part score:** (urgency × grade weight × units) ÷ the largest such value, where urgency = task hours ÷ max(days left, 0.5).
- **Operators:** tournament selection, one-point crossover, bit-flip mutation, and elitism.

## Setup

Python 3.10 or newer. No extra packages are needed.

```bash
git clone https://github.com/RavenCosning/GAwain.git
cd GAwain
```

## Run

Tasks are JSON files (see `data/`). Each task has `name`, `subject`, `hours`, `days_left`, `grade_weight` (% of the course grade), and `units`.

```bash
# Today's plan (default cap 6 hours)
python -m gawain.planner data/normal.json
python -m gawain.planner data/exam_week.json --cap 6
python -m gawain.planner data/overloaded.json --cap 6

# Day-by-day simulation with recalculation (checks the GA against exact search)
python -m gawain.simulate data/exam_week.json --days 7

# Evaluation of all three scenarios (writes docs/results.md)
python -m gawain.evaluate
```

## Results

10 GA runs per scenario, daily cap 6 hours.

| Scenario | Parts | Exact best | GA best | GA mean | GA std | Runs matching exact | Max hours (cap) | GA time (s) | Exact time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| normal | 11 | 3.4097 | 3.4097 | 3.4097 | 0.0000 | 10/10 | 6 (6) | 0.20 | 0.0 |
| exam_week | 23 | 3.0000 | 3.0000 | 3.0000 | 0.0000 | 10/10 | 6 (6) | 0.22 | 3.1 |
| overloaded | 30 | n/a | 3.0000 | 3.0000 | 0.0000 | n/a | 6 (6) | 0.24 | n/a |

- The GA matched the exact (exhaustive) search in every run where exact search was possible, and never exceeded the cap.
- For the overloaded week, 3.0 is the best possible: only the CSC171 exam review parts score 1.0, and 6 hours fits three of them.
- In the 7-day exam-week simulation, the GA's fitness equalled the exact search's best on every day.

## Limitations

- The scenarios are small (11 to 30 parts). The results show the approach works at this size, not how it scales; exact search only works up to about 24 parts.
- Each day is planned on its own, so deadlines are not guaranteed. In the exam-week simulation (44 hours of work against 42 hours of capacity), the low-weight project proposal and 2 hours of a term project expired unfinished.
- Work is planned in focused 2-hour blocks, and every part of a task gets the same score, so short final parts are cheaper to pick.
- Hours, grade weights, and units are entered by the student; the tool is only as good as those estimates.
- Only a genetic algorithm was tested. It was not compared with other optimization methods.
- No preferences, feedback, or weekly scheduling.

## Novelty note

No prior work applying a GA to daily study-task selection was found in the literature reviewed; this does not claim that none exists.

## Related work

- pagkAIn: meal selection under a student budget (Sistona and Llantos, 2025)
- Bundle AI: product bundling under cost and weight limits (Carloman et al., 2024)

## Project layout

```
data/      scenario files
docs/      design.md, results.md
gawain/    task, parts, scoring, fitness, exact, ga, planner, simulate, evaluate
```