# 列表、元组、字符串、集合和字典  通用操作
"""
| 容器          | 怎么取值       | 能否原地修改           | 重复规则 |
|---           |---             |---                    |---        |
| 列表 `list`  | 按下标          | 可以                  | 元素可重复 |
| 元组 `tuple` | 按下标          | 各位置的元素不可替换    | 元素可重复 |
| 字符串 `str` | 按下标          | 字符不可替换           | 字符可重复 |
| 集合 `set`   | 用 `for` 取元素 | 可以                  | 元素唯一   |
| 字典 `dict`  | 按键取值        | 可以                  | 键唯一，值可重复 |

"""


# len() 和 for
# values = [15, 10, 15]
# values = (15, 10, 15)
# values = "aba"
# values = {15, 10}
# values = {"午餐": 15, "公交": 2}
# print("长度", len(values))
# for item in values:
#     print(item)



# max() 和 min()
# max() 取最大项，`min()` 取最小项。
# 对数字按数值比较，对字符按字符顺序比较
# values = [15, 10, 15]
# print(max(values), min(values))  # 15 10

# print(max("aba"), min("aba"))

# expenses = {"午餐": 15, "公交": 2}
# print(max(expenses), min(expenses))
# print(max(expenses.values()), min(expenses.values()))



#  list()、`tuple()`、`str()` 和 set() 做容器转换。
# values = (15, 10, 15)

# as_list = list(values)
# as_tuple = tuple(values)
# as_text = str(values)
# as_set = set(values)

# print(as_list, type(as_list))
# print(as_tuple, type(as_tuple))
# print(as_text, type(as_text))
# print(as_set, type(as_set))

# print(list("aba"))
# print(list({"午餐": 15, "公交": 2}))



# sorted() 练习升序和降序，观察它返回什么类型。
# values = (15, 10, 15, 2)

# ascending = sorted(values)
# descending = sorted(values, reverse=True)

# print("升序", ascending, type(ascending))
# print("降序", descending, type(descending))
# print("原元组", values)



# 字符串排序时，Python 怎样逐个字符比较
"""
Python 排序字符串时，会从左到右比较同一位置的字符。
遇到第一个不同的字符，就按它们的 Unicode 码点决定顺序。
如果前面的字符都相同，而其中一个字符串先读完，较短的排在前面。
| 比较 | 为什么成立 |
|---|---|
| `"ab" < "b"` | 第一位就不同，`a` 排在 `b` 前 |
| `"aa" < "ab"` | 第一位都是 `a`，第二位的 `a` 排在 `b` 前 |
| `"a" < "aa"` | 第一位相同，`"a"` 先读完 |
"""
# words = ["ab", "b", "aa", "a"]
# print(sorted(words))



# 综合练习 · 幸运数字 6
"""
输入一个正整数 n，先生成从 1 到 n 的列表 nums，
再把能被 6 整除的数放进新列表 lucky。
最后打印两个列表。
"""
# n = int(input("请输入一个正整数："))
# nums = list(range(1, n + 1))
# lucky = []

# for number in nums:
#     # 用 if 判断 number 除以 6 的余数是否为 0
#     if number % 6 == 0:
#     # 条件成立时，用 append() 把 number 加入 lucky
#         lucky.append(number) 

# print("原列表", nums)
# print("幸运数字", lucky)



# 嵌套列表把 8 名讲师随机分到 3 个教室。

# 把三个教室表示成 [[], [], []]。
# 外层下标 0、1、2 对应三个教室，每个内层列表保存分到那个教室的讲师。

import random

teachers = ["A", "B", "C", "D", "E", "F", "G", "H"]
rooms = [[], [], []]

for teacher in teachers:
    room_index = random.randint(0, 2)
    # 用 room_index 取出教室列表，再用 append() 加入 teacher
    rooms[room_index].append(teacher)

print("教室 1", rooms[0])
print("教室 2", rooms[1])
print("教室 3", rooms[2])
print("总人数", len(rooms[0]) + len(rooms[1]) + len(rooms[2]))