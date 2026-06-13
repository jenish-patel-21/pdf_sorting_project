from PyQt6.QtWidgets import (
    QWidget,
    QPushButton,
    QFileDialog,
    QVBoxLayout
)
from PyQt6.QtGui import QIcon

class PDFSorterFrontend(QWidget):
    def __init__(self):
        super().__init__()

        self.pdf_path = None
        self.setWindowIcon(QIcon("logo.ico"))
        self.setWindowTitle("PDF Sorter")
        self.resize(400, 150)

        self.choose_btn = QPushButton("Choose PDF")
        self.choose_btn.clicked.connect(self.choose_pdf)

        layout = QVBoxLayout()
        layout.addWidget(self.choose_btn)

        self.setLayout(layout)

    def choose_pdf(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select PDF",
            "",
            "PDF Files (*.pdf)"
        )

        if file_path:
            self.pdf_path = file_path
            self.close()   # PDF select થયા પછી window બંધ