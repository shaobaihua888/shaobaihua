# 在你的 KING.py 里跑这个试试？
import numpy as np

# 生成一组模拟的销售数据（4个季度，3种商品）
# sales = np.array([
#     [120, 200, 150],   # Q1
#     [180, 220, 170],   # Q2
#     [160, 190, 210],   # Q3
#     [250, 280, 230],   # Q4
# ])

# print("销售矩阵（行=季度，列=商品）:")
# print(sales)
# print(f"\n形状: {sales.shape}")
# print(f"各季度总销售额: {sales.sum(axis=1)}")   # axis=1 按行求和
# print(f"各商品年度总销量: {sales.sum(axis=0)}")  # axis=0 按列求和
# print(f"全部销售额: {sales.sum()}")
#第一题

list1 = np.random.randint(1,100,size=(5,3))

print(list1.shape)
print(list1.sum())
print(list1.mean(axis=0))
#print(list)

#第二题
list2 = np.arange(1,21,1)



#list3 = [int(i) for i in list(list2) if i%2==0]
list3 = list2[list2%2==0]



list4 = list2.reshape(4,5)



list5  = (list4**2).sum(axis=1)
#print(list5)


#第三题
list6 = np.random.rand(10,10)
print(list6.max(),list6.min())
print(list6.argmax(axis=1))
list6[list6<0.2] = 0
list6[list6>0.8] = 1
print(list6)
