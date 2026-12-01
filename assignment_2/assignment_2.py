team_members = int(input("Enter the number of team members"))
months = int(input("Enter the number of months: "))
monthly_salary = float(input("Enter the monthly salary: "))
cloud_cost = float(input("Enter the total cloud cost: "))

salary_cost = team_members * months * monthly_salary
subtotal = salary_cost + cloud_cost
vat = subtotal * 0.14
total = subtotal + vat

print(f"Salary cost: {salary_cost:,.2f}")
print(f"Cloud cost: {cloud_cost:,.2f}")
print(f"Subtotal: {subtotal:,.2f}")
print(f"VAT (14%): {vat:,.2f}")
print(f"Total cost: {total:,.2f}")