from PyQt5.QtWidgets import QApplication
from mymain1 import mymain1
from key_generator_widget import key_widget
import sys
import os


def check():
    if not os.path.isdir("chrome"):
        os.mkdir("chrome")

    if not os.path.isdir("backup"):
        os.mkdir("backup")
        os.chdir("backup")
        os.mkdir("guild")
        os.mkdir("in")
        os.mkdir("out")
    else:
        os.chdir("backup")
        if not os.path.isdir("guild"):
            os.mkdir("guild")
        if not os.path.isdir("in"):
            os.mkdir("in")
        if not os.path.isdir("out"):
            os.mkdir("out")

    if not os.path.isfile("guild.txt"):
        f = open("guild.txt", "w")
        f.close()

    os.chdir("..")
    if not os.path.isfile("key.txt"):
        print("키가 없습니다.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    check()
    if not os.path.isfile("key.txt"):
        ex2 = key_widget()
    if os.path.isfile("key.txt"):
        ex = mymain1()
sys.exit(app.exec_())
