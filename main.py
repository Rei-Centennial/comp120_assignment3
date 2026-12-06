import tkinter as tk
from game import Game


def main():
    window = tk.Tk()
    game = Game(window)
    window.mainloop()


if __name__ == "__main__":
    main()