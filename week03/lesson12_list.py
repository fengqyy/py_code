# 第 06 章数据容器

# 1. 列表 list
# 列表可以用一个变量按顺序保存多笔消费。

# expenses = [7.5, 10, 2]

# print(expenses)  # [7.5, 10, 2]
# print(expenses[0])  # 7.5
# print(expenses[-1])  # 2

"""
方括号里的位置编号叫下标，也叫索引。
从前往后数，第一项是 [0]，第二项是 [1]。
从后往前数，最后一项是 [-1]，倒数第二项是 [-2]。
"""

# print(expenses[-2]) # 10

# 空列表、混合类型列表和嵌套列表。
# 列表可以是空的，可以存不同类型的值，也可以把另一个列表当作元素。

# # 空列表 适合表示「还没有消费记录」。
# expenses = []
# print(expenses)  # []
# print(len(expenses))  # 0，列表里没有元素

# # 混合类型列表 可以把一笔消费的几种信息放在一起。
# # 下面三个元素分别是名称、金额和是否已付款。
# expense = ["午餐", 10, True]
# print(expense[1])  # 10

# # 嵌套列表 可以用来按天分组。
# # 下面的外层列表存了两天，每一天的消费又是一个列表。
# daily_expenses = [[7.5, 10], [2, 15]]
# print(daily_expenses[1])     # [2, 15]，取出第二天
# print(daily_expenses[1][0])  # 2，再取当天第一笔

# # 两个下标从左到右读：先选哪一天，再选那天的第几笔。
# print(daily_expenses[1][1]) # 15，取出第二天的第二笔

# append() 给列表添加一笔消费。
# append() 把一个元素加到列表末尾。

# expenses = []

# expenses.append(7.5)
# print(expenses)  # [7.5]
# expenses.append(10)
# print(expenses)  # [7.5, 10]
# print(len(expenses))  # 2，列表里有两笔消费

# extend() 一次追加多笔消费，它和 append() 有什么区别。
# extend([2, 15]) 把 2 和 15 逐个加到末尾。
# `append([2, 15])` 把整个 [2, 15] 作为一个元素加到末尾，所以会得到一个嵌套列表。

# expenses_extend = [7.5, 10]
# expenses_append = [7.5, 10]

# expenses_extend.extend([2, 15])
# expenses_append.append([2, 15])

# print(expenses_extend, len(expenses_extend))
# print(expenses_append, len(expenses_append))

# insert() 把一笔消费插入指定位置。
# insert(下标, 元素) 会把新元素插到指定下标，原来在那个位置的元素和它后面的元素都往右挪一格。

# expenses = [7.5, 10, 2]
# expenses.insert(0, 5)  # 在第一笔之前插入 5 元
# print(expenses)       # [5, 7.5, 10, 2]

# expenses = [7.5, 10, 2]
# expenses.insert(1, 15) 
# print(expenses)       


# 下标直接修改一笔消费金额，观察列表长度是否变化。
# 用 列表[下标] = 新值 可以替换指定位置的元素。
# expenses = [7.5, 15, 10, 2]
# expenses[0] = 8
# print(expenses)       # [8, 15, 10, 2]
# print(len(expenses))  # 4

# expenses = [7.5, 15, 10, 2]
# expenses[2] = 12
# print(expenses)       # [7.5, 15, 12, 2]
# print(len(expenses))  # 4



# index() 根据金额查找下标。
# expenses.index(金额) 会从左往右找，返回第一个匹配项的下标。
# expenses = [7.5, 15, 12, 2, 15]
# print(expenses.index(12))  # 2，因为 12 是第三项
# print(expenses.index(15))  # 1，因为 15 是第二项，虽然还有一笔 15 在最后

# count() 统计 15 一共出现了几次。
# expenses = [7.5, 15, 12, 2, 15]
# print(expenses.count(15))
# print(expenses.count(99))

# remove() 删除一笔 15 元的消费
# remove(15) 会从左往右找，删除第一个等于 15 的元素。
# expenses = [7.5, 15, 12, 2, 15]
# expenses.remove(15)
# print(expenses)
# print(expenses.count(15))


# pop() 按下标删除一笔消费，并接收被删掉的金额。
# pop(下标) 会删除指定位置的元素，并把被删的值返回给你。
# expenses = [7.5, 12, 2, 15]
# removed_expense = expenses.pop(1)
# print("被删掉的金额", removed_expense)
# print("剩余消费", expenses)


# del 按下标删除，看看只需要删除、不需要接收金额时怎么写。
# expenses = [7.5, 2, 15]
# del expenses[1]
# print(expenses)
# print(len(expenses))


# clear() 一次清空列表，再用 len() 确认长度为 0。
# clear() 会一次移除列表里的所有元素。
# 调用后，`expenses` 仍然是列表，只是里面没有元素了。
# expenses = [7.5, 15]
# expenses.clear()
# print(expenses)       # []
# print(len(expenses))  # 0





# 年龄列表综合练习

"""
按顺序操作，每一步都用上一步更新后的 ages：
1. 用 append() 把 31 加到末尾。
2. 用 extend() 把 [29, 33, 30] 中的年龄逐个加到末尾。
3. 用下标取出并打印第一项和最后一项。
4. 用 index() 查找并打印 31 的下标。
5. 打印完整列表。
"""

# ages = [21, 25, 21, 23, 22, 20]
# ages.append(31)
# print(ages)
# ages.extend([29, 33, 30])
# print(ages[0])  # 第一项
# print(ages[-1])  # 最后一项
# print(ages.index(31))  # 31 的下标
# print(ages)  # 完整列表


# while 按下标逐项读取列表，再用 for 直接遍历元素。

#while 用下标逐项读取。
# expenses = [7.5, 15, 12, 2]
# expenses = []
# index = 0
# while index < len(expenses):
#     print(expenses[index])
#     index += 1

# # for 直接拿到元素。
# for amount in expenses:
#     print(amount)


# for 配合 if，把列表里的偶数筛选到一个新列表中。
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_numbers = []

# for number in numbers:
#     if number % 2 == 0:
#         # 在这里把 number 加到 even_numbers 末尾
#         even_numbers.append(number)
# print(even_numbers)

# while 做同一道题。
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_numbers_while = []
# index = 0

# while index < len(numbers):
#     number = numbers[index]
#     if number % 2 == 0:
#         # 把当前数字追加到 even_numbers_while
#         even_numbers_while.append(number)
#     # 把 index 加 1
#     index += 1

# print(even_numbers_while)


# list()
# list() 是 Python 自带的函数，用来创建列表。看括号里有没有传入内容。
# 不传参数，它会创建一个空列表，和写 [] 一样。

expenses = list()
print(expenses)  # []

expenses.append(15)
print(expenses)  # [15]

# 传入能逐个取出元素的对象，它会把取出的元素放进一个新列表。
print(list((7.5, 10, 2)))  # [7.5, 10, 2]
print(list("abc"))         # ['a', 'b', 'c']
print(list(range(1, 4)))   # [1, 2, 3]