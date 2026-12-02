# 第 07 章 函数进阶

# 1. 函数的多返回值
# 一个函数可以用一条 return 把消费笔数和总额一起交给调用处。
# Python 会把两个结果打包成一个元组，再按顺序交给左边的两个变量。这个过程叫解包。
# def summarize_expenses(expenses):
#     count = len(expenses)
#     total = sum(expenses)
#     return count, total

# expense_count, total_amount = summarize_expenses([7.5, 10, 2])
# print("笔数", expense_count)
# print("总额", total_amount)
# expense_count, total_amount = summarize_expenses([])
# print("笔数", expense_count)
# print("总额", total_amount)



# 对比位置参数和关键字参数，看看什么时候可以交换实参的顺序。
# 位置实参按顺序对应参数名，关键字实参按名字对应。
# def balance_after_expense(balance, expense):
#     return balance - expense

# print(balance_after_expense(50, 10))                  # 40
# print(balance_after_expense(expense=10, balance=50))  # 40
# balance_after_expense(50, expense=10)
# print(balance_after_expense(10, 50))  # -40



# 默认参数，看看调用时省略实参会用什么值。
# 在函数定义里写 expense=10，就给 expense 设了一个默认值。
# def balance_after_expense(balance, expense=10):
#     return balance - expense

# print(balance_after_expense(50))              # 40
# print(balance_after_expense(50, 7))           # 43
# print(balance_after_expense(50, expense=0))   # 50



# *args 接收数量不固定的消费金额。
# 函数定义里写 *amounts，Python 就会把传入的位置实参按顺序收集成一个元组。
# def total_expenses(*amounts):
#     print("收到的金额", amounts, type(amounts))
#     return sum(amounts)

# print("总额", total_expenses(7.5, 10, 2))
# print("总额", total_expenses(15))
# print("总额", total_expenses())



# **kwargs 接收带名称的消费金额，看看函数里会得到什么字典。
# 在函数定义里写 **expenses，Python 就会把传入的关键字实参收集成一个字典。
# def total_named_expenses(**expenses):
#     print("收到的记录", expenses, type(expenses))
#     return sum(expenses.values())

# print("总额", total_named_expenses(lunch=15, bus=2))
# print("总额", total_named_expenses())



# 把一个函数作为实参传给另一个函数。
# 这次把统计方法本身传给函数。
# 同一组消费金额，传入 sum 就求总额，传入 max 就找最大的一笔。
# def calculate(expenses, operation):
#     return operation(expenses)

# amounts = [7.5, 10, 2]
# print(calculate(amounts, sum))  # 19.5
# print(calculate(amounts, max))  # 10
# print(calculate(amounts, len))  # 3



# lambda 临时传入一个自定义的统计规则。
# lambda 在调用处写一个临时函数，让它计算平均消费。
# def calculate(expenses, operation):
#     return operation(expenses)

# amounts = [7.5, 10, 2]

# average = calculate(
#     amounts,
#     lambda expenses: sum(expenses) / len(expenses),
# )
# print(average)

"""
lambda expenses: sum(expenses) / len(expenses))
等价于
def average_expense(expenses):
    return sum(expenses) / len(expenses)

lambda expenses: sum(expenses) / len(expenses) 中，冒号左边的 expenses 是参数，右边是要计算的表达式。
`lambda` 会自动返回表达式的结果。
等 calculate() 执行 operation(expenses) 时，这个临时函数才会收到列表并计算平均值。
"""


# 第 3 周综合练习
"""
用列表和字典保存多笔消费，再用函数统计笔数和总额。
"""

# records = [
#     {"name": "午餐", "amount": 7.5},
#     {"name": "咖啡", "amount": 10},
#     {"name": "公交", "amount": 2},
# ]

records = []

def summarize_expenses(records):
    count = len(records)
    total = 0
    for record in records:
        total += record["amount"]
    return count, total

count, total = summarize_expenses(records)
print("笔数", count)
print("总额", total)

