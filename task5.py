#  Student Result Status
s1 = int(input("marks of subject 1 :"))
s2 = int(input("marks of subject 2 :"))
s3 = int(input("marks of subject 3 :"))
average = (s1 + s2 + s3)/3
if average >= 80 :
    print("Distinction")
elif average>= 60:
    print("pass")
else:
    print("fail")