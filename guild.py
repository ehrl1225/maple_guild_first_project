import os
from aes import AESCipher
import datetime


# guild 에는 [[닉네임, 직위, 레벨, 직업, 무릉 층수, 활동일, 기여도], ...]
# 예 ["루포네국밥", "대표이사", "?", "?", "?", "?", "1"]
# g_info 에는 [길드 이름, 길드 id, 계정 종류, 계정 아이디, 계정 비번, 서버, 직위 레벨 순(true, false), 직위 이름[길마, 부마, ...], 직위 기준[a:b]]
# 예시 ["미리", 6186, 1, "ehrl1225@daum.net", "happy0506!@#~", "arcane", "True", ["대표이사", "이사", "대리", "사원", "인턴"], wid ]
class Guild:

    def __init__(self, g=None, g_info=None):
        self.incoder = AESCipher("F^(H*(F^%%D)(V&Y&^")

        if g is None:
            self.guild = []
        else:
            self.guild = g

        if g_info is None:
            self.guild_info = ["?", "?", "?", "?", "?", "?", "?", ["길드마스터", "부마스터", "길드원1", "길드원2", "길드원3"], "?"]
        else:
            info = []
            for i in g_info:
                i = self.incoder.decrypt(i)
                if i == None:
                    print("인식 실패")
                    break
                else:
                    info.append(i)
            self.guild_info = info
        self.guild_in = []
        self.guild_out = []

    def name(self, num=None):
        if num is None:
            n = []
            for i in range(self.size()):
                n.append(self.guild[i][0])
            return n
        else:
            return self.guild[num][0]

    def position(self, num=None):
        if num is None:
            po = []
            for i in range(self.size()):
                po.append(self.guild[i][1])
            return po
        else:
            return self.guild[num][1]

    def level(self, num=None):
        if num is None:
            lv = []
            for i in range(self.size()):
                lv.append(self.guild[i][2])
            return lv
        else:
            return self.guild[num][2]

    def job(self, num=None):
        if num is None:
            j = []
            for i in range(self.size()):
                j.append(self.guild[i][3])
            return j
        else:
            return self.guild[num][3]

    def mureung(self, num=None):
        if num is None:
            mu = []
            for i in range(self.size()):
                mu.append(self.guild[i][4])
            return mu
        else:
            return self.guild[num][4]

    def activity(self, num=None):
        if num is None:
            act = []
            for i in range(self.size()):
                act.append(self.guild[i][5])
            return act
        else:
            return self.guild[num][5]

    def contribution(self, num=None):
        if num is None:
            con = []
            for i in range(self.size()):
                con.append(self.guild[i][6])
            return con
        else:
            return self.guild[num][6]

    def g_name(self):
        return self.guild_info[0]

    def g_id(self):
        return int(self.guild_info[1])

    def g_account_type(self):
        return int(self.guild_info[2])

    def g_account(self):
        return self.guild_info[3]

    def g_passwd(self):
        return self.guild_info[4]

    def g_server(self):
        return self.guild_info[5]

    def g_sorted(self):
        if self.guild_info[6] == "True":
            return True
        elif self.guild_info[6] == "False":
            return False
        else:
            return 0

    def g_po_name(self):
        if self.guild_info[7] == '?':
            return ["길드마스터", "부마스터", "길드원1", "길드워2", "길드원3"]
        else:
            return self.guild_info[7].split(' ')

    def g_po_std(self):
        if self.guild_info[8] != "?":
            po = self.guild_info[8].split(" ")
            sort_po = []
            for i in po:
                sort_po.append(i.split(":"))
            return sort_po
        else:
            return None

    def g_wid(self):
        return int(self.guild_info[9])

    def size(self):
        return len(self.guild)

    def number(self, name=None):
        if name is not None:
            if name in self.name():
                return self.name().index(name)
            else:
                return -1
        else:
            return None

    def add(self, item=None):
        if item:
            if len(item) < 2:
                print("정보 부족")
                return -1
            if item[0] in self.name():
                num = self.number(item[0])
                for i in range(1, len(item)):
                    if item[i] != '?':
                        self.guild[num][i] = item[i]
            else:
                self.guild.append(item)
        else:
            return 0

    def add_info(self, item=None):
        if item:
            if len(item) < 2:
                print("정보 부족")
                return -1
            if "?" in item:
                for i in range(len(item)):
                    if item[i] != '?':
                        self.guild_info[i] = item[i]
            else:
                self.guild_info = item
        else:
            return 0

    def sort_guild(self, first, second="n", ud1="up", ud2="up"):
        new = Guild()
        name = []
        exname = []
        if first == "n":
            name = sorted(self.name())
            if ud1 == "down":
                name.reverse()
        elif first == "po":
            po = self.g_po_name()
            for i in po:
                add = []
                for j in self.name():
                    num = self.number(j)
                    if self.position()[num] == i:
                        add.append(j)
                exname.append(add)

        elif first == "lv":
            lv = []
            for i in self.level():
                lv.append(int())
            exname = self.sort_guild_one(self.level(), int)

        elif first == "job":
            exname = self.sort_guild_one(self.job())

        elif first == "mu":
            exname = self.sort_guild_one(self.mureung(), int)

        elif first == "act":
            exname = self.sort_guild_one(self.activity(), int)

        elif first == "con":
            exname = self.sort_guild_one(self.contribution(), int)
        if ud1 == "down":
            exname.reverse()
        if first != "n":
            if first == second:
                second = "n"
            if second == "n":
                for i in exname:
                    a = sorted(i)
                    if ud2 == "down":
                        a.reverse()
                    for j in a:
                        name.append(j)

            elif second == "po":
                for i in exname:
                    a = self.g_po_name()
                    if ud2 == "down":
                        a.reverse()
                    for j in a:
                        for k in i:
                            num = self.number(k)
                            if self.position()[num] == j:
                                name.append(k)

            elif second == "lv":
                a = self.sort_guild_two(exname, self.level(), ud2, int)
                for i in a:
                    name.append(i)

            elif second == "job":
                a = self.sort_guild_two(exname, self.job(), ud2)
                for i in a:
                    name.append(i)

            elif second == "mu":
                a = self.sort_guild_two(exname, self.mureung(), ud2, int)
                for i in a:
                    name.append(i)

            elif second == "act":
                a = self.sort_guild_two(exname, self.activity(), ud2, int)
                for i in a:
                    name.append(i)

            elif second == "con":
                a = self.sort_guild_two(exname, self.contribution(), ud2, int)
                for i in a:
                    name.append(i)

        for i in name:
            num = self.number(i)
            new.add(self.guild[num])
        self.guild = new.guild[:]

    def sort_guild_one(self, a, d=None):
        b = []
        if d is None:
            c = sorted(list(set(a)))
        elif d == int:
            c = sorted(list(set(a)),
                       key=lambda x: int(x.replace("Lv.", "").replace("일 전", "")) if x.replace("Lv.", "").replace("일 전",
                                                                                                                  "").isdecimal() else 9999)
        for i in c:
            add = []
            for j in self.name():
                num = self.number(j)
                if a[num] == i:
                    add.append(j)
            b.append(add)
        return b

    def sort_guild_two(self, a, b, e, f=None):
        c = []
        if f is None:
            d = sorted(list(set(b)))
        elif f == int:
            d = sorted(list(set(b)),
                       key=lambda x: int(x.replace("Lv.", "").replace("일 전", "")) if x.replace("Lv.", "").replace("일 전",
                                                                                                                  "").isdecimal() else 9999)
        if e == "down":
            d.reverse()
        for i in a:
            for j in d:
                for k in i:
                    num = self.number(k)
                    if b[num] == j:
                        c.append(k)
        return c

    def update(self, operate, guild):
        new_guild = guild
        if operate == 'w':
            self.guild_in = list(set(guild.name()) - set(self.name()))
            self.guild_out = list(set(self.name()) - set(guild.name()))
            for i in new_guild.guild:
                num = self.number(i[0])
                if num != -1:
                    for j in i:
                        if j != '?':
                            self.guild[num][i.index(j)] = j
                else:
                    self.guild.append(i)
            for i in self.name():
                if i not in new_guild.name():
                    del self.guild[self.number(i)]

        elif operate == 'a':
            for i in new_guild.guild:
                num = self.number(i[0])
                if num != -1:
                    for j in i:
                        if j != '?':
                            self.guild[num][i.index(j)] = j

    def save(self):
        f = open("backup\\guild.txt", "w")
        for i in self.guild:
            for j in i:
                f.write("%s:" % j)
            f.write("\n")
        f.close()

        t = ["월", "화", "수", "목", "금", "토", "일"]
        today = datetime.date.today()
        r = today.weekday()
        date = today.isoformat() + "-" + t[r] + "-" + "길드원.txt"

        file = "backup\\guild\\" + date
        f = open(file, 'w')
        for i in self.guild:
            for j in i:
                f.write("%s:" % j)
            f.write("\n")
        f.close()

        if self.guild_in:
            file = 'backup/in/' + date
            f = open(file, "a")
            f.write("\n----------------------\n")
            for i in self.guild_in:
                f.write("%s\n" % i)
            f.close()

        if self.guild_out:
            file = 'backup/out/' + date
            f = open(file, "a")
            f.write("\n----------------------\n")
            for i in self.guild_out:
                f.write("%s\n" % i)
            f.close()

    def save_info(self):
        f = open("key.txt", "w")
        for i in self.guild_info:
            f.write(self.incoder.encrypt(i) + "\n")
        f.close()
