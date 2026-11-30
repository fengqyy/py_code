# ATM 综合练习

# 1. ATM 的查询余额功能
# query(show_header) 接收一个布尔值，用它决定是否打印标题。

name = "小明"
money = 1000

def query(show_header):
    if show_header:
        print("------ 查询余额 ------")
    print(f"{name}，您好，您的余额剩余 {money} 元")

#query(True)
#query(False)

# 存款函数，用 global 更新余额，再调用 query(False) 显示存款后的余额。
def saving(amount):
    global money
    money += amount
    print(f"存款{amount}元成功")
    query(False)

# saving(200)
# saving(50)

# 取款函数，先判断余额够不够，再决定是否扣款。
def withdraw(amount):
    global money
    if amount > money:
        print("余额不足，取款失败")
        return   # 立即结束这次函数调用

    money -= amount
    print(f"取款{amount}元成功")
    query(False)

# withdraw(200)  
# withdraw(900)  
# query(False)  
# withdraw(800)  

# 写主菜单，用 input() 读取用户的选择。
def main_menu():
    print("------ ATM 主菜单 ------")
    print("1. 查询余额")
    print("2. 存款")
    print("3. 取款")
    print("4. 退出")
    return input("请输入您的选择：")

# choice = main_menu()
# print("你选择了", choice)
# print("选择的类型是", type(choice))

# 用 if/elif 判断 choice

# if choice == "1":
#     query(True)
# elif choice == "2":
#     amount = int(input("请输入存款金额："))
#     saving(amount)
# elif choice == "3":
#     amount = int(input("请输入取款金额："))
#     withdraw(amount)
# elif choice == "4":
#     print("谢谢使用，再见！")
# else:
#     print("无效的选择")

# main_menu() 和整个分支放进 while，让用户能在同一次运行中连续操作，直到输入 4 才退出。
while True:
    choice = main_menu()

    if choice == "1":
        query(True)
    elif choice == "2":
        amount = int(input("请输入存款金额："))
        saving(amount)
    elif choice == "3":
        amount = int(input("请输入取款金额："))
        withdraw(amount)
    elif choice == "4":
        print("谢谢使用，再见！")
        break
    else:
        print("无效的选择")