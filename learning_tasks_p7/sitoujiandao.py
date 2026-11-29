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
                print(f"你当前分数为：{num}，人机当前分数为{cnum}")
            elif nod[you] == cpu:
                if num >= 1:
                    num -= 1
                    print("你输了，扣你一分")

                else:
                    print("你个菜鸡连分都没有，扣都扣不了😅😅😅")
                cnum += 1
                print(f"你当前分数为：{num}，人机当前分数为{cnum}")
            else:
                print("让你赢了加一分🎉")
                num += 1
                if cnum >= 1:
                    cnum -= 1
                else:
                    print("你忍心不给我点分吗lol，都没得扣的了")
                print(f"你当前分数为：{num}，人机当前分数为{cnum}")
