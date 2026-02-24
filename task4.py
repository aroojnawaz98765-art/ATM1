# Dictionary Grade System
students ={ "roshany" :95, "hassaan" :83, "farwa" :75, "taha" :61, "ali" :58}
for name in students:
    marks = students[name]
if marks >= 85 :
    print("Grade A", name)
elif marks >= 70 :
    print("Grade B", name)
elif marks >= 60 :
    print("Grade C", name)
else:
    print("Grade F", name)

