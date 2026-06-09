print("=== Student Marks Calculation ===")
sub1 = float(input("Enter marks of Subject 1: "))
sub2 = float(input("Enter marks of Subject 2: "))
sub3 = float(input("Enter marks of Subject 3: "))

total = sub1 + sub2 + sub3
average = total / 3
percentage = (total / 300) * 100

print("Total Marks:", total)
print("Average:", round(average, 2))
print("Percentage:", round(percentage, 2), "%")