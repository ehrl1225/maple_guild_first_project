from up1 import up1
from guild import Guild

guild = Guild()
guild.add_info(["미리", 6186, 1, "ehrl1225@daum.net", "happy0506!@#~", "arcane", None, ["대표이사", "이사", "대래", "사원", "인턴"] ])

new = Guild()
crawl = up1(guild)
data = '1'
count = 1
while data:
    data = crawl.get_guild_one(count)
    if data:
        new.add([data[0], '?', data[1], '?', '?', '?'])
    count+=1

new.add([new.name()[0], guild.g_po_name()[0], '?', '?', "?", "?"])
new.add([new.name()[1], guild.g_po_name()[1], '?', '?', "?", "?"])
lv = new.level()[1]
count = 1
po = [1, 1, 0, 0, 0]
if guild.g_sorted() == 0:
    for i in new.name()[2:]:
        num = new.number(i)
        print("%s : %s"%(lv, new.level()[num]))
        if lv < new.level()[num]:
            count += 1
        else:
            po[count] += 1
        new.add([new.name()[num], guild.g_po_name()[count], '?', '?', '?', '?'])
        lv=new.level()[num]

    guild.update('a',new)
    
