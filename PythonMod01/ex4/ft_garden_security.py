DEFAULT_GROWTH = 0.5
DAYS_IN_WEEK = 7
DECIMALS = 1
MIN_HEIGHT = 1
MIN_AGE = 0
DEFAULT_HEIGHT = MIN_HEIGHT
DEFAULT_AGE = MIN_AGE


class Plant:
    def __init__(self, name, height, days, growth=DEFAULT_GROWTH):
        self._name = name
        self._growth = growth
        self._height = DEFAULT_HEIGHT
        self._days = DEFAULT_AGE
        self.set_height(height)
        self.set_age(days)

    def age(self):
        self._days += 1

    def grow(self):
        self._height += self._growth

    def show(self):
        print(f"{self._name}: {round(self._height, DECIMALS)}cm, "
              f"{self._days} days old")

    def set_height(self, value):
        if value < MIN_HEIGHT:
            print(f"Error: {value} is not a possible height")
            return
        self._height = value

    def set_age(self, value):
        if value < MIN_AGE:
            print(f"Error: {value} is not a possible age")
            return
        self._days = value

    def get_height(self):
        return self._height

    def get_age(self):
        return self._days

def main():
    plants = [
		Plant("Rose", 25.0, 30),
		Plant("Oak", 200.0, 365),
		Plant("Cactus", 5.0, 90),
		Plant("Sunflower", 80.0, 45),
		Plant("Fern", 15.0, 120),
	]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end = "")
        plant.show()

    plants[1].set_age(-6)
    plants[1].set_height(-213)

    for plant in plants:
        print("Created: ", end = "")
        plant.show()

if __name__ == "__main__":
    main()