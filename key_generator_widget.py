from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import sys
from aes import AESCipher
from bs4 import BeautifulSoup
from urllib import parse
import urllib.request as req
import os



class key_widget(QWidget):

    def __init__(self):
        super().__init__()
        server = ["루나 luna",
                  "스카니아 scania",
                  "엘리시움 elysium",
                  "크로아 croa",
                  "오로라 aurora",
                  "베라 bera",
                  "레드 red",
                  "유니온 union",
                  "제니스 zenith",
                  "이노시스 enosis",
                  "아케인 arcane",
                  "노바 nova",
                  "리부트 reboot",
                  "리부트2 reboot2",
                  ]
        for i in range(len(server)):
            server[i] = server[i].split(" ")
        kor = []
        eng = []
        for i in server:
            kor.append(i[0])
            eng.append(i[1])
        self.eng = eng
        self.kor = kor
        self.initUI()

    def initUI(self):
        self.lb = QLabel("길드 이름")
        self.lb2 = QLabel("서버")
        self.le = QLineEdit()
        self.le2 = QLineEdit()
        self.btn = QPushButton("키 만들기")

        self.le.returnPressed.connect(self.make)
        self.le2.returnPressed.connect(self.make)
        self.btn.pressed.connect(self.make)

        hbox = QHBoxLayout()
        hbox.addWidget(self.lb)
        hbox.addWidget(self.lb2)

        hbox2 = QHBoxLayout()
        hbox2.addWidget(self.le)
        hbox2.addWidget(self.le2)

        vbox = QVBoxLayout()
        vbox.addLayout(hbox)
        vbox.addLayout(hbox2)
        vbox.addWidget(self.btn)

        self.setLayout(vbox)
        self.show()

    def make(self):
        guild = []
        if self.le.text() and self.le2.text():
            a = self.le.text()
            b = self.le2.text()
            if b not in self.eng:
                if b in self.kor:
                    b = self.eng[self.kor.index(b)]
                    guild = [a, b]
            else:
                guild = [a, b]
        if guild!=[]:
            url = "maple.gg/guild/%s/%s" % (guild[1], guild[0])
            url = 'http://' + parse.quote(url)
            res = req.urlopen(url).read()
            soup = BeautifulSoup(res, 'html.parser')
            b = soup.select_one(
                "#app > div.card.mt-0 > div.card-header.guild-header > section > div.row.mb-4 > div.col-lg-8 > div "
                "> div:nth-child(1) > span > a")
            if b is None:
                QMessageBox.about(self, "오류", "그런 길드가 없습니다.")
                return 0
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
                guild_data = data2['href'].strip('/Common/Guild?gid=')
                gid=None
                gwid=None
                for i in range(len(guild_data)):
                    if guild_data[i] == "&":
                        gid = guild_data[:i]
                        gwid = guild_data[i:].split("=")[-1]
                        break
                guild.append(gid)
                guild.append(gwid)

            else:
                print("그런 길드 없음")

            here=os.getcwd()

            # if os.path.isdir("keys"):
            #     os.chdir("keys")
            # else:
            #     os.mkdir("keys")
            #     os.chdir("keys")
            # if os.path.isdir(guild[1]):
            #     os.chdir(guild[1])
            # else:
            #     os.mkdir(guild[1])
            #     os.chdir(guild[1])
            #
            # if os.path.isdir(guild[0]):
            #     os.chdir(guild[0])
            # else:
            #     os.mkdir(guild[0])
            #     os.chdir(guild[0])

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
            f.write(incoder.encrypt(guild[4])+"\n")
            os.chdir(here)
            QCoreApplication.instance().quit()
        else:
            QMessageBox.about(self, "오류", "그런 서버가 없습니다.")
            return 0

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = key_widget()
    sys.exit(app.exec_())
