food_price=int(input("'Enter the food price: "))
tax=food_price*0.10#   Tax=10%
discount=food_price*0.05#   Discount=5%
service_charge=100


food_with_tax=food_price+tax
food_after_discount=food_with_tax-discount
final_bill=food_after_discount+service_charge


print(f"Final Price of food is: {final_bill}")

