from game_object import GameObject


class Ball(GameObject):

    def reset(self):
        self.x = 350
        self.y = 410

    def move(self, target_x, target_y):
        self.x += (target_x - self.x) * 0.2
        self.y += (target_y - self.y) * 0.2

    def draw(self, canvas):
        x, y = self.x, self.y

        canvas.create_oval(x-15, y-15, x+15, y+15,
                           fill="white", outline="black", width=2)

        canvas.create_polygon(
            x, y-7,
            x+7, y-2,
            x+4, y+7,
            x-4, y+7,
            x-7, y-2,
            fill="black"
        )