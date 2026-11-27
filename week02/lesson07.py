# 第 2 周 第 3 课 · 用 elif 判断三种情况

"""
balance = 20
price = 20

if balance > price:
    print("付款后还有余额")
elif balance == price:
    print("刚好够付")
else:
    print("余额不足")

print("检查结束")

"""


# 动手练习
balance = float(input("余额："))
price = float(input("价格："))

print(balance >= price)   

if balance > price :
    print("付款后剩余", balance - price,"元 ")
elif balance == price :
    print("刚好够付")
else:
    print("余额不足，还差", price-balance,"元")  

print("检查结束")