import json
import sys
from gawain.task import Task


def load_tasks(path):
    with open(path, encoding="utf-8") as f:
        return [Task(**item) for item in json.load(f)]


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"\n{path}")
        for t in load_tasks(path):
            print(f"  {t.name} | {t.subject} | {t.hours}h | {t.days_left}d | {t.grade_weight}% | {t.units}u")