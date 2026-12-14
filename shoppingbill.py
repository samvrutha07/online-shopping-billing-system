name=input("Enter Customer Name: ")
member=input("Registered member,yes/no: ")
amt=float(input("Enter the Purchase amount ="))
payment=input("Enter the payment method, Online/Cash: ")
discount=0
if member=="yes":
    if amt>=5000:
       discount=(amt*20)/100
    elif amt>2000 and amt<5000:
        discount=(amt*10)/100
    else:
        discount=(amt*5)/100


if payment=="online":
   online_discount=(amt*2)/100
else:
    online_discount=0

final_amt= amt-online_discount-discount 
print("-------------Shopping Bill--------------")
print("Customer Name:",name)
print("Registered Member:",member)
print("Purchase amount=",amt)
print("Payment Method:",payment)
print("Payable Amount= ",final_amt)
print("Thank you for coming❤️")
print("Visit Again......")
