import re
number=input("enter roll no:")
pattern=r'26[M,B]11[MB]C\d{3}'
if re.search(pattern,number):
    print("Valid number")
else:
    print("Invalid number")
