from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from mywidget1 import mywidget1
from PyQt5.QtCore import *
import os


class mymain1(QMainWindow):

    def __init__(self):
        super().__init__()
        self.wg = mywidget1()
        self.initui()

    def initui(self):

        self.setting = QAction('설정', self)
        self.setting.triggered.connect(self.wg.ex3.show)

        self.account = QAction('계정', self)
        self.account.triggered.connect(self.wg.ex2.show)

        self.font = QAction('폰트')
        self.font.triggered.connect(self.setting_font)

        self.deep_search = QAction("검색", self)
        self.deep_search.triggered.connect(self.wg.ex4.show)

        self.load = QAction("불러오기")
        self.load.triggered.connect(self.load_file)

        menubar = self.menuBar()
        menubar.setNativeMenuBar(False)
        fileMenu1 = menubar.addMenu('&파일')
        fileMenu1.addAction(self.load)
        fileMenu2 = menubar.addMenu('&설정')
        fileMenu2.addAction(self.setting)
        fileMenu2.addAction(self.account)
        fileMenu2.addAction(self.font)
        fileMenu2.addAction(self.deep_search)

        self.setting_info=None
        if os.path.isfile("backup/setting.txt"):
            f = open("backup/setting.txt", "r")
            self.setting_info = f.readlines()
            f.close()
            if self.setting_info:
                for i in range(len(self.setting_info)):
                    self.setting_info[i] = self.setting_info[i].strip("\n")
                font = self.setting_info[0].split(" ")
                self.set_font(QFont(font[0], int(font[1])))
        self.wg.get_setting(self.setting_info)
        self.setCentralWidget(self.wg)
        self.setGeometry(700, 300, 600, 700)

        self.show()

    def load_file(self):
        self.fname = QFileDialog.getOpenFileName(self, 'Open file', 'backup/guild/')
        self.wg.load_guild(self.fname[0])

    def setting_font(self):
        font, ok = QFontDialog.getFont()
        if ok:
            self.set_font(font)
            f = open("backup/setting.txt", "w")
            f.write("%s %d\n" % (font.family(), font.pointSize()))
            f.close()

    def set_font(self, font):
        self.setting.setFont(font)
        self.account.setFont(font)
        self.font.setFont(font)
        self.load.setFont(font)
        self.deep_search.setFont(font)
        self.wg.set_font(font)

    def closeEvent(self, *args, **kwargs):
        QCoreApplication.instance().quit()
