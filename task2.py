#   Tuple Indexing
cities = ("lahore", "islamabad", "karachi", "multan"," peshawar")
print("enter first city :",cities [0])
print("enter last city :", cities [-1])
user = input("enter city name :")
if user in cities:
    print("city found")
else :
    print("city not found")