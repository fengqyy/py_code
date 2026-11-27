# 第二课 整数、小数和字符串

money = 33
price = 2.5
label = "33"

print(type(money))
print(type(price))
print(type(label))
print("买面包后还剩",money - price,"元")  

"""
先猜这三个表达式的结果和类型，再用 Python 验证：
33 + 2          int
33 + 2.5        float
"33" + "2"      str
"""

print(33 + 2,type(33 + 2))
print(33 + 2.5,type(33 + 2.5))
print("33" + "2",type("33" + "2"))