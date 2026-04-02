name = input(str("Enter your name:"))
subtotal = 0
count = 0
while True:
    product = input("Enter product name or 'done' to finish:")
    if product == "done":
        break
    price = float(input("Enter price:"))
    subtotal = subtotal + price
    count = count + 1
print("Customer:",name.upper())
print("Items:",count)
print("Subtotal:",subtotal,"KZT")                  
if subtotal < 3000:
    discount = 0
    label = "No discount"
elif subtotal < 7000:
    discount = subtotal * 0.05
    label = "5% discount"
else:
    discount = subtotal * 0.15
    label = "15% discount"
final = subtotal - discount
print("Discount tier:",label)
print("Discount",discount,"KZT")
print("Total",final,"KZT")
print("Name uppercase",name.upper())
print("Name lowercase",name.lower())
print("Length:",len(name))
if len(name) > 5:
    print("Long name")
else:
    print("Short name")
        
