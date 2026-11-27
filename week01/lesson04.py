# 第 1 周综合练习 · 钱包余额计算器

money_start = float(input("初始余额："))
price1 = float(input("第一笔花费："))
price2 = float(input("第二笔花费：")) 

# money_start = float(money_start)
# price1 = float(price1)
# price2 = float(price2)

print("花费合计：",price1+price2,"元")
print("剩余余额：",money_start-price1-price2,"元")