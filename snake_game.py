import random
import tkinter as tk


CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
WINDOW_WIDTH = CELL_SIZE * GRID_WIDTH
WINDOW_HEIGHT = CELL_SIZE * GRID_HEIGHT


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Snake")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            bg="#111827",
            highlightthickness=0,
        )
        self.canvas.pack()

        self.score_text = self.canvas.create_text(
            12,
            12,
            anchor="nw",
            fill="white",
            font=("Arial", 14, "bold"),
        )

        self.snake = [(10, 10), (9, 10), (8, 10)]
        self.direction = "Right"
        self.next_direction = "Right"
        self.food = self.create_food()
        self.score = 0
        self.game_over = False
        self.paused = False

        self.opposites = {
            "Up": "Down",
            "Down": "Up",
            "Left": "Right",
            "Right": "Left",
        }

        self.root.bind("<KeyPress>", self.handle_key)
        self.draw()
        self.tick()

    def create_food(self):
        while True:
            position = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if position not in self.snake:
                return position

    def handle_key(self, event):
        directions = {
            "Up": "Up",
            "w": "Up",
            "W": "Up",
            "Down": "Down",
            "s": "Down",
            "S": "Down",
            "Left": "Left",
            "a": "Left",
            "A": "Left",
            "Right": "Right",
            "d": "Right",
            "D": "Right",
        }

        if event.keysym in ("space", "p", "P"):
            if not self.game_over:
                self.paused = not self.paused
                self.draw()
            return

        if event.keysym == "r" or event.keysym == "R":
            self.restart()
            return

        direction = directions.get(event.keysym)
        if direction and self.opposites[direction] != self.direction:
            self.next_direction = direction

    def restart(self):
        self.snake = [(10, 10), (9, 10), (8, 10)]
        self.direction = "Right"
        self.next_direction = "Right"
        self.food = self.create_food()
        self.score = 0
        self.game_over = False
        self.paused = False
        self.draw()

    def tick(self):
        if not self.game_over and not self.paused:
            self.move()
        self.draw()
        self.root.after(110, self.tick)

    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]

        movements = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0),
        }
        dx, dy = movements[self.direction]
        new_head = (head_x + dx, head_y + dy)

        if (
            new_head[0] < 0
            or new_head[0] >= GRID_WIDTH
            or new_head[1] < 0
            or new_head[1] >= GRID_HEIGHT
            or new_head in self.snake
        ):
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.food = self.create_food()
        else:
            self.snake.pop()

    def draw(self):
        self.canvas.delete("game")

        for x, y in self.snake:
            self.canvas.create_rectangle(
                x * CELL_SIZE,
                y * CELL_SIZE,
                (x + 1) * CELL_SIZE,
                (y + 1) * CELL_SIZE,
                fill="#22c55e",
                outline="#15803d",
                tags="game",
            )

        food_x, food_y = self.food
        self.canvas.create_oval(
            food_x * CELL_SIZE + 3,
            food_y * CELL_SIZE + 3,
            (food_x + 1) * CELL_SIZE - 3,
            (food_y + 1) * CELL_SIZE - 3,
            fill="#ef4444",
            outline="#fca5a5",
            tags="game",
        )

        self.canvas.itemconfigure(
            self.score_text,
            text=f"Score: {self.score}",
            tags="game",
        )

        if self.paused:
            self.canvas.create_text(
                WINDOW_WIDTH // 2,
                WINDOW_HEIGHT // 2,
                text="PAUSED\nPress P or Space to continue",
                fill="#facc15",
                font=("Arial", 24, "bold"),
                justify="center",
                tags="game",
            )

        if self.game_over:
            self.canvas.create_rectangle(
                150,
                180,
                450,
                320,
                fill="#111827",
                outline="#ef4444",
                width=3,
                tags="game",
            )
            self.canvas.create_text(
                WINDOW_WIDTH // 2,
                230,
                text="GAME OVER",
                fill="#ef4444",
                font=("Arial", 28, "bold"),
                tags="game",
            )
            self.canvas.create_text(
                WINDOW_WIDTH // 2,
                275,
                text=f"Score: {self.score}\nPress R to restart",
                fill="white",
                font=("Arial", 16),
                justify="center",
                tags="game",
            )


if __name__ == "__main__":
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()
