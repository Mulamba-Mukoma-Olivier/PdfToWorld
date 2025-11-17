import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from PyQt6.QtGui import QFont, QIcon
from PyQt6.QtCore import Qt
from pdf2docx import Converter

class PDFtoWordApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Convertisseur PDF vers Word")
        self.setGeometry(500, 200, 450, 250)
        icon_path = os.path.join(os.path.dirname(__file__), "images", "icon.ico")
        self.setWindowIcon(QIcon(icon_path))

        # ======= 🎨 STYLE GLOBAL (CSS) =======
        self.setStyleSheet("""
            QWidget {
                background-color: #F5F6FA;
                font-family: Arial, sans-serif;
            }
            QLabel {
                color: #34495E;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
            }
            QPushButton {
                background-color: #3498DB;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #2980B9;
            }
            QPushButton:pressed {
                background-color: #1F618D;
            }
        """)

        # ======= 🧱 MISE EN PAGE =======
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Label principal
        self.label = QLabel("Sélectionnez un fichier PDF à convertir", self)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

        # Bouton sélection fichier
        self.btn_select = QPushButton("Choisir un fichier PDF")
        self.btn_select.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_select.clicked.connect(self.select_pdf)
        layout.addWidget(self.btn_select)

        # Bouton conversion
        self.btn_convert = QPushButton("Convertir en Word (.docx)")
        self.btn_convert.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_convert.setStyleSheet("background-color: #2ECC71; font-weight: bold;")
        self.btn_convert.clicked.connect(self.convert_pdf)
        layout.addWidget(self.btn_convert)

        # Organisation finale
        self.setLayout(layout)
        self.pdf_path = None

    def select_pdf(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Choisir un fichier PDF", "", "Fichiers PDF (*.pdf)"
        )
        if path:
            self.pdf_path = path
            self.label.setText(f"Fichier sélectionné : {os.path.basename(path)}")

    def convert_pdf(self):
        if not self.pdf_path:
            QMessageBox.warning(self, "Erreur", "Veuillez d'abord sélectionner un fichier PDF.")
            return

        output_path, _ = QFileDialog.getSaveFileName(
            self, "Enregistrer sous", os.path.splitext(self.pdf_path)[0] + ".docx", "Word (*.docx)"
        )

        if not output_path:
            return

        try:
            self.label.setText("Conversion en cours, veuillez patienter...")
            QApplication.processEvents()

            cv = Converter(self.pdf_path)
            cv.convert(output_path, start=0, end=None)
            cv.close()

            QMessageBox.information(self, "Succès", f"Conversion terminée :\n{output_path}")
            self.label.setText("Conversion terminée !")

        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Une erreur est survenue :\n{str(e)}")
            self.label.setText("Erreur lors de la conversion.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PDFtoWordApp()
    window.show()
    sys.exit(app.exec())
