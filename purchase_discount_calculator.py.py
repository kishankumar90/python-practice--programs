
#purchase_discount_calculator

amount = float(input("enter purchese amount: "))
member= input("Are you a member?(yes/no): ").lower()

if amount >5000:
    discount=20

elif amount>1000:
    discount=10

else:
    discount=0

if member=="yes":
    discount += 5

discount_amount= amount *discount / 100
final_bill= amount-discount_amount

print("purchase amount:", amount)
print("total descount:", discount,"%")
print("discount amount: ", discount_amount)
print("final bill : " ,final_bill)

