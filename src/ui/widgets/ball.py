from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QBrush, QColor, QPen
from PyQt6.QtCore import QSize


class BallWidget(QWidget):
    def __init__(self, color=None, size=40, selected=False):
        super().__init__()
        self.color = color
        self.size = size
        self.selected = selected
        self.setFixedSize(QSize(size, size))

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Рисуем фон клетки
        if self.selected:
            # Подсветка для выбранной клетки
            painter.setBrush(QBrush(QColor(220, 220, 255)))
        else:
            # Стандартный фон клетки
            painter.setBrush(QBrush(QColor(250, 250, 250)))

        # Рисуем клетку с границей
        painter.setPen(QPen(QColor(180, 180, 180), 2))  # Более толстая серая граница
        painter.drawRect(1, 1, self.size - 2, self.size - 2)

        # Рисуем шар, если он есть в клетке
        if self.color:
            painter.setBrush(QBrush(self.color))
            painter.setPen(QPen(QColor(0, 0, 0), 1))  # Черная граница для шара
            painter.drawEllipse(4, 4, self.size - 8, self.size - 8)  #
