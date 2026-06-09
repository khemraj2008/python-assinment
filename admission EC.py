print("=== Admission Eligibility Check ===")
marks = float(input("Enter your percentage: "))
age = int(input("Enter your age: "))

if marks >= 60 and age >= 17 and age <= 25:
    print("✅ Eligible for Admission")
else:
    print("❌ Not Eligible for Admission")