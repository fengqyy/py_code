# 第一课 定义和调用函数
# 先从课件里的无参函数开始。这次只看函数什么时候执行。

# def show_title():
#     print("钱包余额计算器")

# print("准备开始")
# show_title()
# show_title()

"""
def 定义了一个名叫 show_title 的函数。
括号里是空的，表示它不需要接收数据。
定义时，缩进里的 print() 不会执行。
每次运行到 show_title()，才会执行一次函数里的代码。
"""

# len()
# Python 自带的函数。把字符串放进括号里，它会返回字符数

# text = "banana"
# print(len(text))  # 6


# text = "banana"
# count = 0

# for char in text:
#     count +=1

# print("手动计数", count)
# print("len 的结果", len(text))

def show_balance(balance, first_expense, second_expense):
    remaining = balance - first_expense - second_expense
    print("剩余余额", remaining, "元")

# show_balance(50, 7.5, 10)

# # 练习
# show_balance(20.5,3,3.5)


# return 把算好的值交回调用处。
# 调用处可以把它存起来、打印出来，或者接着计算。

def remaining_balance(balance, first_expense, second_expense):
    remaining = balance - first_expense - second_expense
    return remaining

# result = remaining_balance(50, 7.5, 10)
# print(result)      # 32.5
# print(result - 2)  # 30.5
# print(result-5)
# print(result)

# None 
"""
函数执行到末尾，如果没有遇到 return 值，Python 会自动返回 None，表示这次调用没有提供结果。
只写一个 return 也会返回 None。
"""

# printed_result = show_balance(50, 7.5, 10)
# returned_result = remaining_balance(50, 7.5, 10)

# print("show_balance 返回", printed_result)
# print("remaining_balance 返回", returned_result)


# # is None 专门检查一个值是不是 None。 
# print(printed_result is None)  # True

#余额不足时返回 None，能付款时返回扣款后的余额。

# def pay(balance, price):
#     if price > balance:
#         return None
#     return balance - price

# # result = pay(20, 25)
# # result = pay(15,20)
# # result = pay(20,15)
# result = pay(20, 20)



# if result is None:
#     print("余额不足")
# else:
#     print("付款后剩余", result, "元")


# 如何用 None 初始化变量

# last_payment = None
# # price = 25
# price = 15

# result = pay(20, price)

# if result is not None:
#     last_payment = price

# if last_payment is None:
#     print("还没有成功付款记录")
# else:
#     print("最近一笔成功付款", last_payment, "元")


# price = 25    还没有成功付款记录
# price = 15    最近一笔成功付款 15 元



# 给 pay() 写一个文档字符串

def pay(balance, price):
    """尝试付款并返回扣款后的余额。

    :param balance: 付款前的钱包余额，单位为元。
    :param price: 本次要支付的金额，单位为元。
    :return: 余额不足时返回 None，否则返回扣款后的余额。
    """
    print("进入 pay")
    if price > balance:
        return None
    return balance - price


# help(pay)  # 查看 pay() 的文档字符串



# 函数嵌套

# def checkout(balance, price):
#     print("准备付款")
#     result = pay(balance, price)
#     print("付款结果", result)

# checkout(20, 15)
# checkout(20, 25)



# 局部变量的作用域

def checkout(balance, price):
    print("准备付款")
    result = pay(balance, price)
    print("付款结果", result)

# checkout(20, 15)
# print(result)


# 全局变量的作用域

# wallet_balance = 20

# def show_wallet():
#     print("钱包余额", wallet_balance, "元")

# show_wallet()

# wallet_balance = 35
# show_wallet()



# 在函数内给同名变量赋值，以及用 global 修改外层余额

# wallet_balance = 20

# def update_wallet():
#     wallet_balance = 35
#     print("函数内", wallet_balance)  # 35

# update_wallet()
# print("函数外", wallet_balance)   #



wallet_balance = 20

def update_wallet():
    global wallet_balance 
    # global 告诉 Python，这个函数里的 wallet_balance 指的是模块顶层的那个变量。
    # 因此，调用函数里的赋值会把顶层余额改成 35。
    wallet_balance = 35
    print("函数内", wallet_balance)   # 35

update_wallet()
print("函数外", wallet_balance)   # 35