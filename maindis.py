import tkinter as tk
import random

# ----------------------------
#     НАСТРОЙКИ
# ----------------------------
GRID_SIZE = 4
CELL_SIZE = 100
GAP = 10
BACKGROUND_COLOR = "#bbada0"
EMPTY_COLOR = "#cdc1b4"

TILE_COLORS = {
    2: ("#eee4da", "#776e65"),
    4: ("#ede0c8", "#776e65"),
    8: ("#f2b179", "#f9f6f2"),
    16: ("#f59563", "#f9f6f2"),
    32: ("#f67c5f", "#f9f6f2"),
    64: ("#f65e3b", "#f9f6f2"),
    128: ("#edcf72", "#f9f6f2"),
    256: ("#edcc61", "#f9f6f2"),
    512: ("#edc850", "#f9f6f2"),
    1024: ("#edc53f", "#f9f6f2"),
    2048: ("#edc22e", "#f9f6f2"),
}


# ===========================================================
#                 ЛОГИКА ИГРЫ 2048
# ===========================================================

class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048")

        self.score = 0
        self.board = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]

        self.frame = tk.Frame(root, bg=BACKGROUND_COLOR)
        self.frame.pack(padx=10, pady=10)

        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 16))
        self.score_label.pack()

        # создаём сетку
        self.cells = []
        for i in range(GRID_SIZE):
            row = []
            for j in range(GRID_SIZE):
                cell_frame = tk.Frame(self.frame, width=CELL_SIZE, height=CELL_SIZE,
                                      bg=EMPTY_COLOR)
                cell_frame.grid(row=i, column=j, padx=GAP, pady=GAP)
                cell_frame.grid_propagate(False)

                label = tk.Label(cell_frame, text="", font=("Arial", 24, "bold"))
                label.pack(expand=True, fill="both")
                row.append(label)
            self.cells.append(row)

        # начальные плитки
        self.add_tile()
        self.add_tile()
        self.update_ui()

        # управление
        self.root.bind("<Up>", lambda e: self.move("up"))
        self.root.bind("<Down>", lambda e: self.move("down"))
        self.root.bind("<Left>", lambda e: self.move("left"))
        self.root.bind("<Right>", lambda e: self.move("right"))

    # ----------------------------
    #   ДОБАВЛЕНИЕ ПЛИТКИ
    # ----------------------------
    def add_tile(self):
        empty = [(i, j) for i in range(GRID_SIZE) for j in range(GRID_SIZE) if self.board[i][j] == 0]
        if not empty:
            return
        i, j = random.choice(empty)
        self.board[i][j] = random.choice([2, 2, 4])

    # ----------------------------
    #   ОТОБРАЖЕНИЕ
    # ----------------------------
    def update_ui(self):
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                value = self.board[i][j]
                label = self.cells[i][j]

                if value == 0:
                    label.config(text="", bg=EMPTY_COLOR)
                else:
                    bg, fg = TILE_COLORS.get(value, ("#3c3a32", "white"))
                    label.config(text=str(value), bg=bg, fg=fg)

        self.score_label.config(text=f"Score: {self.score}")
        self.root.update_idletasks()

    # ----------------------------
    #   ДВИЖЕНИЕ
    # ----------------------------
    def move(self, direction):
        old_board = [row[:] for row in self.board]

        if direction == "left":
            self.move_left()
        elif direction == "right":
            self.move_right()
        elif direction == "up":
            self.move_up()
        elif direction == "down":
            self.move_down()

        if old_board != self.board:
            self.add_tile()
            self.update_ui()

    # --- базовые операции ---
    def compress(self, row):
        new_row = [i for i in row if i != 0]
        new_row += [0] * (GRID_SIZE - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(GRID_SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                row[i + 1] = 0
                self.score += row[i]
        return row

    # --- движение плиток ---
    def move_left(self):
        for i in range(GRID_SIZE):
            row = self.board[i]
            row = self.compress(row)
            row = self.merge(row)
            row = self.compress(row)
            self.board[i] = row

    def move_right(self):
        for i in range(GRID_SIZE):
            row = list(reversed(self.board[i]))
            row = self.compress(row)
            row = self.merge(row)
            row = self.compress(row)
            self.board[i] = list(reversed(row))

    def move_up(self):
        for j in range(GRID_SIZE):
            col = [self.board[i][j] for i in range(GRID_SIZE)]
            col = self.compress(col)
            col = self.merge(col)
            col = self.compress(col)
            for i in range(GRID_SIZE):
                self.board[i][j] = col[i]

    def move_down(self):
        for j in range(GRID_SIZE):
            col = [self.board[i][j] for i in range(GRID_SIZE)][::-1]
            col = self.compress(col)
            col = self.merge(col)
            col = self.compress(col)
            col = col[::-1]
            for i in range(GRID_SIZE):
                self.board[i][j] = col[i]


# ===========================================================
#                      ЗАПУСК
# ===========================================================
root = tk.Tk()
game = Game2048(root)
root.mainloop()
