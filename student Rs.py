print("=== Student Search System ===")
students = ["Ram", "Sita", "Aman", "Rohan", "Priya"]

name = input("Enter student name to search: ")

if name in students:
    print(f"✅ {name} is present in the class")
else:
    print(f"❌ {name} not found")