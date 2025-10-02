import logging
from typing import Dict, List
from classroom_models import Classroom, Student, Assignment

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger('ClassroomManager')

class VirtualClassroomManager:
    def __init__(self):
        self.classrooms: Dict[str, Classroom] = {}
        self.students: Dict[str, Student] = {} # Global student registry

    def add_classroom(self, class_name: str) -> str:
        if class_name in self.classrooms:
            raise ValueError(f"Classroom '{class_name}' already exists.")
        
        self.classrooms[class_name] = Classroom(name=class_name)
        logger.info(f"Classroom '{class_name}' created.")
        return f"Classroom {class_name} has been created."

    def add_student(self, student_id: str, class_name: str) -> str:
        try:
            classroom = self.classrooms[class_name]
        except KeyError:
            raise KeyError(f"Classroom '{class_name}' does not exist.")
        if student_id not in self.students:
            self.students[student_id] = Student(student_id=student_id)
            logger.info(f"New student {student_id} registered globally.")
        
        student = self.students[student_id]
        
        if student_id in classroom.students:
            raise ValueError(f"Student {student_id} is already enrolled in {class_name}.")
            
        classroom.students[student_id] = student
        logger.info(f"Student {student_id} enrolled in {class_name}.")
        return f"Student {student_id} has been enrolled in {class_name}."

    def schedule_assignment(self, class_name: str, details: str) -> str:
        try:
            classroom = self.classrooms[class_name]
        except KeyError:
            raise KeyError(f"Classroom '{class_name}' does not exist.")

        if details in classroom.assignments:
             raise ValueError(f"Assignment '{details}' already scheduled for {class_name}.")

        assignment = Assignment(details=details)
        classroom.assignments[details] = assignment  
       
        for student in classroom.students.values():
            if details not in student.submissions:
                 student.submissions[details] = False

        logger.info(f"Assignment scheduled: {details} for {class_name}.")
        return f"Assignment for {class_name} has been scheduled."

    def submit_assignment(self, student_id: str, class_name: str, assignment_details: str) -> str:
        
        if student_id not in self.students:
            raise KeyError(f"Student {student_id} does not exist in the system.")
            
        try:
            classroom = self.classrooms[class_name]
        except KeyError:
            raise KeyError(f"Classroom '{class_name}' does not exist.")

        if student_id not in classroom.students:
            raise ValueError(f"Student {student_id} is not enrolled in {class_name}.")

        if assignment_details not in classroom.assignments:
            raise KeyError(f"Assignment '{assignment_details}' is not scheduled for {class_name}.")

        student = self.students[student_id]
        if student.submissions.get(assignment_details) is True:
             logger.warning(f"Submission retry: Assignment already submitted by {student_id}.")
             return f"Assignment already submitted by Student {student_id} in {class_name}."
        student.submissions[assignment_details] = True
        logger.info(f"Student {student_id} submitted assignment {assignment_details} in {class_name}.")
        return f"Assignment submitted by Student {student_id} in {class_name}."