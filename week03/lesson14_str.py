# 3. 字符串 str

# 字符串也可以像列表和元组一样按下标取值。每次取出的是一个长度为 1 的字符串。
# text = "Python"
# print(text[0])   # P
# print(text[-1])  # n

# print(text[3])   # h
# print(text[-3])  # h


# 字符串的不可变性
# 字符串和元组一样，可以用下标读取，但不能用下标替换元素。
# text = "Python"
# # text[0] = "p"  # TypeError: 'str' object does not support item assignment
# text = "python"   # 让变量 text 指向一个新的字符串 "python"。
# print(text)  


# index() 查找子串的起始下标。
# 子串是字符串中连续的一段字符。
# `字符串.index(子串)` 返回这段字符第一次出现时的起始下标，下标从 0 开始。

# text = "Python"
# print(text.index("tho"))  # 2，"tho" 从下标 2 的 t 开始
# # 列表的 index() 一样，找不到时会报 ValueError。

# text = "banana"
# print(text.index("ana"))  # 1，"ana" 从下标 1 的 a 开始


# replace() 替换子串
# 字符串.replace(旧子串, 新子串) 会返回替换后的字符串。
# 默认会替换所有匹配的位置，原来的字符串保持原样。
# text = "banana"
# new_text = text.replace("a", "o")

# print("原字符串", text)
# print("替换结果", new_text)


# split() 按分隔符把字符串拆成列表。
# 字符串.split(分隔符) 会在每个分隔符的位置把字符串切开，返回一个字符串列表。
# 分隔符本身不会出现在结果里。
# text = "午餐,10,已付款"
# parts = text.split(",")

# print(parts)  # ['午餐', '10', '已付款']

# print(type(parts[1]))   # <class 'str'>
# print(type(int(parts[1])))  # <class 'int'>


# strip() 去掉字符串首尾的空白。
# 字符串.strip() 会去掉开头和结尾的空白，返回清理后的字符串。文字中间的空格会保留。
# text = "  午餐 已付款  "
# clean_text = text.strip()

# print(f"[{text}]")
# print(f"[{clean_text}]")


# strip() 传参数，从首尾移除指定字符。
# print("21午餐11".strip("12"))  # 午餐
# 这里左边的 21 和右边的 11 都被去掉了，因为 "12" 指定的是可以移除的两个字符，顺序不限。

# text = "211午餐12已付款221"
# print(text.strip("12"))


# count() 统计子串出现的次数。
# 字符串.count(子串) 返回子串出现的次数。
# 找不到时返回 0，有重叠时只统计互不重叠的匹配。
# text = "banana"

# print(text.count("a")) # 3
# print(text.count("ana")) # 1
# print(text.count("z")) # 0


# len() 统计字符串长度，看看空格算不算一个字符。
# 空格也算一个字符。 len() 会把字符串中的每个空格计入长度，无论它在中间还是首尾。
# print(len("午餐"))
# print(len("午 餐"))
# print(len(" 午餐 "))


# while 按下标遍历字符串，再用 for 直接逐个读取字符。
# text = "午 餐"

# print("while 遍历")
# index = 0
# while index < len(text):
#     print(f"[{text[index]}]")
#     index += 1

# print("for 遍历")
# for char in text:
#     print(f"[{char}]")


#  字符串综合练习
"""
按顺序完成三步：
1. 用 count() 统计子串 "it" 出现了几次，打印次数。
2. 用 replace() 把所有空格替换成 "|"，把返回的字符串存入 new_text 并打印。
3. 用 split() 按 "|" 拆分 new_text，打印得到的列表。
"""
# text = "itheima itcast boxuegu"
# print(text.count("it"))
# new_text = text.replace(" ", "|")
# print(new_text)
# print(new_text.split("|"))







# 切片
# 用 字符串[起始下标:结束下标] 取出连续的一段字符。
# text = "Python"
# print(text[1:4])  # yth
# print(text[2:5])  # tho


# 省略切片的起始下标或结束下标。
# 在普通的从左往右切片里，省略起点就从头取，省略终点就取到末尾。
# text = "Python"

# print(text[:2])  # 从头取，到下标 2 前停下
# print(text[4:])  # 从下标 4 开始，取到末尾
# print(text[:])   # 从头取到末尾


# 给切片加上步长，试试每隔一个字符取一次。
# 切片可以写成 字符串[起始下标:结束下标:步长]。
# text = "Python"
# print(text[::2])  # Pto
# print(text[1:5:2])  # yh


# 负步长，用 [::-1] 倒序读取字符串。
# 步长为 -1 时，每取一个字符，下标就减 1，所以切片会从右往左取值。
# text = "Python"
# print(text[::-1])  # nohtyP
# print(text[4:1:-1])  # oht
# 下标 4 开始往左走。结束下标仍然不包含在内，所以到下标 1 前就停下。


# 同样的切片语法取出列表和元组的一部分，观察结果的类型。
# 列表和元组都能用 [起始下标:结束下标] 切片。
# expenses_list = [7.5, 10, 2, 15]
# expenses_tuple = (7.5, 10, 2, 15)

# list_part = expenses_list[1:3]
# tuple_part = expenses_tuple[1:3]

# print(list_part, type(list_part))
# print(tuple_part, type(tuple_part))


# 切片综合练习
text = "万过薪月，员序程马黑来，nohtyP学"
reversed_text = text[::-1]
print(reversed_text)  # 学Python，来黑马程序员，月薪过万
start = reversed_text.index("黑")
print(reversed_text[start:start+5])

