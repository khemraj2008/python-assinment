print("=== Memory Address Comparison ===")
x = "hello"
y = "hello"
z = x

print("Memory address of x:", id(x))
print("Memory address of y:", id(y))
print("Memory address of z:", id(z))

print("x is y:", x is y)
print("x is z:", x is z)