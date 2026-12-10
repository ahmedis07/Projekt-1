import sys
import shutil
from pathlib import Path
from PySide6.QtCore import QSize, Qt, QMimeData
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QWidget, 
    QVBoxLayout,
    QFileDialog,
    QPushButton,
    QFrame,
)


class Imported_pic(QFrame):

    def __init__(self):
        super().__init__()

        self.setFrameStyle(QFrame.Shape.Box | QFrame.Shadow.Sunken)
        self.setLineWidth(2)

        self.setAcceptDrops(True)


    def dragEnterEvent(self,event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        mime_data = event.mimeData()

        if mime_data.hasUrls():
            urls = mime_data.urls()


            urls_in_file = []

            folder = Path(__file__).parent/"importerade"

            print(folder)

            for url in urls:
                local = url.toLocalFile()
                shutil.copy(local,dst= folder)
                urls_in_file.append(local)

            print(urls_in_file)






class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(400,400)
        self.setWindowTitle("Import pic")

        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container)

        label1 = QLabel("Import pic/file")
        label1.setAlignment(Qt.AlignCenter)
        frame1 = Imported_pic()


        layout.addWidget(label1)
        layout.addWidget(frame1)

app = QApplication()
window = MainWindow()
window.show()
app.exec()