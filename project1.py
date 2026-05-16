import numpy as np
import csv

products = []
unit_price = []
stock_quantity = []
reorder_quantity = []
sales_volume = []
turnover_rate = []

with open("Grocery_Inventory_and_Sales_Dataset.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        products.append(row["Product_Name"])
        unit_price.append(float(row["Unit_Price"].replace('$', '').strip()))
        stock_quantity.append(float(row["Stock_Quantity"]))
        reorder_quantity.append(float(row["Reorder_Quantity"]))
        sales_volume.append(float(row["Sales_Volume"]))
        turnover_rate.append(float(row["Inventory_Turnover_Rate"]))

products = np.array(products)
unit_price = np.array(unit_price)
stock_quantity = np.array(stock_quantity)
reorder_quantity = np.array(reorder_quantity)
sales_volume = np.array(sales_volume)
turnover_rate = np.array(turnover_rate)

current_stock_value = unit_price * stock_quantity

predicted_total_stock = stock_quantity + reorder_quantity

predicted_stock_value = unit_price * predicted_total_stock

top_sales_idx = np.argmax(sales_volume)
low_sales_idx = np.argmin(sales_volume)

output_filename = "Grocery_Analysis_Result.csv"
with open(output_filename, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)

    w.writerow([
        "Product_Name",
        "Current_Stock_Value",
        "Predicted_Stock_Value",
        "Inventory_Turnover_Rate",
        "Top_Sales_Product",
        "Low_Sales_Product"
    ])

    for i in range(len(products)):
        w.writerow([
            products[i],
            round(current_stock_value[i], 2),
            round(predicted_stock_value[i], 2),
            turnover_rate[i],
            i == top_sales_idx,
            i == low_sales_idx
        ])

print(f"資料分析完成！結果已成功輸出至：{output_filename}")