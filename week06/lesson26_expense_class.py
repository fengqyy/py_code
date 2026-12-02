"""
舍    面向对象 lesson27 开始

"""


# 第 6 周 面向对象


# 第 1 课 · 类、对象和属性

"""
class Expense: 定义一个类。`pass` 是占位语句，让我们可以先定义一个空类。
Expense() 创建一个对象，`lunch` 是用来访问这个对象的变量。
lunch.name 和 lunch.amount 是这个对象的属性，分别保存名称和金额。
"""

# class Expense:
#     pass

# # `Expense` 的类体是空的。`name` 和 amount 是在创建 lunch 对象之后，通过赋值加上去的。
# lunch = Expense()     # 此时 lunch 还没有 name 和 amount
# lunch.name = "午餐"    # 给 lunch 添加 name 属性
# lunch.amount = 7.5     # 给 lunch 添加 amount 属性
# print(lunch.name, lunch.amount)

# lunch.amount = 8       # amount 已存在，这次是修改它的值
# print(lunch.name, lunch.amount)

# bus = Expense()
# bus.name = "公交"
# bus.amount = 2
# print(bus.name,bus.amount)


# __init__()，在创建对象时就设置名称和金额。
# __init__() 是初始化方法。
# 每次写 Expense("午餐", 7.5) 创建对象时，Python 都会自动调用它，把名称和金额存到这个新对象上。
# self 就是当前正在操作的那个对象。在 __init__() 里，它指向刚创建的对象，Python 会自动传入它。

# class Expense:
#     def __init__(self, name, amount):
#         self.name = name
#         self.amount = amount

# lunch = Expense("午餐", 7.5)
# bus = Expense("公交", 2)

# print(lunch.name, lunch.amount)
# print(bus.name, bus.amount)

# lunch.amount = 8
# print(lunch.name, lunch.amount)



# Expense 加一个实例方法，用 self 读取当前对象的名称和金额。
# 在 Expense 类里加一个 show(self) 方法。
# 它和 __init__() 缩进对齐，通过 self 读取当前对象的名称和金额。

# class Expense:
#     def __init__(self, name, amount):
#         self.name = name
#         self.amount = amount

#     def show(self):
#         print(f"{self.name} {self.amount:.2f} 元")

# lunch = Expense("午餐", 7.5)
# bus = Expense("公交", 2)

# lunch.show()
# bus.show()
# lunch.amount = 8
# lunch.show()




class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

    def show(self):
        print(f"{self.name} {self.amount:.2f} 元")

lunch = Expense("午餐", 7.5)
bus = Expense("公交", 2)

lunch.amount = 8
expenses = [lunch, bus]
total = 0

for expense in expenses:
    expense.show()
    total += expense.amount

print("笔数", len(expenses))
print(f"总额 {total:.2f} 元")
