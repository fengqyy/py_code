def load_expenses(filename):
    records = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                clean_line = line.strip()

                try:
                    name, amount_text = clean_line.split(",")
                except ValueError:
                    print(f"跳过格式错误的记录 {clean_line!r}")
                    continue

                try:
                    amount = float(amount_text)
                except ValueError:
                    print(f"跳过{name}，金额无效 {amount_text!r}")
                    continue

                records.append({"name": name, "amount": amount})

    except FileNotFoundError:
        print(f"找不到文件 {filename}")

    return records

def summarize_expenses(records):
    count = len(records)
    total = 0
    for record in records:
        total += record["amount"]
    return count, total



# if __name__ == "__main__":，让测试代码只在直接运行模块时执行。
# 每个 Python 模块都有一个 __name__。直接运行 expense_tools.py 时，它的值是 "__main__"。
if __name__ == "__main__":
    records = load_expenses("expenses.txt")
    count, total = summarize_expenses(records)
    print("笔数", count)
    print("总额", total, "元")