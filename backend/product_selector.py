Products = [
    ["Book", 60],
    ["Pen", 8],
    ["Pencil", 3],
    ["Eraser", 3],
    ["Notebook", 22]
]
TAX_RATE = 0.15  
print("\n--- list products ---")
for index, product in enumerate(Products, 1):
    print(f"[{index}] - {product[0]} - price: {product[1]}")
print("------------------------")
try:
    selected_number = int(input("\n: Enter product number"))
    
    selected_index = selected_number - 1 
    
    if 0 <= selected_index < len(Products):
        chosen_product = Products[selected_index]
        product_price = chosen_product[1]
        
        price_with_tax = product_price * (1 + TAX_RATE)
        print(f"\nYou have selected the product: **{chosen_product[0]}**")
        print(f"The price including tax is: {price_with_tax:.2f} SR")
    else:
        print(f"\nError: The number {selected_number} is not correct or not found in the list.")

except ValueError:
    print("\nError: pleasenter a valid number only.")
except Exception as e:
    print(f"\nunexpected error occurred: {e}")