DEFAULT_GROWTH = 0.5
DECIMALS = 1

class Plant:
    def __init__(self, name, height, days, growth = DEFAULT_GROWTH):
        self.name = name
        self.height = height
        self.days = days
        self.growth = growth

    def age(self):
        self.days += 1

    def grow(self):
        self.height += self.growth

    def show(self):
        print(f"{self.name}: {round(self.height, DECIMALS)}cm, "
              f"{self.days} days old")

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
        plant.show    

if __name__ == "__main__":
    main()