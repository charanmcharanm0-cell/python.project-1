student_registry = {
    1001: ("charan", "Computer Science", 2023),
    1002: ("subu", "Electronics", 2024),
    1003: ("bhanu", "Mechanical", 2025)
}

course_enrollments = {
    1001: {"CS101", "MATH201"},
    1002: {"EC202", "MATH201"},
    1003: {"ME301", "PHY101"}
} 

grade_books = {
    1001: [("CS101", 85), ("MATH201", 90)],
    1002: [("EC202", 88), ("MATH201", 76)],
    1003: [("ME301", 80), ("PHY101", 70)]
}

common = course_enrollments[1001].intersection(course_enrollments[1002])
print("commom subjects:",common)

total = 0
for course,marks in grade_books[1001]:
 total += marks 
average = total/len(grade_books[1001])
name = student_registry[1001]
print(name,"average grade",average)

print("university registry report")
for student_id,details in student_registry.items():
    name = details[0]
    course = course_enrollments.get(student_id,set())
    print("student_id:",student_id)
    print("name:",name)
    print("courses:",course)


 
 
