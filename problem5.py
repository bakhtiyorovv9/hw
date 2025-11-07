import json

def output (products : dict):
    products_list = []
    summ = []
    for product,price in products.items():
        products_list.append((product,price))
        print(f"- {product}: {price} so'm")
        summ.append(price)

    products_list.sort(key=lambda product:product[-1],reverse=True)
    print(f"Eng ko‘p daromad keltirgan mahsulot: {products_list[0][0]} ({products_list[0][1]} so'm)")
    print(f"Umumiy tushum: {sum(summ)} so'm")


with open("sales.json", "r",encoding="utf-8") as file:
    products_sales = json.load(file)
    products_sales = products_sales["sales"]

products = {}

for product in products_sales:
    if products.get(product["product"]):
        products[product["product"]] = products.get(product['product']) + product["price"] * product["quantity"]
    else:
        products[product["product"]] = product["price"] * product["quantity"]

output(products)
