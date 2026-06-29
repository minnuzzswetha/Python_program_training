s=input()
new=s.lower()
new=new.replace(" ","")
rev=new[::-1]
if rev==new:
    print("palindrome")
else:
    print('not')
