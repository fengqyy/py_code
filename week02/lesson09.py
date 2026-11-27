# 第 2 周 第 5 课 · 最多猜三次

"""

answer = 7
guessed = False

 # 让 attempt 依次取值 1、2、3。range() 包含起点 1 到终点 4 前停止
for attempt in range(1, 4): 
    print("第", attempt, "次猜测")
    guess = int(input("猜一个整数："))

    if guess == answer:
        print("猜中了！")
        guessed = True
        break   # break 立即结束循环

if not guessed:
    print("三次都没猜中，答案是", answer)

"""

answer = 7
guessed = False

for attempt in range(1, 4):
    print("第", attempt, "次猜测")
    guess = int(input("猜一个整数："))

    if guess == answer:
        print("猜中了！")
        guessed = True
        break
    elif guess < answer:
        print("猜小了")
    else:
        print("猜大了")

if not guessed:
    print("三次都没猜中，答案是", answer)