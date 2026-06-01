class Cashbox(object):
    money = 0
    def __init__(self, money):
        self.money = money
    def top_up(self, money):
        self.money += money
    def count_1000(self):
        print(self.money//1000)
    def take_away(self, money):
        if self.money >= money:
            self.money -= money
            print(f"There is {self.money} in cashbox")
        else:
            raise ValueError("Not enough money!")
