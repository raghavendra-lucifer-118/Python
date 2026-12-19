# GST CLI For basics

# import decimal for calculations rather than float
import decimal

# Accepting input values
base_amount = decimal.Decimal(input("Enter Base Amount: "))
GST_Rate = decimal.Decimal(input("Enter GST Rate(%): "))

# Calculations
GST_amount = (GST_Rate / 100) *  base_amount
total_amount = base_amount + GST_amount

# Printing Output
print
print("\n---------------- BILL SUMMARY ----------------")
print(f"Base Amount : ₹{base_amount:.2f}")
print(f"GST         : ₹{GST_amount:.2f}")
print(f"Total       : ₹{total_amount}")