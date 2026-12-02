# write() 把消费记录写入一个新文件，再读回来核对。
# 用 "w" 模式打开文件，`write()` 就能把字符串写进去。
# 如果文件不存在，Python 会创建它。
# 如果文件已存在，`"w"会先清空它。
# with open("expenses_written.txt", "w", encoding="utf-8") as file:
#     file.write("午餐,7.5\n")  # write() 不会自动换行，所以每条记录末尾都写上 \n
#     file.write("公交,2\n")

# with open("expenses_written.txt", "r", encoding="utf-8") as file:
#     content = file.read()

# print(content, end="")



# "a" 模式在文件末尾追加第三笔消费。
# "a" 是追加模式，会把新内容写在文件末尾。
# with open("expenses_written.txt", "a", encoding="utf-8") as file:
#     file.write("咖啡,10\n")

# with open("expenses_written.txt", "r", encoding="utf-8") as file:
#     print(file.read(), end="")



# try/except FileNotFoundError 处理文件找不到的情况。
# try 里放可能找不到文件的读取代码。
# 若 open() 抛出 FileNotFoundError，Python 就跳到对应的 except，显示你写的提示。

# #filename = "expenses.txt"
# filename = "messing_expenses.txt"
# try:
#     with open(filename, "r", encoding="utf-8") as file:
#         print(file.read())
# except FileNotFoundError:
#     print(f"找不到文件 {filename}")



# except ValueError 处理金额无法转换成数字的情况。
# float("abc") 会抛出 ValueError。
# 把转换放进循环内的 try，这样遇到一条无效记录时，可以用 continue 跳过它，再读下一行。
# total = 0

# with open("expenses_invalid.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         name, amount_text = line.strip().split(",")

#         try:
#             amount = float(amount_text)
#         except ValueError:
#             print(f"跳过{name}，金额无效 {amount_text!r}")  # amount_text!r 显示原始字符串
#             continue

#         total += amount




# 处理缺少逗号的记录。它会在拆分并解包时出错，比金额转换更早。
# "咖啡abc".split(",") 会正常返回 ["咖啡abc"]。
# 接下来的解包才会报 ValueError，因为左边有 name 和 amount_text 两个变量，右边只有一项。

# total = 0

# with open("expenses_invalid.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         clean_line = line.strip()

#         try:
#             name, amount_text = clean_line.split(",")
#         except ValueError:
#             print(f"跳过格式错误的记录 {clean_line!r}")
#             continue

#         try:
#             amount = float(amount_text)
#         except ValueError:
#             print(f"跳过{name}，金额无效 {amount_text!r}")
#             continue

#         total += amount

# print("总额", total, "元")




# 把文件找不到和单行数据错误的处理合到同一个读取函数里。
# def load_expenses(filename):
#     records = []

#     try:
#         with open(filename, "r", encoding="utf-8") as file:
#             for line in file:
#                 clean_line = line.strip()

#                 try:
#                     name, amount_text = clean_line.split(",")
#                 except ValueError:
#                     print(f"跳过格式错误的记录 {clean_line!r}")
#                     continue

#                 try:
#                     amount = float(amount_text)
#                 except ValueError:
#                     print(f"跳过{name}，金额无效 {amount_text!r}")
#                     continue

#                 records.append({"name": name, "amount": amount})

#     except FileNotFoundError:
#         print(f"找不到文件 {filename}")

#     return records

# def summarize_expenses(records):
#     count = len(records)
#     total = 0
#     for record in records:
#         total += record["amount"]
#     return count, total

# # records = load_expenses("expenses_invalid.txt")
# records = load_expenses("invalid.txt")

# count, total = summarize_expenses(records)
# print("笔数", count)
# print("总额", total, "元")





