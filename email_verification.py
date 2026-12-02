import re
email=input("Enter Email:")
pattern=r'^[A-Za-z0-9._%+-]+@[A-Za-z.-]+\.[A-Za-z]{2,}$'
if re.fullmatch(pattern,email):
    print("Valid email")
else:
    print("Invalid email")
