from dataclasses import dataclass

@dataclass
class Task:
    name: str
    subject: str
    hours: float
    days_left: float
    grade_weight: float  # % of course grade
    units: int