# Student LMS

A Python-based Learning Management System (LMS) project built to practice Object-Oriented Programming (OOP) concepts.

The system manages students, teachers, courses, student enrollment, academic information, and teacher information.

## Features

### Student Management

- Register students
- Remove students
- Store student information
- Store obtained and total marks
- Calculate student percentage
- Store class ranking

### Teacher Management

- Register teachers
- Remove teachers
- Store teacher information
- Store teacher education
- Store teacher salary
- Get and update teacher salary

### Course Management

- Create courses
- Assign teachers to courses
- Enroll students in courses
- Store enrolled students for each course
- Store course records

## OOP Concepts Used

This project demonstrates several Python OOP concepts:

- Classes and Objects
- Inheritance
- Constructors ("__init__")
- Instance Attributes
- Class Attributes
- Methods
- Encapsulation
- Private Data
- Getter and Setter Methods
- Dictionaries and Lists
- Object relationships

## Class Structure

```text
Person
├── Student
└── Teacher

Course
```

`Student` and `Teacher` classes inherit from the class `Person` as it has common attributes such as name and ID.
`Course` class manages course information and student enrollment.

### Example

A student can be created using:

student1 = Student(
    "Talha",
    101,
    100,
    10,
    155,
    2
)

A course can be created using:

course1 = Course(
    "Mr. Ali",
    "CS",
    "Talha"
)

The student can then be enrolled:

course1.enroll_student()

The enrollment data is stored according to the course:

{
    "CS": ["Talha"]
}

Multiple students can be enrolled in the same course:

{
    "CS": ["Talha", "Ali", "Sara"]
}

## How It Works

- Person` is the parent class containing common attributes such as name and ID.
- `Student` and `Teacher` inherit from `Person`.
- Students can be registered, removed, and have their academic information stored.
- Teachers can be registered, removed, and have their information stored.
- `Course` manages course records and student enrollment.
- Dictionaries and lists are used to store student, teacher, course, and enrollment data.
- Methods are used to perform operations such as registration, removal, calculating percentage, and displaying records.

## Technologies

- Python
- Object-Oriented Programming
- Lists
- Dictionaries

## Future Improvements

Possible future improvements include:

- Add a command-line menu
- Add student login
- Add teacher login
- Add attendance management
- Add assignment management
- Add grades for individual subjects
- Add persistent data storage using files or a database
- Improve input validation
- Add error handling
- Add automated tests
