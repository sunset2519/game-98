from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QGridLayout,
    QMessageBox,
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor

from src.core.game import Game
from src.ui.widgets.ball import BallWidget
from src.ui.dialogs.settings import SettingsDialog
from src.ui.dialogs.rules import RulesDialog


class GameWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.board_size = 9
        self.colors_count = 7
        self.balls_to_line = 5
        self.colors = [
            QColor(255, 0, 0),  # красный
            QColor(0, 255, 0),  # зеленый
            QColor(0, 0, 255),  # синий
            QColor(255, 255, 0),  # желтый
            QColor(255, 0, 255),  # фиолетовый
            QColor(0, 255, 255),  # голубой
            QColor(255, 128, 0),  # оранжевый
        ]
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Линии 98")
        self.setGeometry(100, 100, 600, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        top_buttons = QHBoxLayout()

        author_btn = QPushButton("Об авторе")
        author_btn.clicked.connect(self.show_author_info)
        top_buttons.addWidget(author_btn)

        rules_btn = QPushButton("Правила")
        rules_btn.clicked.connect(self.show_rules)
        top_buttons.addWidget(rules_btn)

        top_buttons.addStretch()

        main_layout.addLayout(top_buttons)

        self.score_label = QLabel("Счёт: 0")
        self.score_label.setFont(QFont("Arial", 16))
        main_layout.addWidget(self.score_label, alignment=Qt.AlignmentFlag.AlignCenter)

        self.board_widget = QWidget()
        self.board_layout = QGridLayout()
        self.board_layout.setSpacing(2)
        self.board_widget.setLayout(self.board_layout)
        main_layout.addWidget(self.board_widget, alignment=Qt.AlignmentFlag.AlignCenter)

        self.next_balls_label = QLabel("Следующие шары:")
        self.next_balls_label.setFont(QFont("Arial", 12))
        main_layout.addWidget(
            self.next_balls_label, alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.next_balls_widget = QWidget()
        self.next_balls_layout = QHBoxLayout()
        self.next_balls_layout.setSpacing(10)
        self.next_balls_widget.setLayout(self.next_balls_layout)
        main_layout.addWidget(
            self.next_balls_widget, alignment=Qt.AlignmentFlag.AlignCenter
        )

        buttons_widget = QWidget()
        buttons_layout = QHBoxLayout()
        buttons_widget.setLayout(buttons_layout)

        new_game_btn = QPushButton("Новая игра")
        new_game_btn.clicked.connect(self.new_game)
        buttons_layout.addWidget(new_game_btn)

        settings_btn = QPushButton("Настройки")
        settings_btn.clicked.connect(self.show_settings)
        buttons_layout.addWidget(settings_btn)

        main_layout.addWidget(buttons_widget)

        self.new_game()

    def show_author_info(self):
        author_dialog = QMessageBox(self)
        author_dialog.setWindowTitle("Об авторе")
        author_dialog.setTextFormat(Qt.TextFormat.RichText)
        author_dialog.setText(
            "<h2>Линии 98</h2>"
            "<p>Автор: Тареева Дарья, студентка 3 курса ВГУ</p>"
            "<p>Год создания: 2025</p>"
        )

        close_btn = author_dialog.addButton(
            "Закрыть", QMessageBox.ButtonRole.AcceptRole
        )
        close_btn.clicked.connect(author_dialog.close)

        author_dialog.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )
        author_dialog.exec()

    def new_game(self):
        self.game = Game(self.board_size, self.colors_count, self.balls_to_line)
        self.update_board()
        self.update_next_balls()
        self.update_score()

    def update_board(self):
        for i in reversed(range(self.board_layout.count())):
            self.board_layout.itemAt(i).widget().setParent(None)

        for i in range(self.game.size):
            for j in range(self.game.size):
                color_idx = self.game.board[i][j]
                color = self.colors[color_idx - 1] if color_idx > 0 else None
                selected = self.game.selected == (i, j) if self.game.selected else False
                ball = BallWidget(color, 40, selected)
                ball.setProperty("row", i)
                ball.setProperty("col", j)
                ball.mousePressEvent = self.create_ball_handler(i, j)
                self.board_layout.addWidget(ball, i, j)

    def update_next_balls(self):
        for i in reversed(range(self.next_balls_layout.count())):
            self.next_balls_layout.itemAt(i).widget().setParent(None)

        for ball in self.game.next_balls:
            color_idx, _, _ = ball
            color = self.colors[color_idx - 1] if color_idx > 0 else None
            ball_widget = BallWidget(color, 30)
            self.next_balls_layout.addWidget(ball_widget)

    def update_score(self):
        self.score_label.setText(f"Счёт: {self.game.score}")

    def create_ball_handler(self, row, col):
        def handler(event):
            if event.button() == Qt.MouseButton.LeftButton:
                if self.game.select_cell(row, col):
                    self.update_board()
                elif self.game.selected:
                    from_row, from_col = self.game.selected
                    if self.game.move_ball(row, col):
                        self.update_board()
                        self.update_next_balls()
                        self.update_score()
                        if self.game.is_game_over:
                            QMessageBox.information(
                                self,
                                "Конец игры",
                                f"Игра окончена!\nВаш счёт: {self.game.score}",
                            )

        return handler

    def show_settings(self):
        dialog = SettingsDialog(self)
        if dialog.exec():
            self.board_size = dialog.size_spinbox.value()
            self.colors_count = dialog.colors_spinbox.value()
            self.balls_to_line = dialog.line_spinbox.value()
            self.colors = self.colors[: self.colors_count]
            self.new_game()

    def show_rules(self):
        dialog = RulesDialog(self)
        dialog.exec()
