print("=== Employee Record Search ===")
employees = ["101", "102", "103", "104"]

emp_id = input("Enter Employee ID: ")

if emp_id in employees:
    print("✅ Employee record found")
else:
    print("❌ Employee record not found")