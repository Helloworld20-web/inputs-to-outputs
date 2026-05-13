item = "Apple"
price = 3
rotten = False
weight = 30.5

print(f"Item name: {item}")
print(f"Price: {price}")
print(f"Is Rotten: {rotten}")
print(f"The Weight: {weight}")

#Type
print(f"Item name is a: {type(item)}")
print(f"Price is a: {type(price)}")
print(f"Rotten is a: {type(rotten)}")
print(f"Weight is a: {type(weight)}")

#Typecast
floatprice = float(price)
strrotten = str(rotten)
intweight = int(weight)
print(f"Price is now a: {type(floatprice)}")
print(f"Rotten is now a: {type(strrotten)}")
print(f"Weight is now a: {type(intweight)}")

#Math