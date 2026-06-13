import csv
from collections import defaultdict
import json

def base_data():
    with open('销售数据.csv', 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    city_data = defaultdict(list)
    cat_data = defaultdict(list)

    for row in rows:
        city_data[row['城市']].append(row)
        cat_data[row['分类']].append(row)

    return city_data, cat_data

def citys_data(dictname, filename="城市销售额.json"):
    result = {}
    for i,j in dictname.items():
        price = sum([int(ii.get("单价"))*int(ii.get("销量")) for ii in j])
        result[i]= price
    with open(filename,"w",encoding='utf-8') as f:
        json.dump(result,f,ensure_ascii=False,indent=2)
    print(f"[OK] 已导出 {filename}")
    return result

def sales_data(dictname, filename="分类统计.csv"):
    with open(filename,"w",encoding='utf-8',newline='') as f:
        write= csv.DictWriter(f,fieldnames=["分类","商品数量","总销量","平均单价"])
        write.writeheader()
        for i,j in dictname.items():
            number = len(j)
            sales = sum([int(ii.get("销量")) for ii in j])
            price = sum([int(ii.get("单价")) for ii in j])
            avg_price = price/number
            write.writerow({"分类":i,"商品数量":number,"总销量":sales,"平均单价":avg_price})
    print(f"[OK] 已导出 {filename}")
    return 1  



if __name__ == "__main__":
    by_city, by_cat = base_data()        # 同时拿到两份数据
    citys_data(by_city)                  # 按城市 → 城市销售额.json
    citys_data(by_cat, "分类销售额.json") # 按分类 → 分类销售额.json（关键字参数演示）
    sales_data(by_cat)                   # 按分类 → 分类统计.csv


# sort_cat = sorted(categories.items(),key=lambda x : -sum(int(i["销量"]) for i in x[1]))
# #print(sort_cat)
# with open("分类统计.csv",'w',newline='',encoding='UTF-8') as f:
#     writer = csv.DictWriter(f,fieldnames=["分类","商品数量","总销量","平均单价"])
#     writer.writeheader()
#     for i,j in sort_cat:
#         number = len(j)
#         #for k in j:
#         sales = sum([int(ii.get("销量")) for ii in j])
#             #sales = sum(int(list(k["销量"])))
#         price = sum([int(ii.get("单价")) for ii in j])
#         avg_price = price/number
#         #sales = 0
#         #print(i,j)
#         # list1 = []
#         # list1.append(sales)
#         # list1.append(price)
#         # list1.append(avg_price)
#         # print(list1)
#         # sorted(list1,key=lambda x : x[:1],reverse=True)
#         #print(f'{i}:{number}种商品,总销量:{sales:.0f},平均单价{avg_price:.2f}')
#         writer.writerow({"分类":i,"商品数量":number,"总销量":sales,"平均单价":avg_price})

# # print(len(categories.get("配件")))


