print("=== Salary Calculation System ===")
basic = float(input("Enter Basic Salary: "))

da = basic * 0.4
hra = basic * 0.1
gross = basic + da + hra

pf = gross * 0.08
tax = gross * 0.05
net = gross - pf - tax

print("Gross Salary:", round(gross, 2))
print("Net Salary:", round(net, 2))
