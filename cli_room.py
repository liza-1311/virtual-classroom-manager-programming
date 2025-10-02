import shlex
from typing import List, Optional, Dict
from classroom_manager import VirtualClassroomManager

class ClassroomManagerCLI:
    def __init__(self, manager: VirtualClassroomManager):
        self.manager = manager
        self.commands: Dict[str, callable] = {
            "add_classroom": self._handle_add_classroom,
            "add_student": self._handle_add_student,
            "schedule_assignment": self._handle_schedule_assignment,
            "submit_assignment": self._handle_submit_assignment,
            "help": self._print_help,
            "exit": lambda args: "Exiting application."
        }
        
    def _print_help(self, args: List[str]) -> str:
        return (
            "Available commands:\n"
            "  add_classroom <class_name>\n"
            "  add_student <student_ID> <class_name>\n"
            "  schedule_assignment <class_name> <assignment_details (use quotes for spaces)>\n"
            "  submit_assignment <student_ID> <class_name> <assignment_details (use quotes for spaces)>\n"
            "  exit\n"
            "  help"
        )
    
    def _handle_add_classroom(self, args: List[str]) -> str:
        if len(args) != 1:
            raise SyntaxError("Usage: add_classroom <class_name>")
        return self.manager.add_classroom(args[0])

    def _handle_add_student(self, args: List[str]) -> str:
        if len(args) != 2:
            raise SyntaxError("Usage: add_student <student_ID> <class_name>")
        return self.manager.add_student(args[0], args[1])

    def _handle_schedule_assignment(self, args: List[str]) -> str:
        if len(args) < 2:
            raise SyntaxError("Usage: schedule_assignment <class_name> <assignment_details>")
        class_name = args[0]
        assignment_details = " ".join(args[1:])
        return self.manager.schedule_assignment(class_name, assignment_details)

    def _handle_submit_assignment(self, args: List[str]) -> str:
        if len(args) < 3:
            raise SyntaxError("Usage: submit_assignment <student_ID> <class_name> <assignment_details>")
        student_id, class_name = args[0], args[1]
        assignment_details = " ".join(args[2:])
        return self.manager.submit_assignment(student_id, class_name, assignment_details)
    
    def run_command(self, user_input: str) -> Optional[str]:
        try:
            parts = shlex.split(user_input)
        except ValueError as e:
            return f"Error parsing command: {e}"
            
        if not parts:
            return None 
            
        command = parts[0]
        args = parts[1:]
        
        handler = self.commands.get(command)
        if not handler:
            return f"Unknown command: '{command}'. Type 'help' for available commands."
        try:
            result = handler(args)
            return result
        except (KeyError, ValueError, SyntaxError) as e:
            return f"Error: {e}"
        except Exception as e:
            return f"A critical unexpected error occurred: {e}"


def main():
    manager = VirtualClassroomManager()
    cli = ClassroomManagerCLI(manager)
    
    print("Virtual Classroom Manager CLI")
    print(cli._print_help([]))

    while True:
        try:
            user_input = input("VCM > ")
        except (EOFError, KeyboardInterrupt):
            user_input = "exit"

        output = cli.run_command(user_input)
        
        if output:
            print(output)
            
        if output == "Exiting application.":
            break

if __name__ == "__main__":
    main()