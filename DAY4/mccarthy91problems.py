def recur(n):
    if n>100:
        return n -10
    else:
        return recur(recur(n+11))
n=int(input("enter a numb"))
print("number:",recur(n))