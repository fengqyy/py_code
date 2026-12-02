# 第 4 周 
 
# 读取文本文件
"""
"r" 表示以读取模式打开文件。
`read()` 把两行内容读成一个字符串，中间保留换行。
`close()` 关闭文件，已经读到 content 里的文字仍然可以使用。
"""
# file = open("expenses.txt", "r", encoding="utf-8")
# content = file.read()
# file.close()

# print(content)



# with open(...) 读取同一个文件，让 Python 在离开 with 代码块时自动关闭文件。
# 用 with open(...) as file: 打开文件时，Python 会在离开缩进块时自动关闭文件。
# with open("expenses.txt", "r", encoding="utf-8") as file:
#     content = file.read()
#     print("块内已关闭？", file.closed)

# print("块外已关闭？", file.closed)
# print(content)



# for line in file 逐行读取消费记录。
# with open("expenses.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         # print(line,end="")  # end="" 避免 print() 再加一个换行
#         print(repr(line)) # repr() 显示换行符



# strip() 去掉行尾换行，再用 split(",") 拆出消费名称和金额。
"""
拿第一笔消费走一遍：
1. line 是 '午餐,7.5\n'，`strip()` 去掉行尾换行，得到 '午餐,7.5'。
2. split(",") 按英文逗号拆成 ['午餐', '7.5']。
3. 用你学过的解包，`name` 接收第一项，`amount_text` 接收第二项。
"""
# python .\lesson20_read.py 


# float(amount_text) 把金额转成数字，再在循环里累加，算出两笔消费的总额。
# total = 0

# with open("expenses.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         clean_line = line.strip()
#         name, amount_text = clean_line.split(",")
#         amount = float(amount_text)
#         total += amount

# print("总额", total, "元")




# 把每行读出的名称和金额存成字典，再放进列表，接上第 3 周的消费统计函数。
def summarize_expenses(records):
    count = len(records)
    total = 0
    for record in records:
        total += record["amount"]
    return count, total

records = []

with open("expenses.txt", "r", encoding="utf-8") as file:
    for line in file:
        name, amount_text = line.strip().split(",")
        record = {"name": name, "amount": float(amount_text)}
        records.append(record)

print(records)

count, total = summarize_expenses(records)
print("笔数", count)
print("总额", total, "元")