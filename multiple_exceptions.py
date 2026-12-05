n=[1,2,3,4,5]
try:
    print(n[0]/'a')
except ValueError:
    print("value error divisior is not in right form")
except IndexError:
    print("list index out of range")
except NameError:
    print("divisior variable not defined")
except TypeError:
    print("divisior type mismatch")
else:
    print("execution successful...")
finally:
    print("end...")
    
