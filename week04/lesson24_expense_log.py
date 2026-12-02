# 第 4 周 综合练习 · 保存消费并重新统计

from expense_package.expense_tools import load_expenses, summarize_expenses

"""
用 input() 读取消费名称和金额，用 float() 转换金额，然后调用 append_expense()。
等写入函数结束后，用 load_expenses() 从同一个文件读回全部记录。
用 summarize_expenses() 统计，并打印笔数和总额。
"""

def append_expense(filename, name, amount):
    with open(filename , "a", encoding="utf-8") as file:
        file.write(f"{name},{amount}\n")


filename = "expenses_log.txt"

name = input("name:")
amount = float(input("amount:"))
append_expense(filename,name,amount)
records = load_expenses(filename)
count, total = summarize_expenses(records)

print("笔数", count)
print("总额", total, "元")
