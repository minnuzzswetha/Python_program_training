mm=int(input("enter the mm"))
if (mm>0 and mm<1):
    print("no rain")
elif (mm>1 and mm<5):
    print("light")
elif (mm>5 and mm<10):
    print("moderate")
elif(mm>10):
    print("heavy")
