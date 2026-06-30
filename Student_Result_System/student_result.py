print("Welcome to Student Result Management System")

name= input("Enter your name: ")
roll_no= input("Enter your Roll Number: ")



def get_marks(subject):
    while True:
        try:
            marks= int(input(f"Enter {subject} marks: "))
            
            if 0 <= marks <= 100:
                return marks
            print("❌ Invalid Marks! Please enter marks between 0 and 100.")

        except ValueError:
            print("❌ Please enter numbers only.")




print("Hello", name)

maths= get_marks("Maths")
physics= get_marks("Physics")
chemistry= get_marks("Chemistry")
english= get_marks("English")
computer= get_marks("Computer")

total= maths + physics + chemistry + english + computer



percentage= total / 5

if percentage >= 90:
    performance = "🌟 Outstanding"

elif percentage >= 75:
    performance = "⭐ Excellent"

elif percentage >= 60:
    performance = "👍 Good"

elif percentage >= 40:
    performance = "📚 Average"

else:
    performance = "💪 Needs Improvement"



if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F"




if maths < 33 or physics < 33 or chemistry < 33 or english < 33 or computer < 33:
    result = "FAIL"
else:
    result = "PASS"


print("\n=========== REPORT CARD ===========")
print("Name       :", name)
print("Roll No.   :", roll_no)
print("-------------------------------------")
print("Maths      :", maths)
print("Physics    :", physics)
print("Chemistry  :", chemistry)
print("English    :", english)
print("Computer   :", computer)
print("--------------------------------------")
print("Total      :", total)
print("Percentage :", percentage)
print("Grade      :", grade)
print("Result     :", result)
print("Performance:", performance)
print("=======================================")