import up2
import sys
a = up2.up2()
if a.get()<0:
    print("error")
else:
    c = 1
    d = []
    b = ""

    while b is not None:
        b = a.get_guild_one(c)
        if b:
            print("%s %s"%(b[0], b[1]))
        c += 1
