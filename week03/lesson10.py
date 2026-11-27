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

printed_result = show_balance(50, 7.5, 10)
returned_result = remaining_balance(50, 7.5, 10)

print("show_balance 返回", printed_result)
print("remaining_balance 返回", returned_result)


# is None 专门检查一个值是不是 None。 
print(printed_result is None)  # True