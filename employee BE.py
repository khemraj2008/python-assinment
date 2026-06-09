print("=== Employee Bonus Eligibility ===")
years = int(input("Enter years of service: "))
rating = int(input("Enter performance rating (1-5): "))

if years >= 5 or rating == 5:
    print("✅ Eligible for Bonus")
else:
    print("❌ Not Eligible for Bonus")