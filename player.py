from game_object import GameObject


class Player(GameObject):

    def __init__(self, x, y):
        super().__init__(x, y)
        self.direction = "center"

    def aim(self, direction):
        self.direction = direction

    def draw(self, canvas):
        positions = {
            "left": 180,
            "center": 350,
            "right": 520
        }

        target = positions[self.direction]

        canvas.create_line(
            self.x, self.y,
            target, 150,
            fill="yellow",
            width=3,
            dash=(5, 5),
            arrow="last"
        )