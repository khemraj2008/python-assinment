print("=== Scholarship Eligibility Verification ===")
marks = float(input("Enter percentage: "))
income = float(input("Enter family income: "))

if marks >= 85 or (marks >= 75 and income < 50000):
    print("✅ Eligible for Scholarship")
else:
    print("❌ Not Eligible for Scholarship")
    