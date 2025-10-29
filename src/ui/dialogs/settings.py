from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QSpinBox, QPushButton, QFrame)


class SettingsDialog(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle("Настройки")
        self.setModal(True)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.setLayout(layout)

        # размер
        size_layout = QHBoxLayout()
        size_layout.addWidget(QLabel("Размер поля (9-15):"))
        self.size_spinbox = QSpinBox()
        self.size_spinbox.setRange(9, 15)
        self.size_spinbox.setValue(self.parent().board_size)
        size_layout.addWidget(self.size_spinbox)
        layout.addLayout(size_layout)

        # цвет
        colors_layout = QHBoxLayout()
        colors_layout.addWidget(QLabel("Количество цветов (3-7):"))
        self.colors_spinbox = QSpinBox()
        self.colors_spinbox.setRange(3, 7)
        self.colors_spinbox.setValue(self.parent().colors_count)
        colors_layout.addWidget(self.colors_spinbox)
        layout.addLayout(colors_layout)

        # линии
        line_layout = QHBoxLayout()
        line_layout.addWidget(QLabel("Шаров в линию (5-7):"))
        self.line_spinbox = QSpinBox()
        self.line_spinbox.setRange(5, 7)
        self.line_spinbox.setValue(self.parent().balls_to_line)
        line_layout.addWidget(self.line_spinbox)
        layout.addLayout(line_layout)

        # отображение цветов
        colors_display_layout = QHBoxLayout()
        colors_display_layout.addWidget(QLabel("Используемые цвета:"))

        self.color_frames = []
        for i in range(7):
            frame = QFrame()
            frame.setFixedSize(30, 30)
            if i < len(self.parent().colors):
                frame.setStyleSheet(f"background-color: {self.parent().colors[i].name()}; border: 1px solid black;")
            else:
                frame.setStyleSheet("background-color: gray; border: 1px solid black;")
            self.color_frames.append(frame)
            colors_display_layout.addWidget(frame)

        layout.addLayout(colors_display_layout)

        # кнопки
        buttons_layout = QHBoxLayout()
        ok_btn = QPushButton("ОК")
        ok_btn.clicked.connect(self.accept)
        cancel_btn = QPushButton("Отмена")
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(ok_btn)
        buttons_layout.addWidget(cancel_btn)
        layout.addLayout(buttons_layout)