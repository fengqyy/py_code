# 把 load_expenses() 和 summarize_expenses() 移到一个模块里
# 再用 import 从另一个脚本调用它们。
# 一个 .py 文件就可以作为模块。
# 模块名.函数名(...) 调用模块
# import expense_tools

# records = expense_tools.load_expenses("expenses_invalid.txt")
# count, total = expense_tools.summarize_expenses(records)

# print("笔数", count)
# print("总额", total, "元")



# from ... import ...，只导入这两个函数，再比较调用写法。
# from expense_tools import load_expenses, summarize_expenses 
# 会把这两个函数名直接引入当前脚本，所以调用时可以直接写函数名。

# from expense_tools import load_expenses, summarize_expenses

# records = load_expenses("expenses_invalid.txt")
# count, total = summarize_expenses(records)

# print("笔数", count)
# print("总额", total, "元")




# 包
"""
week04/
├── expense_package/
│   ├── __init__.py    # __init__.py 标记这个目录是一个普通的 Python 包
│   └── expense_tools.py
├── lesson23_import.py
└── expenses_invalid.txt

"""

from expense_package.expense_tools import load_expenses, summarize_expenses
"""
expense_package 是包名，`expense_tools` 是里面的模块名。
导入后，仍然直接用 load_expenses(...) 和 summarize_expenses(...) 调用。
"""

records = load_expenses("expenses_invalid.txt")
count, total = summarize_expenses(records)

print("笔数", count)
print("总额", total, "元")

