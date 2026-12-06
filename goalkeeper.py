import random
from game_object import GameObject


class Goalkeeper(GameObject):

    def choose_direction(self, direction, level):
        if random.random() < level * 0.15:
            choice = direction
        else:
            choice = random.choice(["left", "center", "right"])

        positions = {"left": 180, "center": 350, "right": 520}
        self.x = positions[choice]
        return choice

    def draw(self, canvas):
        x, y = self.x, self.y

        canvas.create_oval(x-15, y-55, x+15, y-25,
                           fill="bisque")
        canvas.create_rectangle(x-22, y-25, x+22, y+25,
                                fill="orange")
        canvas.create_line(x-45, y-10, x+45, y-10,
                           fill="orange", width=15)
        canvas.create_line(x-12, y+25, x-20, y+50,
                           fill="black", width=12)
        canvas.create_line(x+12, y+25, x+20, y+50,
                           fill="black", width=12)