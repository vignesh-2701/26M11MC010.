import re
password=input("enter password:")
pattern=r'^(?=.*[a-z])(?=.*[A-Z])(?=.*[@#$%^&+=!]).{8,}$'
if re.fullmatch(pttern,password):
    print("Strong password")
else:
    print("Weak password")
