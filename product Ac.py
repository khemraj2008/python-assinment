print("=== Product Availability Checker ===")
products = ["Laptop", "Phone", "Tablet", "Charger"]

item = input("Enter product name: ")

if item in products:
    print("✅ Product is available")
else:
    print("❌ Product is not available")