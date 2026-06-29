ticket=int(input("enter "))
price=200
student=int(input("enter"))
sdis=0.05
tdis=0.20
if(ticket>15 and student==1):
    dis=total*(sdis+tdis)
    print(total-dis)
elif(ticket<15 and student==1):
    dis=total*sdis
    print(total-dis)
elif(ticket>15 and student==0):
    dis=total*tdis
    print(total-dis)
else:
    print("no discount")
    
