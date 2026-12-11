# Product Billing Program

product_name = input("Enter Product Name: ")
product_price = float(input("Enter Product Price: "))
quantity = int(input("Enter Quantity: "))

# Calculate total amount
total_amount = product_price * quantity

# Calculate GST (18%)
gst = total_amount * 0.18

# Calculate final bill amount
final_bill = total_amount + gst

# Display bill
print("\n--- Final Bill ---")
print(f"Product Name : {product_name}")
print(f"Product Price: ₹{product_price}")
print(f"Quantity     : {quantity}")
print(f"Total Amount : ₹{total_amount}")
print(f"GST (18%)    : ₹{gst}")
print(f"Final Bill   : ₹{final_bill}")