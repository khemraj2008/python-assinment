print("=== Shopping Bill Calculator ===")
total = 0

n = int(input("Enter number of products: "))
for i in range(n):
    price = float(input(f"Enter price of item {i+1}: "))
    qty = int(input(f"Enter quantity of item {i+1}: "))
    total += price * qty

print("Total Bill Amount:", total)
