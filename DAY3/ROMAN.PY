ir=input()
total=0
rd={
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
    }
for i in range(len(ir)-1):
    if(rd[ir[i]]<rd[ir[i+1]]):
        total=total-rd[ir[i]]
    else:
        total=total+rd[ir[i]]
    
total=total+rd[ir[-1]]
print(total)