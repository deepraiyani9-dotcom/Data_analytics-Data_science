"""
This cell calculates the basic amount of rice.
It calculates GST at 5 percent.
It prints the final amount after adding GST.
"""

basic_amount = price_inr * quantity_kg
gst_amount = basic_amount * gst_percent / 100
final_amount = basic_amount + gst_amount

print("Basic Amount:", round(basic_amount, 2))
print("GST Amount:", round(gst_amount, 2))
print("Final Amount:", round(final_amount, 2))