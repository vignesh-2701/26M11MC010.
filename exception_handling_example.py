n=[1,2,3,4,5]
try:
    print(n[7])
except IndexError:
    print("list index out of range")
else:
    print("execution successful...")
finally:
    print("end...")
    
