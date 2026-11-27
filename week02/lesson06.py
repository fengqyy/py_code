# 第 2 周 第 2 课 · 用 else 处理余额不足

"""

balance = 20
price = 20

print(balance >= price)   

if balance >= price :
    print("余额够付")
else:
    print("余额不足")  

print("检查结束")

"""

# 动手练习 

balance = float(input("余额："))
price = float(input("价格："))

print(balance >= price)   

if balance >= price :
    print("余额够付")
else:
    print("余额不足， 还差", price-balance,"元")  

print("检查结束")