from aes import AESCipher
from bs4 import BeautifulSoup
from urllib import parse
import urllib.request as req

f = open("server.txt", 'r')
server = []
for i in f.readlines():
    server.append(i.strip("\n").split(" "))
f.close()
kor = []
eng = []
for i in server:
    kor.append(i[0])
    eng.append(i[1])

guild = []
a = input("길드 이름")
guild.append(a)
a = input("서버")
if a not in eng:
    if a in kor:
        a = eng[kor.index(a)]
guild.append(a)
url = "maple.gg/guild/%s/%s" % (guild[1], guild[0])
url = 'http://' + parse.quote(url)
res = req.urlopen(url).read()
soup = BeautifulSoup(res, 'html.parser')
b = soup.select_one("#app > div.card.mt-0 > div.card-header.guild-header > section > div.row.mb-4 > div.col-lg-8 > div "
                    "> div:nth-child(1) > span > a")
guild.append(b.text)
url = "%s" % guild[0]
url = 'https://maplestory.nexon.com/Ranking/World/Guild?t=1&n=' + parse.quote(url)
res = req.urlopen(url).read()
soup = BeautifulSoup(res, 'html.parser')

data = "1"
count = 1
while data is not None:
    data = soup.select_one(
        "#container > div > div > div:nth-child(4) > div.rank_table_wrap > table > tbody > tr:nth-child(%d) > "
        "td:nth-child(4) > a > span" % count)
    if data.text == guild[2]:
        break
    count += 1
if data != None:
    data2 = soup.select_one(
        "#container > div > div > div:nth-child(4) > div.rank_table_wrap > table > tbody > tr:nth-child(%d) > "
        "td:nth-child(2) > span > a" % count)
    guild.append(data2['href'].strip('/Common/Guild?gid=&wid=50'))
else:
    print("그런 길드 없음")
incoder = AESCipher("F^(H*(F^%%D)(V&Y&^")
f = open('key.txt', "w")
f.write(incoder.encrypt(guild[0]) + '\n')
f.write(incoder.encrypt(guild[3]) + '\n')
f.write(incoder.encrypt('?') + '\n')
f.write(incoder.encrypt('?') + '\n')
f.write(incoder.encrypt('?') + '\n')
f.write(incoder.encrypt(guild[1]) + '\n')
f.write(incoder.encrypt('?') + '\n')
f.write(incoder.encrypt('?') + '\n')
f.write(incoder.encrypt('?') + '\n')
