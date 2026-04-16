id=int(input("enter product id:"))
name=str(input("enter product name:"))
price=int(input("enter product price:"))
quantity=int(input("enter product quantity:"))
category=str(input("enter product category:"))
suppiler=str(input("enter product supplier:"))
reord_level=int(input("enter product reord level:"))
soldquantity=int(input("enter product sold quantity:"))

if quantity>=soldquantity:
    sale_amount=soldquantity*price
    quantity=quantity-soldquantity
    print("the sale amount is ",sale_amount)
else:
    print("product is not available")
if quantity<=reord_level:
    print("quantity is less")
    order=int(input("enter product order:"))
    quantity+=order
else:
    print("stock is available")
if category=="grocery":
    expiry_date=str(input("enter expiry date:"))
    if expiry_date>="2026-01-02":
        print("product not expired")
    else:
        print("product expired")
if category=="electronic":
    expiry_date=str(input("enter expiry date:"))
    if expiry_date<="2026-01-02":
        print("product not expired")
    else:
        print("product expired")
if sale_amount<=0:
    print("no sales today")
else:
    print("total sale ammount",sale_amount)
if id==int(input("enter product id:")):
    print("product is available")
elif name==str(input("enter product name:")):
    print("product available")
else:
    print("product is not available")