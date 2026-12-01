amount=float(input("enter amount in nigerian naira: "))

usd_rate = 0.00065
gbp_rate=0.00049

dollars=amount * usd_rate
pounds=amount * gbp_rate

print(f"Amount in naira: #{amount:,.2f}")
print(f"Amount in US dollars: ${dollars:,.2f}")
print(f"Amount in british pounds: {pounds:,.2f}")
