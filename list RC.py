print("=== List Reference Comparison ===")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print("list1 is list2:", list1 is list2)        # False
print("list1 is list3:", list1 is list3)        # True
print("list1 == list2:", list1 == list2)        # True