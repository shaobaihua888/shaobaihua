import csv
import numpy as np

with open('销售数据.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)

    rows= list(reader)
    sales = [int(row["销量"]) for row in rows]
    sum_sales = sum(sales)
    product_num = len([(row["商品"]) for row in rows])
    price = [int(row["单价"]) for row in rows]
    price_sum = sum(x*y for x,y in zip(sales,price))
    avg_price = sum(price)/product_num
print(f'商品总数量:{product_num}')
print(f'总销售额:{price_sum}')
print(f'平均单价:{avg_price}')
