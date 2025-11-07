def sorted_by_price(products : list[tuple]) -> list:
    new_products = products.copy()
    new_products.sort(key=lambda product : int(product[1]),reverse=True)
    for product in new_products:
        print(product)

products = [
    ('Olma', '12000', '50'),
    ('Banan', '8000', '100'),
    ('Gilos', '15000', '70'),
    ('Apelsin', '9000', '80'),
    ('Anor', '30000', '20'),
    ('Uzum', '20000', '40'),
    ('Tarvuz', '25000', '15'),
    ('Shaftoli', '18000', '60'),
    ('Qovun', '40000', '25'),
    ('Qulupnay', '35000', '10')
]
sorted_by_price(products)