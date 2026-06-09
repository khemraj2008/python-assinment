print("=== Loan Eligibility Checker ===")
age = int(input("Enter your age: "))
salary = float(input("Enter monthly salary: "))
credit = int(input("Enter credit score: "))

if age >= 21 and salary >= 25000 and credit >= 650:
    print("✅ Eligible for Loan")
else:
    print("❌ Not Eligible for Loan")