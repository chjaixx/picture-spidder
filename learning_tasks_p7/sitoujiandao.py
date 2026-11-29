import random

li = ["石头", "剪刀", "布"]
nod = {"石头": "布", "剪刀": "石头", "布": "剪刀"}
q = True
num = 0
cnum = 0
while q:
    try:
        q = int(input("输入0则退出游戏，输入任意字符继续游戏："))
    except ValueError as f:
        print("游戏继续！")
    if q == 0:
        q = False
    else:
        you = input("请输入石头，剪刀或布：")
        if you not in li:
            print("无效数据，请重新输入！")
        else:
            cpu = random.choice(li)
            if you == cpu:
                print("平局噢")

            elif nod[you] == cpu:
                print("你输了")

            else:
                print("让你赢了加一分🎉")
