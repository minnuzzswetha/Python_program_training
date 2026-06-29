num=input()
increasing=true
decreasing=false
for i in range(len(num)-1):
    if int(num[i+1])!=int(num[i])+1:
        increasing=false
    if int(num[i+1])!=int(num[i])-1:
        decreasing=false
if increasing:
    print("increasing fancy")
elif decreasing:
    print("decreassing fancy")
else:
    print("not a fancy")