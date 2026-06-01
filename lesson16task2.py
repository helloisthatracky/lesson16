class Turtle(object):
    x = 0
    y = 0
    s = 1
    def __init__(self, x, y, s):
        self.x = x
        self.y = y
        self.s = s
    def go_up(self):
        self.y += self.s
    def go_down(self):
        self.y -= self.s
    def go_left(self):
        self.x -= self.s
    def go_right(self):
        self.x += self.s
    def evolve(self):
        self.s +=1
    def degrade(self):
        if self.s <=0:
            raise ValueError("Degrade can't be less than 0!")
        else:
            self.s -= 1
    def count_moves(self, x, y):
        dx = abs(self.x - x)
        dy = abs(self.y - y)
        if dx % self.s != 0 or dy % self.s != 0:
            return -1
        return dx // self.s + dy // self.s