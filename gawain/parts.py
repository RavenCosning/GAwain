from dataclasses import dataclass


@dataclass
class Part:
    name: str
    subject: str
    hours: float        # hours in this part (2, or less for the last part)
    task_hours: float   # the whole task's remaining hours
    days_left: float
    grade_weight: float
    units: int


def split_task(task, part_size=2):
    parts = []
    remaining = task.hours
    n = 1
    while remaining > 0:
        h = min(part_size, remaining)
        parts.append(Part(f"{task.name} (part {n})", task.subject, h,
                          task.hours, task.days_left, task.grade_weight, task.units))
        remaining -= h
        n += 1
    return parts


def split_all(tasks, part_size=2):
    return [p for t in tasks for p in split_task(t, part_size)]


if __name__ == "__main__":
    import sys
    from gawain.loader import load_tasks
    for path in sys.argv[1:]:
        parts = split_all(load_tasks(path))
        print(f"\n{path}: {len(parts)} parts")
        for p in parts:
            print(f"  {p.name} | {p.hours}h of {p.task_hours}h")