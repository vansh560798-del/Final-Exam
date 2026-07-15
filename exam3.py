items = []
categories = []
quantities = []

print("+++++++++++++++++++++++++++++++++++++++++++++++")
print("====Welcome to the Inventory List Analyzer!====")
print("+++++++++++++++++++++++++++++++++++++++++++++++")
while True:
    item = input("Enter item name: ")
    category = input("Enter category: ").lower()
    quantity = int(input("Enter quantity: "))
    items.append(item)
    categories.append(category)
    quantities.append(quantity)
    more = input("Do you want to add more items? (y/n): ")
    if more == "n":
        if len(items) == 0:
            print("Inventory is empty.")
        print("========== CURRENT INVENTORY ==========")
        for i in range(len(items)):
            print(f"Item: {items[i]}, Category: {categories[i]}, Quantity: {quantities[i]}")
        print("+++++++++++++++++++++++++++++++++++++++")
        print("========== 📥INVENTORY SUMMARY ==========")
        print("+++++++++++++++++++++++++++++++++++++++")
        print("Total Different Items:", len(items))
        total_quantity = sum(quantities)
        print("Total Quantity in Stock:", total_quantity)
        average = total_quantity / len(items)
        print("Average Quantity per Item:", round(average, 2))
        max_index = quantities.index(max(quantities))
        print("Most Stocked Item:", items[max_index], f"({quantities[max_index]} units)")
        min_index = quantities.index(min(quantities))
        print("Least Stocked Item:", items[min_index], f"({quantities[min_index]} units)")
        print("Unique Categories:", set(categories))
        print("--------------------------------------")
        print("📁Category in Alphabetical order :")
        for category in sorted(set(categories)):
            print(f"Category: {category}")
            print("--------------------------------------")
            print("📦Items sorted by Category :")
        for category in sorted(set(categories)):
            print(f"Category: {category}")
            for i in range(len(items)):
                if categories[i] == category:
                    print(f"  - Item: {items[i]}, Quantity: {quantities[i]} Units")
            print("=====⍈END OF INVENTORY SUMMARY⍇=====")
        break
    else:
        print("Invalid input. Please enter 'y' or 'n'.")