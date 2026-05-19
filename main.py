import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_offline_education import Ui_MainWindow


class App(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # START AT PAGE 1
        self.ui.stackedWidget.setCurrentIndex(0)

        # ======================
        # PAGE NAVIGATION
        # ======================

        self.ui.nextButton.clicked.connect(
            lambda: self.ui.stackedWidget.setCurrentIndex(1)
        )

        self.ui.nextButton2.clicked.connect(
            lambda: self.ui.stackedWidget.setCurrentIndex(2)
        )

        self.ui.backButton.clicked.connect(
            lambda: self.ui.stackedWidget.setCurrentIndex(0)
        )

        # ======================
        # GO TO QUIZ PAGE (PAGE 4)
        # ======================

        self.ui.backButton.clicked.connect(
            lambda: self.ui.stackedWidget.setCurrentIndex(3)
        )

        # ======================
        # QUIZ LOGIC
        # ======================

        self.ui.submitButton.clicked.connect(self.checkQuiz)

    def checkQuiz(self):

        score = 0

        # Math
        if self.ui.ans1.text().strip().lower() == "true":
            score += 1

        # Science
        if self.ui.ans2.text().strip().lower() == "true":
            score += 1

        # English
        if self.ui.ans3.text().strip().lower() == "true":
            score += 1

        # History
        if self.ui.ans4.text().strip().lower() == "false":
            score += 1

        percent = (score / 4) * 100

        self.ui.resultLabel.setText(
            f"Score: {score}/4\nPercentage: {percent:.0f}%"
        )


# RUN APP
app = QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec())