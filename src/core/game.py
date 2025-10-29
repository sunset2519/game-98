import random


class Game:
    def __init__(self, size=9, colors=7, balls_to_line=5):
        self.game_over = None
        self.next_balls = None
        self.score = None
        self.selected = None
        self.board = None
        self.size = size
        self.colors = colors
        self.balls_to_line = balls_to_line
        self.reset_game()

    def reset_game(self):
        self.board = [[0 for _ in range(self.size)] for _ in range(self.size)]
        self.selected = None
        self.score = 0
        self.next_balls = []
        self.game_over = False
        self.generate_next_balls()
        self.place_next_balls()

    def generate_next_balls(self):
        self.next_balls = [(random.randint(1, self.colors),
                            random.randint(0, self.size - 1),
                            random.randint(0, self.size - 1)) for _ in range(3)]

    def place_next_balls(self):
        empty_cells = [(i, j) for i in range(self.size)
                       for j in range(self.size) if self.board[i][j] == 0]

        if len(empty_cells) < len(self.next_balls):
            self.game_over = True
            return False

        for ball in self.next_balls:
            color, i, j = ball
            if self.board[i][j] == 0:
                self.board[i][j] = color
            else:
                for x, y in empty_cells:
                    if self.board[x][y] == 0:
                        self.board[x][y] = color
                        break

        self.remove_completed_lines()
        self.generate_next_balls()
        return True

    def select_cell(self, row, col):
        if self.game_over or self.board[row][col] == 0:
            return False
        self.selected = (row, col)
        return True

    def move_ball(self, to_row, to_col):
        if self.game_over or not self.selected or self.board[to_row][to_col] != 0:
            return False

        from_row, from_col = self.selected
        if not self.has_path(from_row, from_col, to_row, to_col):
            return False

        self.board[to_row][to_col] = self.board[from_row][from_col]
        self.board[from_row][from_col] = 0
        self.selected = None

        if not self.remove_completed_lines():
            self.place_next_balls()
        return True

    def has_path(self, from_row, from_col, to_row, to_col):
        visited = [[False] * self.size for _ in range(self.size)]
        queue = [(from_row, from_col)]
        visited[from_row][from_col] = True

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while queue:
            row, col = queue.pop(0)
            if row == to_row and col == to_col:
                return True
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if (0 <= nr < self.size and 0 <= nc < self.size and
                        not visited[nr][nc] and
                        (self.board[nr][nc] == 0 or (nr == to_row and nc == to_col))):
                    visited[nr][nc] = True
                    queue.append((nr, nc))
        return False

    def remove_completed_lines(self):
        lines = self.find_completed_lines()
        if not lines:
            return False

        for line in lines:
            for row, col in line:
                self.board[row][col] = 0
            self.score += len(line) * 10
        return True

    def find_completed_lines(self):
        lines = []
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:
                    continue
                color = self.board[i][j]

                # горизонтальная
                if j <= self.size - self.balls_to_line:
                    line = [(i, j)]
                    for k in range(1, self.balls_to_line):
                        if self.board[i][j + k] == color:
                            line.append((i, j + k))
                        else:
                            break
                    if len(line) >= self.balls_to_line:
                        lines.append(line)

                # вертикальная
                if i <= self.size - self.balls_to_line:
                    line = [(i, j)]
                    for k in range(1, self.balls_to_line):
                        if self.board[i + k][j] == color:
                            line.append((i + k, j))
                        else:
                            break
                    if len(line) >= self.balls_to_line:
                        lines.append(line)

                # диагональ (сверху-слева направо-вниз)
                if i <= self.size - self.balls_to_line and j <= self.size - self.balls_to_line:
                    line = [(i, j)]
                    for k in range(1, self.balls_to_line):
                        if self.board[i + k][j + k] == color:
                            line.append((i + k, j + k))
                        else:
                            break
                    if len(line) >= self.balls_to_line:
                        lines.append(line)

                # диагональ (сверху-справа налево-вниз)
                if i <= self.size - self.balls_to_line and j >= self.balls_to_line - 1:
                    line = [(i, j)]
                    for k in range(1, self.balls_to_line):
                        if self.board[i + k][j - k] == color:
                            line.append((i + k, j - k))
                        else:
                            break
                    if len(line) >= self.balls_to_line:
                        lines.append(line)

        return lines

    @property
    def is_game_over(self):
        return self.game_over
