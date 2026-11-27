# 第 2 周 第 4 课 · 用 while 重复猜数字

"""

answer = 7

guess = int(input("猜一个整数:"))

while guess != answer :
    print("没猜中，再试一次")
    guess = int(input("再猜一个整数:"))

print("猜中了！")

"""

# 动手练习
answer = 7

guess = int(input("猜一个整数:"))

while guess != answer :
    if guess < answer:
        print("猜小了")
    else:
        print("猜大了") 
    guess = int(input("再猜一个整数:"))

print("猜中了！")
