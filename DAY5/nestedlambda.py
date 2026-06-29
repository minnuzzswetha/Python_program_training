#multiply=lambda x:lambda y:x*y
#double=multiply(2)
#print(double(10))
result=list(map(lambda x:int(x)*int(x),input("enter digit")))
print(result)