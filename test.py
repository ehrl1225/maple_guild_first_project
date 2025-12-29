from up1 import up1

a = up1()
b = "1"
c = 1
d = []
while b is not None:
    b = a.get_guild_one(c)
    if b is not None:
        for i in range(int(len(b) / 2)):
            print(b[i*2], b[i*2 + 1])
        # d.append("%s %s" % (b[0], b[1]))
    c += 1
# for i in d:
#     print(i)
