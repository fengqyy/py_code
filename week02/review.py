# 算术与复合赋值

# 算术运算用来算出一个值，复合赋值用来算出新值并存回原变量。

# 算术运算
"""
+  -  *  /  加减乘除
%   取余
//  除完向下取整
**  乘方
"""
# print(7/2)
# print(7//2)
# print(7%2)
# print(7**2)

# num = int(input("num:"))
# if(num % 2 == 0):
#     print("偶数")
# else:
#     print("奇数")

# 复合运算
"""
-= += *= /= 等等
"""
# balance = 50
# balance -= 10  # 相当于 balance = balance - 10，现在是 40
# balance -= 7   # 用当前的 40 继续减，现在是 33
# print(balance)  # 33

# money = 20   
# money += 5   # 25
# money -= 7   # 25-7 = 18
# money //= 2  # 18//2 = 9





# 字符串与格式化

# 字符串是文字，格式化是把变量或计算结果放进文字里，并指定它怎么显示。

# 1. 字符串和拼接
# 单引号和双引号都能写字符串。两段字符串用 + 可以接起来。

# balance = 32.5
# print("剩余 " + str(balance) + " 元")

# 2. 用 f-string 把值放进文字
# 在引号前写 f，就可以在 {} 里放变量或算式。Python 会算出它的值，再填进字符串。

# num = 24.5
# print(f"剩余 {num} 元")       
# print(f"剩余 {num:.2f} 元")   #.2f 表示按小数形式显示两位小数

# 3. %格式化
# % 格式化。`%s` 放文字，`%d` 显示整数，`%.2f` 显示两位小数。

# message = "剩余 %.2f 元" % balance
# print(message)  


# money_start = float(input("初始余额："))
# price1 = float(input("第一笔花费："))
# price2 = float(input("第二笔花费：")) 

# # print("花费合计：",price1+price2,"元")
# # print("剩余余额：",money_start-price1-price2,"元")

# print(f"合计花费： {price1+price2:.2f} 元")
# print(f"剩余余额： {money_start-price1-price2:.2f} 元")


# 第二周补充 条件和循环
# 1. 嵌套判断
# 把一个 if 放进另一个 if 里面。外层条件成立，程序才会检查内层条件。

# stock = 0
# balance = 50
# price = 20

# if stock > 0:
#     if balance >= price:
#         print("可以买")
# else:
#     print("缺货")

"""
把 stock = 0 改成 stock = 1，其他值保持原样。
打印 可以买

只把 balance 改成 10。有库存，但 10 >= 20 为假。
不打印
"""

# stock = 0
# balance = 50
# price = 20

# if stock > 0:
#     if balance >= price:
#         print("可以买")
#     else:
#         print("余额不足")
# else:
#     print("缺货")

"""
如果 stock = 1，余额和价格都等于 20，程序会打印什么？
打印 可以买
"""

# 练习

# stock = int(input("stock:"))
# balance = float(input("balance:"))
# price = 20

# if stock > 0:
#     if balance >= price:
#         print("可以买")
#     else:
#         print("余额不足")
# else:
#     print("缺货")


# 2. 累加、遍历和 range 步长
# 2.1 累加
# 先学累加，用 while 算 1 + 2 + 3。

# total = 0
# number = 1

# while number <= 3:
#     total += number
#     number += 1

# print(total)

"""
如果只把 while number <= 3 改成 while number <= 5，最后会打印多少？
循环结束时，`number` 又是多少？
total = 15  number = 6
"""

# total = 0
# number = 1

# while number <= 100:
#     total += number
#     number += 1

# print(total)
# print(number)

# 2.2 遍历
# 用 for 把 "banana" 的字符一个个打印出来：

# for char in "banana":
#     print(char)

#只有遇到 a 时才把计数加 1。

# count = 0

# for char in "banana":
#     if char == "a":
#         count += 1

# print(count)

# 2.3 range 步长
# 用 range(2, 11, 2) 就能依次取出 2、4、6、8、10。

# for  number in range(2, 11, 2):
#     print(number)

"""
range() 的三个参数依次是起点、停止边界、步长。
"""

# 练习

# total = 0

# for  number in range(2, 11, 2):
#     total += number

# print(total)

# 3. 嵌套循环与输出
# 先打印一个三行的乘法表。
# 外层 for 决定现在是第几行，内层 for 决定这一行要打印几项。

# for row in range(1,4):
#     for col in range(1,row + 1):
#         print(f"{col} x {row} = {col*row}", end="  ") # end="  "让两项排在同一行
#     print() # 换行

# for row in range(1,10):
#     for col in range(1,row + 1):
#         print(f"{col} x {row} = {col*row}", end="  ") # end="  "让两项排在同一行
#     print() # 换行

# 4. continue 与 break
# contine 跳过这一轮余下的代码，然后进入下一轮。

# for number in range(1,6):
#     if number == 3:
#         continue
#     print(number)

# 1、2、4、5

# break 结束循环

# for number in range(1,6):
#     if number == 3:
#         break
#     print(number)

# 1、2

# 练习

# for number in range(1,11):
#     if number == 3:
#         continue
#     if number == 7:
#         break
#     print(number)

# 1、2、4、5、6


# 5. 随机数与计数

# answer = 7

# guess = int(input("猜一个整数:"))

# while guess != answer :
#     if guess < answer:
#         print("猜小了")
#     else:
#         print("猜大了") 
#     guess = int(input("再猜一个整数:"))

# print("猜中了！")

"""
想一想：第一次输入就在循环外。如果只在循环里计数，第一次就猜中会被算成几次？
0次
"""

# import random
# answer = random.randint(1,100)  # randint(1, 100)` 会随机选一个整数，`1` 和 100 都可能被选到。

# guess = int(input("猜一个整数:"))
# attempts = 1

# while guess != answer :
#     if guess < answer:
#         print("猜小了")
#     else:
#         print("猜大了") 
#     guess = int(input("再猜一个整数:"))
#     attempts += 1

# print("猜中了！" + "猜了" + str(attempts) + "次")



"""
选做（第 04 章第 67 页）。  
模拟发工资，用 `for` 逐个处理员工，
绩效不达标时用 `continue`，余额不够发下一笔时用 `break`。
先用固定绩效值验证两个分支。  
"""

# 先用 4 名员工、固定绩效分做一个小例子。
# 账户有 1000 元，每人发 1000 元，绩效达到 5 分才有资格领取。

balance = 2000
salary = 1000

for employee in range(1,5):
    score = 4 if employee == 2 else 6  # Python 的条件表达式
    # if employee == 2:
    #     score = 4
    # else:
    #     score = 6

    if score < 5:
        print("员工", employee, "绩效不达标，跳过")
        continue

    if balance < salary:
        print("余额不足，停止发放")
        break

    balance -= salary
    print("已给员工", employee, "发工资")

print("剩余余额", balance, "元")