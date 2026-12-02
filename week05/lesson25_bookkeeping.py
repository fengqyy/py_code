# 添加记录、查看记录、统计总额放进同一个菜单。

def show_menu():
    print("\n--- 命令行记账本 ---")
    print("1. 添加记录")
    print("2. 查看记录")
    print("3. 统计总额")
    print("4. 退出")
    return input("请选择：").strip()

def append_expense(filename, name, amount):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"{name},{amount}\n")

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

while True:
    choice = show_menu()

    if choice == "1":
        name = input("消费名称：").strip()
        amount = float(input("消费金额："))
        append_expense("bookkeeping.txt", name, amount)
        print("记录已保存")
    elif choice == "2":
        records = load_expenses("bookkeeping.txt")

        for record in records:
            name = record["name"]
            amount = record["amount"]
            print(f"{name} {amount:.2f} 元")
    elif choice == "3":
        records = load_expenses("bookkeeping.txt")
        count, total = summarize_expenses(records)
        print(f"笔数 {count} 笔")
        print(f"总额 {total:.2f} 元")
    elif choice== "4":
        print("再见")
        break
    else:
        print("无效选项")
