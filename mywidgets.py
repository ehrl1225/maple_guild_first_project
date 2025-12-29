from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import sys

class myListWidget(QListWidget):

    def __init__(self):
        super().__init__()
        self.setAcceptDrops(True)

    def dragEnterEvent(self, e:QDragEnterEvent):
        if e.mimeData().hasFormat('text/plain'):
            e.accept()
        else:
            e.ignore()

    def dropEvent(self, e: QDropEvent):
        print(e)
        self.addItem(e.mimeData().text())

class test(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        form_lbx = QBoxLayout(QBoxLayout.TopToBottom, self)
        self.setLayout(form_lbx)

        le = QLineEdit()
        le.setDragEnabled(True)

        lt = myListWidget()
        lt.setDragEnabled(True)
        lt.addItem("hi")

        form_lbx.addWidget(le)
        form_lbx.addWidget(lt)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = test()
    ex.show()
    sys.exit(app.exec_())