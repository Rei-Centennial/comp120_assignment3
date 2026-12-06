class ScoreManager:

    def __init__(self):
        self.__goals = 0
        self.__attempts = 0
        self.__level = 1

    @property
    def goals(self):
        return self.__goals

    @property
    def attempts(self):
        return self.__attempts

    @property
    def level(self):
        return self.__level

    def record_shot(self, scored):
        self.__attempts += 1

        if scored:
            self.__goals += 1

    def next_level(self):
        self.__level += 1
        self.__goals = 0
        self.__attempts = 0