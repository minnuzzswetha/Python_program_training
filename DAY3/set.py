numbers=list(map(int,input("enter the number:").split()))
if len(numbers)==len(set(numbers)):
    print("false")
else:
    print("true")
