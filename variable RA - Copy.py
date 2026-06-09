print("=== Variable Reference Analysis ===")
a = 100
b = a
c = 100

print("a is b:", a is b)   # True
print("a is c:", a is c)   # True (for small integers)
print("id(a) == id(b):", id(a) == id(b))