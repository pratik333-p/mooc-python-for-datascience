print("STUDENT INFORMATION SYSTEM ...")
print("----------*----------------*---------------")

name=input("enter the student name :")
roll_no=input("enter roll_no :")
age=input("enter age : ")

if int(age) <= 18:
    print("Student is not eligable fr this system ")
else: 
    sub1=int(input("enter English marks :"))
    sub2=int(input("enter Java marks :"))
    sub3=int(input("enter C++ marks :"))


    total=sub1+sub2+sub3

    per=total/3

    failed_subjects = []

    if sub1 < 35:
        failed_subjects.append("english")
    if sub2 < 35:
        failed_subjects.append("java")
    if sub3 < 35:
        failed_subjects.append("c++")   
    if failed_subjects:
        grade = "Fail"        
    else:
        if per > 85:
            grade = "A"
        elif per >70:
            grade = "B"
        elif per > 60:
            grade = "C"
        elif per > 50:
            grade = "D"
        elif per <35:
            grade = "you are fail"    
        else:
            grade = "fail" 


    print("\n ... STUDENT MARK SHEET ...")
    print("----------*----------------*---------------")

    print("NAME",name)
    print("ROLL_NO",roll_no)
    print("AGE",age)
    print("TOTAL",total,"/300")
    print("PER",per,"%")
    print("GRADE",grade)
    print("YOU ARE FAILED SUBJECTS IN : ",failed_subjects)


                    

