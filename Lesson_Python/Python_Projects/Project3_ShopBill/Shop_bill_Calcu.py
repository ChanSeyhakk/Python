#Project 4: Shopping Bill Calculator

item1_name = input("Enter first item name: ")
item1_price = float(input("Enter first item price: "))

item2_name = input("Enter second item name: ")
item2_price = float(input("Enter second item price: "))

item3_name = input("Enter third item name: ")
item3_price = float(input("Enter third item price: "))

sub_total = item1_price + item2_price + item3_price
sub_total = round(sub_total , 2)

code = input("Enter discount code (or press Enter to skip): ").upper()

if code == "SAVE10":
    discount_percent = 10
    discount_amount = sub_total * 0.1
elif code == "SAVE20":
    discount_percent = 20
    discount_amount = sub_total * 0.2
else:
    discount_percent = 0
    discount_amount = 0.00
    if code != "":
        print("Invalid code , no discount applied.")        

after_discount = round(sub_total - discount_amount, 2)

tax_amount = round(after_discount * 0.08 , 2 )
total = round(after_discount + tax_amount , 2)

print("============ RECEIPT ==============" )
print(f"Item 1 : {item1_name:<12} ${item1_price}")
print(f"Item 2 : {item2_name:<12} ${item2_price}")
print(f"Item 3 : {item3_name:<12} ${item3_price}")
print("-----------------------------------")
print(f"Subtotal :  ${sub_total}")
print(f"Discount ({discount_percent}%) : -${discount_amount}")
print(f"After discount :   ${after_discount}")
print(f"Tax (8%  :  ${tax_amount}") 
print("-----------------------------------")
print(f"TOTAL :    ${total}")
print("==================================")