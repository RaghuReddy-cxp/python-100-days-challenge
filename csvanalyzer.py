# CSV analyzer
import csv
#file reader for  e-commerce analysis

total_revenue =  0
product_sales = {}  #dict
with open("order.csv" ,"r" , encoding = "utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
        price = int(row["price"])
        quantity = int(row["quantity"])
        revenue = price * quantity
        product = row["product"]

        total_revenue += revenue
        product_sales[product] = product_sales.get(product, 0) + revenue

print("Total  revenue:", total_revenue)
print("Products sales:", product_sales)

