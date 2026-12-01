# 2. 元组 tuple

# 元组（tuple）和列表一样，可以按顺序保存多个值，也可以用下标取值。
# expenses = (7.5, 10, 2)
# print(type(expenses)) # <class 'tuple'>
# print(expenses[0])  # 7.5

"""
定义元组时，这里用圆括号 () 和逗号。
取值时仍用方括号 []，正下标从 0 开始，负下标从 -1 开始。
空元组可以写 () 或 tuple()。
只有一个元素时，逗号不能省略。 (15,) 是元组，`(15)` 是整数。
"""

# print(expenses[1])  # 10
# print(expenses[-1])  # 2


# 用两个下标从嵌套元组中取值。
# 嵌套元组就是元组里的元素也是元组。
# daily_expenses = ((7.5, 10), (2, 15, 8))
# print(daily_expenses[1])     # (2, 15, 8)，取出第二天
# print(daily_expenses[1][0])  # 2，再取当天第一笔

# print(daily_expenses[1][2]) # 8，取出第二天的第三笔
# print(daily_expenses[1][-1]) # 8，取出第二天的最后一笔


# index()、`count()` 和 len() 查询元组。
"""
| 写法                 | 得到什么                                                 |
|---                   |---                                                      |
| `expenses.index(15)` | 第一个 `15` 的下标，从 `0` 开始。找不到时会报 `ValueError` |
| `expenses.count(15)` | `15` 出现的次数。找不到时返回 `0`                         |
| `len(expenses)`      | 元组的元素总数，重复元素也各算一个                         |
"""
# expenses = (7.5, 15, 12, 2, 15)

# print(expenses.index(15))
# print(expenses.count(15))
# print(len(expenses))


# while 和 for 遍历元组
# expenses = (7.5, 15, 12, 2, 15)

# print("while 遍历")
# index = 0
# while index < len(expenses):
#     print(expenses[index])
#     index += 1

# print("for 遍历")
# for amount in expenses:
#     print(amount)


# 元组的不可变性
# 元组不可变，意思是不能替换元组某个位置上的元素。
# 如果那个元素本身是列表，列表里的内容仍然可以改。

# record = ("午餐", [10, 2])
# # record[1] = [12, 2]  # TypeError

# record[1][0] = 12
# print(record)


# 元组综合练习
"""
按顺序完成这四步：
1. 用 index() 查找并打印年龄 11 的下标。
2. 用下标取出并打印学生姓名。
3. 用下标取出爱好列表，再用 remove() 删除 "football"。
4. 在同一个爱好列表上用 append() 加入 "coding"，最后打印整个 student。
"""
student = ("周杰轮", 11, ["football", "music"])

print(student.index(11))
print(student[0])
print(student[2])
student[2].remove("football")
print(student)
student[2].append("coding")
print(student)