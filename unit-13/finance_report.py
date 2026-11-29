import math

revenue=250000
expenses=87500
transactions=25

profit=revenue-expenses
average_revenue=round(revenue/transactions,2)
profit_percentage=(profit/revenue)*100
savings_target=math.sqrt(profit)

print("==== FINANCIAL REPORT ====")
print(f"Total Revenue: #{revenue:,.2f}")
print(f"Total Expenses: #{expenses:,.2f}")
print(f"Net Profit: #{profit:,.2f}")
print(f"Average Revenue: #{average_revenue:,.2f}")
print(f"Profit margin: {profit_percentage:,.2f}")


