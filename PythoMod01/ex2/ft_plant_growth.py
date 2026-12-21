DAYS_IN_WEEK = 7
DECIMALS = 1

class Plant:
    def __init__(self, name, height, days, growth):
        self.name = name
        self.height = height
        self.days = days
        self.growth = growth

    def age(self):
        self.days += 1

    def grow(self):
        self.height += self.growth

    def show(self):
        print(f"{self.name}: {round(self.height, DECIMALS)}cm, {self.days} days old")


def main():
    rose = Plant("Rose", 25.0, 30, 0.8)

    print("=== Garden Plant Growth ===")
    rose.show()
    start_height = rose.height

    for day in range(1, DAYS_IN_WEEK + 1):
        rose.grow()
        rose.age()
        print(f"=== Day {day} ===")
        rose.show()

    growth = rose.height - start_height
    print(f"Growth this week: {round(growth, DECIMALS)}cm")


if __name__ == "__main__":
    main()