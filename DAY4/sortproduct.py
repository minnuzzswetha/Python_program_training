products=eval(input("enter the dictinory"))
choice=input("KEY/PRICE")
def get_value(item):
    return item[1]
if choice=="KEY":
    sorted_dic=dict(sorted(products.item()))
    print("sorted dictinory:",sorted_dic)
elif choice=="PRICE":
    sorted_dic=dict(sorted(products.items(),key=get_value))
    print(sorted_dic)
else:
    print("invalid choice")
