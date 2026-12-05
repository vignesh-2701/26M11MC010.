add=lambda x:x*2
print(add(3))

a1=lambda x,y,z:x+y+z
print(a1(1,2,3))

a2=lambda x: "+ve" if x>0 else "-ve"
print(a2(10))

print(a2(-10))


n= [1,2,3,4,5]
d=list(map(lambda x:x**2,n))
print(d)
