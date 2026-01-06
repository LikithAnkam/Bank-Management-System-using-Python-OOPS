#STUDENT MANAGEMENT SYSTEM 

class Student:

    All_students=[]

    def __init__(self,name,rollnumber,marks):
        self.name=name
        self.rollnumber=rollnumber
        self.marks=marks

    @classmethod
    def add_student():
        name=input("enter student name:-")
        rollnumber=input("enter rollnumber:-")
        marks=int(input("enter student marks:-"))
        print("Student Details Added Successfully ")

        s=Student(name,rollnumber,marks)

        Student.All_students.append(s)

    @classmethod
    def update_student():
        roll=input("Enter roll number:-")
        count=0
        for i in Student.All_students:
            if roll==i.rollnumber:
                new_marks=int(input("Enter New Marks "))
                i.marks=new_marks
                print("Marks Updated Successfully ")
                count=1
                break
        if count==0:
            print("No Record Found")
    
    @classmethod
    def show_students():
        if len(Student.All_students)==0:
            print("No Record Found ")
        else:
            print("===STUDENT DETAILS===")
            for i in Student.All_students:
                print("Name :-",i.name)
                print("RollNumber :-",i.rollnumber)
                print("Marks :-",i.marks)
                print("--------------------------------------")
    
def menu():
    while True:
        print("1:ADD STUDENT :-")
        print("2:UPDATE STUDENT DETAILS :-")
        print("3:SHOW STUDENT DETAILS :-")
        print("4:EXIT ")

        value=input("Enter Any option(1-4):-")
        if value=="1":
            Student.add_student()
        elif value=="2":
            Student.update_student()
        
        elif value=="3":
            Student.show_students()
        elif value=="4":
            break
        else:
            print("Please Enter option btw [1-4]")

if __name__== "__main__":
    menu()


# why we call as student.add_student ??
# why we use __name__== " __main__" ??
#