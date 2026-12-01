# 5. 字典 dict

# 字典（dict）用键查值。每一对用 键: 值 表示。
# expenses = {"午餐": 15, "公交": 2, "咖啡": 12}

# print(expenses["午餐"])  # 15
# print(expenses["公交"])  # 2



# 字典[键] = 值
# 字典[键] = 值 有两种效果：键不存在时新增一对键值，键已存在时更新它的值。
# expenses = {"午餐": 15, "公交": 2, "咖啡": 12}

# expenses["水果"] = 8
# print(expenses, len(expenses))

# expenses["午餐"] = 18
# print(expenses, len(expenses))



# pop() 按键删除一笔消费，并接收被删掉的金额。 
# 字典.pop(键) 会删除这一对键和值，并返回被删掉的值。
# 列表的 pop() 接收下标，字典的 pop() 接收键。
# expenses = {"午餐": 18, "公交": 2, "咖啡": 12, "水果": 8}

# removed_amount = expenses.pop("公交")

# print("被删掉的金额", removed_amount)
# print("剩余消费", expenses)
# print("剩余项数", len(expenses))



# keys() 取出所有消费名称，再用 for 逐笔读取对应金额。
# expenses = {"午餐": 18, "咖啡": 12, "水果": 8}

# for name in expenses.keys():
#     amount = expenses[name]
#     print(name, amount)



# clear() 清空字典
# 字典.clear() 会移除所有键值对。
# 清空后的字典显示为 {}，空集合则显示为 set()。两者的长度都是 0。
# expenses = {"午餐": 18, "咖啡": 12, "水果": 8}
# expenses.clear()
# empty_set = set()

# print(expenses, type(expenses), len(expenses))
# print(empty_set, type(empty_set), len(empty_set))



# 嵌套字典按日期保存消费，再用两个键查金额。
# 嵌套字典就是把一个字典作为另一个字典的值。
# daily_expenses = {
#     "12月1日": {"午餐": 18, "咖啡": 12},
#     "12月2日": {"午餐": 20, "公交": 2},
# }

# print(daily_expenses["12月1日"])
# print(daily_expenses["12月1日"]["咖啡"])  # 12
# print(daily_expenses["12月2日"]["午餐"])  # 20



# 字典综合练习
"""
字典综合练习 · 升职加薪
沿用刚学的嵌套字典。外层键是员工姓名，内层字典保存部门、工资和级别。
"""
# employees = {
#     "王力鸿": {"部门": "科技部", "工资": 3000, "级别": 1},
#     "周杰轮": {"部门": "市场部", "工资": 5000, "级别": 2},
#     "林俊节": {"部门": "市场部", "工资": 7000, "级别": 3},
#     "张学油": {"部门": "科技部", "工资": 4000, "级别": 1},
#     "刘德滑": {"部门": "市场部", "工资": 6000, "级别": 2},
# }

# for name in employees.keys():
#     info = employees[name]
#     if info["级别"] == 1:
#         info["级别"] += 1
#         info["工资"] += 1000

# print(employees)





