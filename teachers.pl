teaches(john, math).
teaches(jane, english).
teaches(bob, science).
teaches(sue, history).
teaches(tom, art).
takes(rahul, math).
takes(sita, english).
takes(akhil, science).
takes(maya, history).
takes(rohan, art).
takes(govardhan, math).
teacher_of_student(Student, Teacher) :-
    takes(Student, Subject),
    teaches(Teacher, Subject).
students_of_teacher(Teacher, Student) :-
    teaches(Teacher, Subject),
    takes(Student, Subject).
