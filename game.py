import tkinter as tk
from player import Player
from goalkeeper import Goalkeeper
from ball import Ball
from score_manager import ScoreManager


class Game:

    def __init__(self, window):
        self.window = window
        self.window.title("Penalty Masters")
        self.window.resizable(False, False)

        self.canvas = tk.Canvas(
            window, width=700, height=520,
            bg="#247a3c", highlightthickness=0
        )
        self.canvas.pack()

        self.start_button = tk.Button(
            window, text="Start / Restart Game",
            command=self.start_game,
            font=("Arial", 12, "bold")
        )
        self.start_button.pack(pady=8)

        self.window.bind("<Left>", lambda e: self.aim("left"))
        self.window.bind("<Up>", lambda e: self.aim("center"))
        self.window.bind("<Right>", lambda e: self.aim("right"))
        self.window.bind("<space>", self.shoot)

        self.player = Player(350, 410)
        self.goalkeeper = Goalkeeper(350, 150)
        self.ball = Ball(350, 410)
        self.score = ScoreManager()

        self.active = False
        self.busy = False
        self.message = "Press Start to play!"
        self.draw()

    def start_game(self):
        if self.busy:
            return

        self.score = ScoreManager()
        self.player.aim("center")
        self.goalkeeper.x = 350
        self.ball.reset()
        self.active = True
        self.message = "Choose a direction and shoot!"
        self.canvas.focus_set()
        self.draw()

    def aim(self, direction):
        if self.active and not self.busy:
            self.player.aim(direction)
            self.draw()

    def draw(self):
        self.canvas.delete("all")

        # Football pitch
        for x in range(0, 700, 100):
            self.canvas.create_rectangle(
                x, 60, x+50, 470,
                fill="#2e8948", outline=""
            )

        # Goal and net
        self.canvas.create_rectangle(
            100, 85, 600, 220,
            fill="#19542d", outline="white", width=5
        )

        for x in range(100, 601, 25):
            self.canvas.create_line(
                x, 85, x, 220, fill="#8eb69b"
            )

        for y in range(85, 221, 15):
            self.canvas.create_line(
                100, y, 600, y, fill="#8eb69b"
            )

        self.canvas.create_rectangle(
            60, 220, 640, 350,
            outline="white", width=3
        )

        # Scoreboard
        self.canvas.create_text(
            350, 20, text="PENALTY MASTERS",
            fill="white", font=("Arial", 22, "bold")
        )

        self.canvas.create_text(
            350, 50,
            text=f"Level: {self.score.level}/3   |   "
                 f"Goals: {self.score.goals}/5   |   "
                 f"Attempts: {self.score.attempts}/5",
            fill="white", font=("Arial", 13, "bold")
        )

        # Polymorphism: same method, different objects
        for obj in [self.player, self.goalkeeper, self.ball]:
            obj.draw(self.canvas)

        self.canvas.create_text(
            350, 460, text=self.message,
            fill="yellow", font=("Arial", 15, "bold")
        )

        self.canvas.create_text(
            350, 495,
            text="LEFT / UP / RIGHT: Aim     SPACE: Shoot",
            fill="white", font=("Arial", 12)
        )

    def shoot(self, event=None):
        if not self.active or self.busy:
            return

        self.busy = True

        direction = self.player.direction
        positions = {"left": 180, "center": 350, "right": 520}

        target_x = positions[direction]

        keeper_direction = self.goalkeeper.choose_direction(
            direction, self.score.level
        )

        scored = direction != keeper_direction

        self.message = "Shooting..."
        self.animate_shot(target_x, scored)

    def animate_shot(self, target_x, scored):
        self.ball.move(target_x, 150)
        self.draw()

        if abs(self.ball.y - 150) > 3:
            self.window.after(
                20, lambda: self.animate_shot(target_x, scored)
            )
        else:
            self.score.record_shot(scored)

            if scored:
                self.message = "GOAL!"
            else:
                self.message = "SAVED!"

            self.draw()
            self.window.after(1000, self.finish_shot)

    def finish_shot(self):
        self.ball.reset()
        self.goalkeeper.x = 350
        self.busy = False

        if self.score.attempts == 5:

            if self.score.goals < 3:
                self.message = "GAME OVER! Press Restart."
                self.active = False

            elif self.score.level == 3:
                self.message = "YOU WIN! Penalty Champion!"
                self.active = False

            else:
                self.score.next_level()
                self.message = "Next level! Keep going!"

        else:
            self.message = "Choose your next shot!"

        self.draw()