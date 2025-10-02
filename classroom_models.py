from dataclasses import dataclass, field
from typing import Dict

@dataclass(frozen=True)
class Assignment:
    """Represents a scheduled assignment."""
    details: str

@dataclass
class Student:
    """Represents a student enrolled in the system."""
    student_id: str
    name: str = "Unnamed Student"
    # Assignment details -> Submitted (True/False). Tracks submissions across all classes.
    submissions: Dict[str, bool] = field(default_factory=dict) 

@dataclass
class Classroom:
    """Represents a virtual classroom."""
    name: str
    # student_id -> Student object
    students: Dict[str, Student] = field(default_factory=dict) 
    # assignment_details -> Assignment object
    assignments: Dict[str, Assignment] = field(default_factory=dict)