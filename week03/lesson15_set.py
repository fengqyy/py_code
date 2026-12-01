# 4. 集合 set

# 集合 set 只保留不同的元素。 
# 用 set(列表) 可以把列表里的元素放进一个集合。
# 相同的值出现多次，集合里也只保留一份。
# expenses = [7.5, 15, 12, 2, 15]
# unique_expenses = set(expenses) # 集合不保证按原列表的顺序显示。

# print(unique_expenses)
# print("去重前", len(expenses))
# print("去重后", len(unique_expenses))



# 创建空集合, 看看 set() 和 {} 的区别
# set() 创建空集合，`{}` 创建空字典。
# 两者的长度都是 0，可以用 type() 区分。
# empty_set = set()
# empty_dict = {}

# print(type(empty_set), len(empty_set))    # <class 'set'> 0
# print(type(empty_dict), len(empty_dict))  # <class 'dict'> 0

# print(type({15}))  # <class 'set'>
# print(len({15}))   # 1



# add() 往集合里加元素，看看添加重复值时长度会不会增加。
# 集合.add(元素) 会把一个元素加入集合。
# unique_expenses = {15}

# unique_expenses.add(10)
# print(unique_expenses, len(unique_expenses))

# unique_expenses.add(15)
# print(unique_expenses, len(unique_expenses))



# remove() 删除集合中的元素，看看删除一个不存在的值时会发生什么。
# 集合.remove(元素) 会按值删除元素。

# unique_expenses = {10, 15}

# unique_expenses.remove(10)
# print(unique_expenses)  # {15}

# unique_expenses.remove(10)  # KeyError: 10



# pop() 从集合中取出并删除一个元素。
# 集合.pop() 会取出并删除一个元素，同时把它返回。
# 集合没有下标，所以这里直接写 pop()。Python 不保证会取出哪个元素。
# 对空集合调用 pop() 会报 KeyError。
# unique_expenses = {10, 15, 20}
# removed = unique_expenses.pop()

# print("取出的金额", removed)
# print("剩余集合", unique_expenses)
# print("剩余个数", len(unique_expenses))



# clear() 清空集合，观察空集合打印出来是什么样子。
# unique_expenses = {15, 20}
# unique_expenses.clear()

# print(unique_expenses)
# print(len(unique_expenses))



# difference() 找出只在第一个集合里出现的元素。
# A.difference(B) 返回一个新集合，里面是属于 A、但不属于 B 的元素。这个结果叫差集。
# day_1 = {10, 15, 20}
# day_2 = {15, 25}

# only_day_1 = day_1.difference(day_2)
# print(only_day_1)  # {10, 20}
# print(day_1)  
# print(day_2)  

# print(day_2.difference(day_1))



# difference_update() 把差集直接写回调用它的集合。
# A.difference_update(B) 会从 A 本身删掉也出现在 B 里的元素，并返回 None
# day_1 = {10, 15, 20}
# day_2 = {15, 25}

# result = day_1.difference_update(day_2)

# print("第一天", day_1)
# print("第二天", day_2)
# print("返回值", result)



# union() 把两天出现过的金额合并成一个集合。
# A.union(B) 会返回一个新集合，包含两边出现过的所有元素。
# 两边都有的值只放进去一次。这个结果叫并集。
# day_1 = {10, 15, 20}
# day_2 = {15, 25}

# all_amounts = day_1.union(day_2)

# print(all_amounts)
# print(len(all_amounts))



# for 逐个读取集合里的金额。
# day_1 = {10, 15, 20}
# day_2 = {15, 25}

# all_amounts = day_1.union(day_2)

# for amount in all_amounts:
#     print(amount)



# 「信息去重」练习
# 用 for 和 add() 把有重复项的列表逐个放进集合。
names = [
    "黑马程序员", "传智播客", "黑马程序员", "传智播客",
    "itheima", "itcast", "itheima", "itcast", "best",
]

unique_names = set()

for name in names:
    # 在这里用 add() 把当前的 name 加进集合
    unique_names.add(name)

print("去重前", len(names))
print("去重后", len(unique_names))
print(unique_names)
