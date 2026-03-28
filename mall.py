mall={"clothes":{"shirt":120,"tshirt":130,"jeans":500},
"veg":{"patato":30,"tomato":60,"onion":50},
"grossery":{"brush":30,"soap":35}}

store=[]
total_qty=0
total_price=0
discount=0
while True:
    choose=input("Enter clothes, veg & grossery : ")
    if choose=="stop":
        break

    if choose in mall:
        item=input("enter item name : ")
        if item in mall[choose]:
            qty=int(input("How much quantity Buy : "))
            total_qty+=qty
            item_price=mall[choose][item]*qty
            total_price += item_price
            
            store.append({"item":item,
                          "qty":qty,
                          "price":item_price
                          })
            print(f"Added:{item}X{qty}={item_price}")
            
        else:
            print("item not found")
    else:
        print("category not found")
print("\n    FINAL BILL   ")
for i in store:
    print(f"{i["item"]} X {i["qty"]} = {i["price"]}")


print(f" \nTotal Price of {total_qty} qty. = {total_price}")
if total_price>5000:
    discount=total_price*0.05
    print(f"Discount (20%) ={discount}")
print(f"Final Price ={total_price - discount}")

                

