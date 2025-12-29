from guild import Guild
from up3 import up3

f = open("backup\\guild.txt", "r")
g = f.readlines()
guild = []
if not g:
    guild = None
else:
    for i in g:
        guild.append(i.strip("\n").split(" "))
f.close()

f = open("key.txt", "r")
g_info = f.readlines()
guild_info = []
if g_info:
    for i in g_info:
        guild_info.append(i.strip("\n"))
else:
    if not g_info:
        guild_info = None
guild=Guild(guild, guild_info)
new = Guild()
crawl = up3(guild)
stat = crawl.get()
data = '1'
count = 1
while data:
    data = crawl.get_first_one(count)
    if (data != -1) and (data is not None) and data != -2 and data != '?':
        new.add([data[0], "?", "?", data[1], "?", data[2], "?"])
        count += 1
    elif data == -2:
        break
    elif data == -1:
        count += 1


for i in range(guild.size()):
    data = crawl.get_second_one(i)
    print(data)
    if data is not None:
        new.add([data[0], "?", "?", "?", data[1], "?", "?"])

for i in new.guild:
    print("%s %s %s" % (i[0], i[4], i[5]))
for i in range(new.size()):
    print(new.name()[i], new.activity()[i])
guild.update('a', new)
