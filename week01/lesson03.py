# 第三课 键盘输入与类型转换

# price_text = input("面包多少钱？")
# print("输入的类型是",type(price_text))

# price = float(price_text)
# print("转换后的类型是",type(price))

# print("钱包还剩",33-price,"元") 

# """
# 让程序先问钱包有多少钱，再问买东西花了多少钱。
# 用 int() 转换余额，用 float() 转换花费，然后打印剩余金额。
# """

money_text = input("钱包有多少钱？") 
money = int(money_text)

price_text = input("面包多少钱？")
print("输入的类型是",type(price_text))

price = float(price_text)
print("转换后的类型是",type(price))

print("钱包还剩",money - price,"元") 