class Student:
    def __init__(self, name, school):
        self.name = name
        self.school = school

    def __str__(self):
        return f"Student Name: {self.name}, School: {self.school}"
    
    # Getter
    @property
    def name(self):
        return self._name
    
    # Setter
    @name.setter
    def name(self, name):
        if not name:
            raise ValueError("Name cannot be empty.")
        self._name = name

    # Getter
    @property
    def school(self):
        return self._school
    
    # Setter
    @school.setter
    def school(self, school):
        if school not in ["Harvard", "MIT", "Stanford", "NUS"]:
            raise ValueError("Invalid School")
        self._school = school
    
    @classmethod
    def get(cls):
        name = input("Enter the student's name: ")
        school = input("Enter the student's school: ")
        return cls(name, school)

def main():
    student = Student.get()
    print(student)

# def get_student():
#     name = input("Enter the student's name: ")
#     school = input("Enter the student's school: ")
#     return Student(name, school)

if __name__ == "__main__":
    main()