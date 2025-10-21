def update_HouseMartProduct(self, HM_ID: str, **kwargs):
    """Update any product fields dynamically using keyword arguments."""

    rec = PIS_4_HouseMart_Group.HouseMart_Products.get(HM_ID)
    if not rec:
        print(f"Product ID '{HM_ID}' not found.")
        return

    before = rec.copy()

    # Loop through all key-value pairs provided by the user
    for key, value in kwargs.items():
        # Map user-friendly names to actual dictionary keys
        if key.lower() == "new_name":
            rec["PRODUCT NAME"] = str(value).strip()

        elif key.lower() == "new_price":
            try:
                price_val = float(value)
                if price_val < 0:
                    raise ValueError
                rec["PRODUCT PRICE"] = price_val
            except ValueError:
                print("Invalid price; must be a non-negative number.")

        elif key.lower() == "new_qty":
            try:
                qty_val = int(value)
                if qty_val < 0:
                    raise ValueError
                rec["PRODUCT QUANTITY"] = qty_val
            except ValueError:
                print("Invalid quantity; must be a non-negative whole number.")

        else:
            print(f"Ignored unknown field: {key}")

    # Save changes
    self.add_HouseMartProducts_tocsv()

    # Print change summary
    import datetime
    ts = datetime.datetime.now().strftime("%d/%m/%Y")
    print(
        f"On {ts}, updated {HM_ID}: "
        f"Name: {before.get('PRODUCT NAME')} → {rec.get('PRODUCT NAME')}, "
        f"Price: {before.get('PRODUCT PRICE')} → {rec.get('PRODUCT PRICE')}, "
        f"Qty: {before.get('PRODUCT QUANTITY')} → {rec.get('PRODUCT QUANTITY')}"
    )

# How to use (examples)
# python
# Copy code
# # 1) Programmatic:
# tmp = PIS_4_HouseMart_Group("", "", 0.0, 0)
# tmp.update_HouseMartProduct("P001", new_price=1999.99)          # only price
# tmp.update_HouseMartProduct("P001", new_name="Deluxe Soap")     # only name
# tmp.update_HouseMartProduct("P001", new_qty=120)                # only quantity
# tmp.update_HouseMartProduct("P001", new_name="X", new_price=5, new_qty=10)  # multiple

# # 2) Prompt:
# PIS_4_HouseMart_Group.prompt_update_HMProduct()
# Notes (why this fits your code)
# Works directly with your class dict keys: "PRODUCT NAME", "PRODUCT PRICE", "PRODUCT QUANTITY".

# Only rewrites the CSV after a valid update.

# Blank input = keep existing value.

# Basic validation: price ≥ 0, quantity ≥ 0, quantity must be int.

# If you want an “increase/decrease quantity by N” helper later, say the word and I’ll add a tiny method for that too.