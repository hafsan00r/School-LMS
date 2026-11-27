class Person():

    def __init__(self,name,ID):
        self.name = name
        self.ID = ID

    def display (self):
        print(f'Name is:{self.name}\nID is:{self.ID}')

class Student(Person):
    student_list =[]
    student_info={}

    def __init__(self,name,ID,obt_marks,Class,total_marks,class_rank):
        super().__init__(name,ID)
        self.obt_marks= obt_marks
        self.total_marks = total_marks
        self.Class = Class
        self.class_rank = class_rank

    def Register_stu(self):
        print('Register the Student')
        Student.student_list.append(self.name)

    def Student_intfo (self):
        print('The Student information is:')
        Student.student_info[self.name]={self.name : {'Student_ID': self.ID,
                                                        'Class': self.Class,
                                                        'Marks': f'{self.obt_marks}/{self.total_marks}',
                                                        'Percentage': self.percentage(),
                                                        'Class Ranking': self.class_rank}}

    def Remove_stu(self):
        print('Remove the Student')
        if self.name in Student.student_list:
            Student.student_list.remove(self.name)
            print('Student is Rmoved!')
        else:
            print('\nWrong Input or Name not in List') 

    def Remove_stuInfo(self)   :
        print('Remove the Student from record')
        if self.name in Student.student_info:
            Student.student_info.pop(self.name)
            print('Student record is Rmoved!')
        else:
            print('Wrong Input or Name Not present')

    def percentage(self):
        per= (self.obt_marks/self.total_marks)*100
        return per

    def display(self):
        print(f'The student list is{Student.student_list}\n The student Record is:{Student.student_info}')

class Teacher(Person):
    teacher_list=[]
    teacher_info={}

    def __init__(self,name,ID,salary,education,Class,course):
        super().__init__(name,ID)
        self.__salary = salary
        self.education = education
        self.course= course
        self.Class = Class

    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        self.__salary= salary

    def Reg_Teacher(self):
        Teacher.teacher_list.append(self.name)
        print('The teacher is Registered!')

    def Teacher_info(self):
        print('Teacher information')
        Teacher.teacher_info[self.name]= { self.name : {'Teacher ID' : self.ID,
                                                        'Salary' : self.get_salary(),
                                                        'Education': self.education,
                                                        'Class Teached': self.Class,
                                                        'Course_Teached': self.course}}

    def Remove_tea(self):
        if self.name in Teacher.teacher_list:
            Teacher.teacher_list.remove(self.name)
            print('The Teacher is removed!')
        else:
            print('Teacher not found!')

    def Remove_teaInfo(self):
        if self.name in Teacher.teacher_info:
            Teacher.teacher_info.pop(self.name)
            print('The Teacher is removed!')
        else:
            print('Teacher not found!')
    
    def display(self):
        print(f'The Teacher list is{Teacher.teacher_list}\n The Teacher Record is:{Teacher.teacher_info}')

class Course:
    course_record = {}
    enrolled_students = {}

    def __init__(self, course_teacher, course_name, st_name):
        self.course_teacher = course_teacher
        self.course_name = course_name
        self.st_name = st_name

    def enroll_student(self):
        if self.course_name not in Course.enrolled_students:
            Course.enrolled_students[self.course_name] = []

        Course.enrolled_students[self.course_name].append(self.st_name)

    def Course_Record(self):
        Course.course_record[self.course_name] = self.course_teacher

    def display(self):
        print(f'Course records: {Course.course_record}')
        print(f'Enrolled students: {Course.enrolled_students}')