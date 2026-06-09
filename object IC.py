print("=== Object Identity Checker ===")
a = 10
b = 10
c = [5]
d = [5]

print("a is b:", a is b)      # True (small integers are cached)
print("c is d:", c is d)      # False