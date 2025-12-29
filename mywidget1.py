from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from up1 import up1
from up2 import up2
from up3 import up3
from up4 import up4
from guild import Guild
from mywidget2 import mywidget2
from mywidget3 import mywidget3
from mywidget4 import mywidget4
import clipboard
from bs4 import BeautifulSoup
import urllib.request as req
from urllib import parse


class mywidget1(QWidget):

    def __init__(self):
        super().__init__()

        f = open("backup\\guild.txt", "r")
        g = f.readlines()
        guild = []
        if not g:
            guild = None
        else:
            for i in g:
                guild.append(i.strip("\n").split(":")[:-1])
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

        self.guild = Guild(guild, guild_info)

        self.le = QLineEdit()
        self.le2 = QLineEdit()
        self.lb = QLabel()
        self.lb2 = QLabel("길드 : %s" % self.guild.g_name())
        self.lb3 = QLabel("1차 정렬")
        self.lb4 = QLabel("2차 정렬")
        self.cb = QComboBox()
        self.cb2 = QComboBox()
        self.cb3 = QComboBox()
        self.tb = QTextBrowser()
        self.tb2 = QTextBrowser()
        self.tb3 = QTextBrowser()
        self.tb4 = QTextBrowser()
        self.btn = QPushButton("직위와 레벨")
        self.btn2 = QPushButton("닉네임과 기여도")
        self.btn3 = QPushButton("직업과 활동일")
        self.btn4 = QPushButton("무릉 층수")
        self.btn5 = QPushButton("정렬")
        self.btn6 = QPushButton("up")
        self.btn7 = QPushButton("up")
        self.btn8 = QPushButton("clear")
        self.copy_btn = QPushButton("복사")
        self.pbar = QProgressBar()
        self.lt = QListWidget()
        self.timer = QBasicTimer()
        self.step = 0
        self.chb = QCheckBox("닉네임")
        self.chb2 = QCheckBox("직위")
        self.chb3 = QCheckBox("레벨")
        self.chb4 = QCheckBox("직업")
        self.chb5 = QCheckBox("무릉")
        self.chb6 = QCheckBox("활동일")
        self.chb7 = QCheckBox("기여도")

        self.ex2 = mywidget2(self.guild)
        self.ex3 = mywidget3(self.guild)
        self.ex4 = mywidget4(self.guild)

        self.filter = []
        self.filter_list = []

        self.initui()

    def initui(self):
        self.le.textChanged.connect(self.search)
        self.le.returnPressed.connect(self.image)
        self.lb.resize(100, 100)
        self.lb.setStyleSheet("color: blue;"
                              "background-color: #87CEFA;"
                              "border-style: dashed;"
                              "border-width: 3px;"
                              "border-color: #1E90FF")
        self.lb2.setStyleSheet("border-style: dashed;"
                               "border-width: 2px;"
                               "border-radius: 3px")
        self.lb3.setStyleSheet("border-style: dashed;"
                               "border-width: 3px;")
        self.lb4.setStyleSheet("border-style: dashed;"
                               "border-width: 3px;")
        self.lb.setAlignment(Qt.AlignCenter)
        self.lb2.setAlignment(Qt.AlignCenter)
        self.lb3.setAlignment(Qt.AlignCenter)
        self.lb4.setAlignment(Qt.AlignCenter)
        self.btn.pressed.connect(self.up1)
        self.btn2.pressed.connect(self.up2)
        self.btn3.pressed.connect(self.up3)
        self.btn4.pressed.connect(self.up4)
        self.btn5.pressed.connect(self.sort_guild)
        self.btn6.pressed.connect(self.btn_1)
        self.btn7.pressed.connect(self.btn_2)
        self.btn8.pressed.connect(self.clear_tb)
        self.pbar.setMaximum(200)
        self.chb.stateChanged.connect(self.check)
        self.chb2.stateChanged.connect(self.check)
        self.chb3.stateChanged.connect(self.check)
        self.chb4.stateChanged.connect(self.check)
        self.chb5.stateChanged.connect(self.check)
        self.chb6.stateChanged.connect(self.check)
        self.chb7.stateChanged.connect(self.check)
        self.copy_btn.pressed.connect(self.copy)
        self.cb.currentIndexChanged.connect(self.combo)
        self.cb2.addItem("닉네임")
        self.cb2.addItem("직위")
        self.cb2.addItem("레벨")
        self.cb2.addItem("직업")
        self.cb2.addItem("무릉")
        self.cb2.addItem("활동")
        self.cb2.addItem("기여도")
        self.cb3.addItem("닉네임")
        self.cb3.addItem("직위")
        self.cb3.addItem("레벨")
        self.cb3.addItem("직업")
        self.cb3.addItem("무릉")
        self.cb3.addItem("활동")
        self.cb3.addItem("기여도")

        hbox1_1_1 = QHBoxLayout()
        hbox1_1_1.addWidget(self.le, 1)
        hbox1_1_1.addWidget(self.cb, 1)

        hbox1_1_2 = QHBoxLayout()
        hbox1_1_2.addWidget(self.tb, 1)
        hbox1_1_2.addWidget(self.lb, 1)

        vbox1_1 = QVBoxLayout()
        vbox1_1.addLayout(hbox1_1_1, 1)
        vbox1_1.addLayout(hbox1_1_2, 1)

        hbox1_2_2 = QHBoxLayout()
        hbox1_2_2.addWidget(self.lb3)
        hbox1_2_2.addWidget(self.lb4)

        hbox1_2_3 = QHBoxLayout()
        hbox1_2_3.addWidget(self.cb2)
        hbox1_2_3.addWidget(self.cb3)

        hbox1_2_4 = QHBoxLayout()
        hbox1_2_4.addWidget(self.btn6)
        hbox1_2_4.addWidget(self.btn7)

        vbox1_2 = QVBoxLayout()
        vbox1_2.addWidget(self.lb2, 1)
        vbox1_2.addLayout(hbox1_2_2, 1)
        vbox1_2.addLayout(hbox1_2_3, 1)
        vbox1_2.addLayout(hbox1_2_4, 1)
        vbox1_2.addWidget(self.btn5, 1)
        vbox1_2.addStretch(2)

        hbox1 = QHBoxLayout()
        hbox1.addLayout(vbox1_1, 2)
        hbox1.addLayout(vbox1_2, 1)

        hbox2 = QHBoxLayout()
        hbox2.addWidget(self.btn2, 1)
        hbox2.addWidget(self.btn, 1)
        hbox2.addWidget(self.btn3, 1)
        hbox2.addWidget(self.btn4, 1)

        hbox3 = QHBoxLayout()
        hbox3.addWidget(self.chb)
        hbox3.addWidget(self.chb2)
        hbox3.addWidget(self.chb3)
        hbox3.addWidget(self.chb4)
        hbox3.addWidget(self.chb5)
        hbox3.addWidget(self.chb6)
        hbox3.addWidget(self.chb7)

        hbox4 = QHBoxLayout()
        hbox4.addWidget(self.lt, 1)
        hbox4.addWidget(self.tb3, 1)
        hbox4.addWidget(self.tb4, 1)

        hbox5 = QHBoxLayout()
        hbox5.addWidget(self.le2, 1)
        hbox5.addWidget(self.copy_btn, 1)
        hbox5.addWidget(self.btn8, 4)

        vbox = QVBoxLayout()
        vbox.addLayout(hbox1, 2)
        vbox.addLayout(hbox2, 3)
        vbox.addWidget(self.pbar, 3)
        vbox.addLayout(hbox3)
        vbox.addLayout(hbox4, 3)
        vbox.addLayout(hbox5)
        vbox.addWidget(self.tb2, 1)

        self.setLayout(vbox)

    def search(self):
        self.cb.clear()
        text = self.le.text()
        text = text.replace(" ", "")
        if text in self.guild.name() and text != "":
            self.cb.addItem(text)
        elif text != "":
            for i in self.guild.name():
                if text in i:
                    self.cb.addItem(i)
                elif i in text:
                    self.cb.addItem(i)
                else:
                    rate = 0
                    if len(text) > len(i):
                        max_num = len(i)
                    else:
                        max_num = len(text)
                    for j in range(max_num):
                        if text[j] == i[j]:
                            rate += 1
                    if (rate / max_num) * 100 > 50:
                        self.cb.addItem(i)

    def load_guild(self, file):
        if file:
            f = open(file, "r")
            g = f.readlines()
            f.close()
            guild = []
            if g:
                for i in g:
                    guild.append(i.strip("\n").split(":")[:-1])
                self.guild.guild = guild[:]


    def clear_tb(self):
        self.tb3.clear()
        self.tb4.clear()

    def combo(self):
        self.tb.clear()
        if self.cb.currentText() in self.guild.name():
            num = self.guild.number(self.cb.currentText())
            self.tb.append("닉네임 : %s" % self.guild.guild[num][0])
            self.tb.append("직위 : %s" % self.guild.guild[num][1])
            self.tb.append("레벨 : %s" % self.guild.guild[num][2])
            self.tb.append("직업 : %s" % self.guild.guild[num][3])
            self.tb.append("무릉층수 : %s" % self.guild.guild[num][4])
            self.tb.append("활동일 : %s" % self.guild.guild[num][5])
            self.tb.append("기여도 : %s" % self.guild.guild[num][6])

    def check(self):
        self.lt.clear()
        for i in range(self.guild.size()):
            text = ""
            if self.chb.isChecked():
                text += "닉네임 : %s\n" % self.guild.guild[i][0]
            if self.chb2.isChecked():
                text += "직위 : %s\n" % self.guild.guild[i][1]
            if self.chb3.isChecked():
                text += "레벨 : %s\n" % self.guild.guild[i][2]
            if self.chb4.isChecked():
                text += "직업 : %s\n" % self.guild.guild[i][3]
            if self.chb5.isChecked():
                text += "무릉층수 : %s\n" % self.guild.guild[i][4]
            if self.chb6.isChecked():
                text += "활동일 : %s\n" % self.guild.guild[i][5]
            if self.chb7.isChecked():
                text += "기여도 : %s\n" % self.guild.guild[i][6]
            text = text.strip("\n")
            if text != "":
                self.lt.addItem(text)

    def copy(self):
        text = ""
        if self.le2.text() != "" and "\\" not in self.le2.text():
            split_text = self.le2.text()
        elif "\\" in self.le2.text():
            split_text = self.le2.text().replace("\\n", "\n").replace("\\t", "\t").replace("\\\\", '\\')
        else:
            split_text = "\t"
        for i in range(self.guild.size()):
            add = ""
            if self.chb.isChecked():
                add += self.guild.guild[i][0] + split_text
            if self.chb2.isChecked():
                add += self.guild.guild[i][1] + split_text
            if self.chb3.isChecked():
                add += self.guild.guild[i][2] + split_text
            if self.chb4.isChecked():
                add += self.guild.guild[i][3] + split_text
            if self.chb5.isChecked():
                add += self.guild.guild[i][4] + split_text
            if self.chb6.isChecked():
                add += self.guild.guild[i][5] + split_text
            if self.chb7.isChecked():
                add += self.guild.guild[i][6] + split_text
            if add != "":
                text += add.strip(split_text) + "\n"
        clipboard.copy(text)

    def image(self):
        if self.cb.currentText() != "":
            url = "maple.gg/u/%s" % self.cb.currentText()
            url = 'http://' + parse.quote(url)
            res = req.urlopen(url).read()
            soup = BeautifulSoup(res, 'html.parser')
            p = soup.select_one(
                "#user-profile > section > div > div.col-lg-4.pt-1.pt-sm-0.pb-1.pb-sm-0.text-center.mt-2.mt-lg-0 > "
                "div > div.col-6.col-md-8.col-lg-6 > img")
            image = req.urlopen(p.get('src')).read()
            pixmap = QPixmap()
            pixmap.loadFromData(image)
            self.lb.setPixmap(pixmap)

    def set_font(self, font):
        self.le.setFont(font)
        self.le2.setFont(font)
        self.lb.setFont(font)
        self.lb2.setFont(font)
        self.lb3.setFont(font)
        self.lb4.setFont(font)
        self.cb.setFont(font)
        self.cb2.setFont(font)
        self.cb3.setFont(font)
        self.tb.setFont(font)
        self.tb2.setFont(font)
        self.tb3.setFont(font)
        self.tb4.setFont(font)
        self.btn.setFont(font)
        self.btn2.setFont(font)
        self.btn3.setFont(font)
        self.btn4.setFont(font)
        self.btn5.setFont(font)
        self.btn6.setFont(font)
        self.btn7.setFont(font)
        self.btn8.setFont(font)
        self.copy_btn.setFont(font)
        self.pbar.setFont(font)
        self.lt.setFont(font)
        self.chb.setFont(font)
        self.chb2.setFont(font)
        self.chb3.setFont(font)
        self.chb4.setFont(font)
        self.chb5.setFont(font)
        self.chb6.setFont(font)
        self.chb7.setFont(font)

        self.ex2.set_font(font)
        self.ex3.set_font(font)
        self.ex4.set_font(font)

    def sort_guild(self):
        if self.cb2.currentIndex() == 0:
            a = "n"
        elif self.cb2.currentIndex() == 1:
            a = "po"
        elif self.cb2.currentIndex() == 2:
            a = "lv"
        elif self.cb2.currentIndex() == 3:
            a = "job"
        elif self.cb2.currentIndex() == 4:
            a = "mu"
        elif self.cb2.currentIndex() == 5:
            a = "act"
        elif self.cb2.currentIndex() == 6:
            a = "con"

        if self.cb3.currentIndex() == 0:
            b = "n"
        elif self.cb3.currentIndex() == 1:
            b = "po"
        elif self.cb3.currentIndex() == 2:
            b = "lv"
        elif self.cb3.currentIndex() == 3:
            b = "job"
        elif self.cb3.currentIndex() == 4:
            b = "mu"
        elif self.cb3.currentIndex() == 5:
            b = "act"
        elif self.cb3.currentIndex() == 6:
            b = "con"
        self.guild.sort_guild(a, b, self.btn6.text(), self.btn7.text())
        self.check()

    def btn_1(self):
        if self.btn6.text() == "up":
            self.btn6.setText("down")
        elif self.btn6.text() == "down":
            self.btn6.setText("up")

    def btn_2(self):
        if self.btn7.text() == "up":
            self.btn7.setText("down")
        elif self.btn7.text() == "down":
            self.btn7.setText("up")

    def get_setting(self, setting):
        if setting is None:
            self.setting = []
        elif len(setting) > 2:
            self.filter = self.setting[1]
        self.setting = setting

    def delay(self, a):
        loop = QEventLoop()
        QTimer.singleShot(a, loop.quit)
        loop.exec_()

    def up1(self):
        self.pbar.setMaximum(10)
        self.lt.clear()
        if self.step > 0:
            self.pbar.reset()
        if self.timer.isActive():
            self.timer.stop()
            return 0
        else:
            self.step = 0
            self.timer.start(300, self)

        new = Guild()
        crawl = up1(self.guild)
        data = '1'
        count = 1
        while data:
            data = crawl.get_guild_one(count)
            if data is not None:
                for i in range(int(len(data) / 2)):
                    new.add([data[i * 2], '?', data[i * 2 + 1], "?", "?", "?", "?"])
                self.step = self.step + 1
                self.pbar.setValue(self.step)
            count += 1
        self.pbar.setValue(10)
        self.timer.stop()
        if new.guild:
            new.add([new.name()[0], self.guild.g_po_name()[0], '?', '?', "?", "?", "?"])
            new.add([new.name()[1], self.guild.g_po_name()[1], '?', '?', "?", "?", "?"])
            lv = new.level()[1]
            count = 1
            po = [1, 1, 0, 0, 0]
            for i in new.name()[2:]:
                num = new.number(i)
                if lv < new.level()[num]:
                    count += 1
                else:
                    po[count] += 1
                new.add([new.name()[num], self.guild.g_po_name()[count], '?', '?', '?', '?', "?"])
                lv = new.level()[num]
            if 0 in po:
                self.guild.guild_info[6] = "False"
            else:
                self.guild.guild_info[6] = "True"
            if self.guild.g_sorted() is False:
                for i in range(2, new.size()):
                    new.guild[i][1] = "?"
                if self.guild.g_po_std():
                    for i in self.guild.g_po_std():
                        num = new.number(i[0])
                        new.guild[num][1] = i[1]
                    current_po = new.position()[1]
                    for i in range(2, new.size()):
                        if new.position()[i] == "?":
                            new.guild[i][1] = current_po
                        else:
                            current_po = new.position()[i]
                else:
                    self.tb2.append("직위의 기준이 없습니다.")
                    self.ex3.show()

            for i in range(new.size()):
                self.lt.addItem("닉네임 : %s\n직위 : %s\n레벨 : %s" % (new.name()[i], new.position()[i], new.level()[i]))
            self.guild.update('a', new)
            self.guild.save()
            self.guild.save_info()
            self.pbar.setMaximum(200)
            self.pbar.setValue(200)

    def up2(self):

        self.lt.clear()

        if self.guild.g_account() == "?":
            self.ex2.show()
            return 0
        new = Guild()
        crawl = up2(self.guild)
        stat = crawl.get()
        if stat == -1:
            self.tb2.append("오류")
            return -1
        elif stat == -2:
            return -1
        elif stat == -3:
            self.tb2.append("로그인 실패")
            self.ex2.show()
            return -1
        elif stat == -4:
            self.tb2.append("대표 캐릭터 변경해주세요.")
            return -1

        data = crawl.get_guild()
        for i in range(int(len(data) / 2)):
            new.add([data[i * 2], '?', "?", "?", "?", "?", data[i * 2 + 1]])

        for i in range(new.size()):
            self.lt.addItem("닉네임 : %s\n기여도 : %s" % (new.name()[i], new.contribution()[i]))
        self.guild.update('w', new)
        self.guild.save()

        self.tb3.clear()
        self.tb4.clear()
        self.tb3.append("---들어온 사람---")
        self.tb4.append("---나간 사람---")
        for i in self.guild.guild_in:
            self.tb3.append(i)
        for i in self.guild.guild_out:
            self.tb4.append(i)

    def up3(self):
        self.lt.clear()

        new = Guild()
        crawl = up3(self.guild)
        stat = crawl.get()
        if stat == -1:
            self.tb2.append("")
            return -1
        elif stat == -2:
            self.tb2.append("콘솔창 닫지 말아주세요.")
            return -1
        elif stat == -3:
            self.tb2.append("에러")
            return -1
        data = crawl.get_first_one()
        for i in data:
            new.add([i[0], '?', "?", i[1], "?", i[2], "?"])

        for i in range(new.size()):
            self.lt.addItem("닉네임 : %s\n직업 : %s\n활동일 : %s" % (new.name()[i], new.job()[i], new.activity()[i]))
        self.guild.update('a', new)
        self.guild.save()

    def up4(self):
        self.lt.clear()
        if self.step > 0:
            self.pbar.reset()
        # 타이머 시작
        if self.timer.isActive():
            self.timer.stop()
        else:
            self.step = 0
            self.timer.start(300, self)

        new = Guild()
        crawl = up4()
        for i in self.guild.name():
            data = crawl.get_guild(i)
            new.add([i, '?', "?", "?", data, "?", "?"])
            self.step = self.step + 1
            self.pbar.setValue(self.step)
            self.delay(1)

        self.pbar.setValue(200)
        self.timer.stop()

        for i in range(new.size()):
            self.lt.addItem("닉네임 : %s\n무릉 층수 : %s" % (new.name()[i], new.mureung()[i]))
        self.guild.update('a', new)
        self.guild.save()
