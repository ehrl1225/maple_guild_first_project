from up3 import up3
from guild import Guild

guild = Guild()
guild.add(["루포영", "대표이사", "?", "?", "?", "?", "?"])
guild.add(["루포영", "대표이사", "?", "?", "?", "?", "?"])
guild.add_info(["미리", 6186, 1, "ehrl1225@daum.net", "happy0506!@#~", "arcane", "True", "대표이사 이사 대래 사원 인턴"])
a = up3(guild)
if a.get() == 0:
    b = a.get_first_one(1)
    if b != -1:
        print(b)
    else:
        print("에러 발생")

else:
    print("에러")
