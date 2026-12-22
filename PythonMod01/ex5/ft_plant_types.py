DEFAULT_GROWTH = 0.5
DECIMALS = 1
MIN_HEIGHT = 0
MIN_AGE = 0
DEFAULT_HEIGHT = 0.0
DEFAULT_AGE = MIN_AGE
DEFAULT_NUTRITION = 0
NUTRITION_STEP = 1
SIMULATION_DAYS = 20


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
            print(f"{self._name}: Error, height can't be negative")
            return
        self._height = value * 1.0

    def set_age(self, value):
        if value < MIN_AGE:
            print(f"{self._name}: Error, age can't be negative")
            return
        self._days = value

    def get_height(self):
        return self._height

    def get_age(self):
        return self._days


class Flower(Plant):
    def __init__(self, name, height, days, color):
        super().__init__(name, height, days)
        self._color = color
        self._has_bloomed = False

    def bloom(self):
        self._has_bloomed = True

    def show(self):
        super().show()
        print(f" Color: {self._color}")
        if self._has_bloomed:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name, height, days, trunk_diameter):
        super().__init__(name, height, days)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(f"Tree {self._name} now produces a shade of "
              f"{round(self._height, DECIMALS)}cm long and "
              f"{round(self._trunk_diameter, DECIMALS)}cm wide.")

    def show(self):
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, DECIMALS)}cm")


class Vegetable(Plant):
    def __init__(self, name, height, days, harvest_season,
                 growth=DEFAULT_GROWTH):
        super().__init__(name, height, days, growth)
        self._harvest_season = harvest_season
        self._nutritional_value = DEFAULT_NUTRITION

    def age(self):
        super().age()
        self._nutritional_value += NUTRITION_STEP

    def grow(self):
        super().grow()
        self._nutritional_value += NUTRITION_STEP

    def show(self):
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


def main():
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 2.1)
    tomato.show()
    print(f"[make tomato grow and age for {SIMULATION_DAYS} days]")
    for _ in range(SIMULATION_DAYS):
        tomato.grow()
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()