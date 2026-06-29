class visacard:
    def __init__(self,holder_name,card_number):
        self.holder_name=holder_name
        self.card_number=card_number
    
    def display_details(self):
        print(self.holder_name)
        print(self.card_number)

    def compute_rewards(self,amount):
        reward=amount*0.01
        print("the reward for visa is :")

class HPVISACARD(visacard):
    def compute_rewards(self,purchase_type, amount):
        reward=amount*0.01
        if purchase_type=="Fuel":
            reward+=10
            print("reward for HPVISACARD is",reward)

card_type=input("enter the the VISA/HPVISA card name").strip()
if card_type not in ["VISA","HPVISA"]:
    print("Invalid")
else:
    holder_name=input("enter teh name:").strip()
    card_number=input("enter the card number : ").strip()
    amount=float(input())
    purchase_type=input("enter the purchase type:").strip()

    if card_type=="VISA":
        card=visacard(holder_name,card_number)
    else:
        card=HPVISACARD(holder_name,card_number)
        card.display_details()
        card.compute_rewards(purchase_type,amount)
