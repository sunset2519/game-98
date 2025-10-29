from PyQt6.QtWidgets import QDialog, QVBoxLayout, QTextBrowser, QPushButton
from PyQt6.QtCore import Qt


class RulesDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle("Правила игры")
        self.setModal(True)
        self.resize(500, 400)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)

        rules_text = """
        <h1>Линии 98 - Правила игры</h1>
        <p><b>Цель игры:</b> Набирайте очки, создавая линии из 5 и более шаров одного цвета.</p>

        <h2>Как играть:</h2>
        <ul>
            <li>Кликните на шар, чтобы выбрать его, затем кликните на пустую клетку, чтобы переместить</li>
            <li>Шары перемещаются по горизонтали и вертикали через пустые клетки</li>
            <li>После каждого хода появляются 3 новых шара</li>
            <li>Линии из 5 и более шаров (в любом направлении) исчезают и приносят очки, в зависимости от количества шаров в линии, чем больше шаров в линии, тем больше очков</li>
        </ul>

        <h2>Конец игры:</h2>
        <p>Если на поле не остаётся свободного места для новых шаров, то игра завершается</p>
        """

        text_browser = QTextBrowser()
        text_browser.setHtml(rules_text)
        layout.addWidget(text_browser)

        close_btn = QPushButton("Закрыть")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn, alignment=Qt.AlignmentFlag.AlignCenter)