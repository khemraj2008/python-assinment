print("=== Employee Record Reference Verification ===")
emp1 = {"id": 101, "name": "Ram"}
emp2 = {"id": 101, "name": "Ram"}
emp3 = emp1

print("emp1 is emp2:", emp1 is emp2)   # False
print("emp1 is emp3:", emp1 is emp3)   # True