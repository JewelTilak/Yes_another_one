import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QMessageBox, QFileDialog, QInputDialog
)
from PyQt5.QtGui import QIcon

class FaceApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Face Recognition System")
        self.setGeometry(300, 150, 400, 350)

        layout = QVBoxLayout()

        # Buttons
        self.register_btn = QPushButton("Register New Face")
        self.recognize_btn = QPushButton("Recognize Face")
        self.manage_btn = QPushButton("Manage Dataset")
        self.quit_btn = QPushButton("Exit")

        # Add buttons
        layout.addWidget(self.register_btn)
        layout.addWidget(self.recognize_btn)
        layout.addWidget(self.manage_btn)
        layout.addWidget(self.quit_btn)

        # Connect actions
        self.register_btn.clicked.connect(self.register_face)
        self.recognize_btn.clicked.connect(self.recognize_face)
        self.manage_btn.clicked.connect(self.manage_dataset)
        self.quit_btn.clicked.connect(self.close)

        self.setLayout(layout)

    def register_face(self):
        os.system("python train.py")

    def recognize_face(self):
        os.system("python recognise.py")

    def manage_dataset(self):
        folder = "data"
        if not os.path.exists(folder):
            os.makedirs(folder)
        files = [f for f in os.listdir(folder) if f.endswith('.npy')]

        if not files:
            QMessageBox.information(self, "No Data", "No registered faces found.")
            return

        file, ok = QInputDialog.getItem(self, "Manage Dataset", "Choose file:", files, 0, False)
        if ok and file:
            choice, ok2 = QInputDialog.getItem(self, "Action", "Choose an action:", ["Rename", "Delete"], 0, False)
            if ok2:
                if choice == "Rename":
                    new_name, ok3 = QInputDialog.getText(self, "Rename", "Enter new name:")
                    if ok3 and new_name:
                        os.rename(os.path.join(folder, file), os.path.join(folder, new_name + ".npy"))
                        QMessageBox.information(self, "Renamed", f"{file} → {new_name}.npy")
                elif choice == "Delete":
                    confirm = QMessageBox.question(self, "Confirm", f"Delete {file}?", QMessageBox.Yes | QMessageBox.No)
                    if confirm == QMessageBox.Yes:
                        os.remove(os.path.join(folder, file))
                        QMessageBox.information(self, "Deleted", f"{file} deleted.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FaceApp()
    window.show()
    sys.exit(app.exec_())
