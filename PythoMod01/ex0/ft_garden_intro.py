
def ft_garden_intro(plant: str, height: int, age: int) -> None:
    print("=== Welcome to My Garden ===")
    print(f"Plant: {plant}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print(f"\n=== End of Program ===")

def main():
    ft_garden_intro("Rose", 25, 30)


if __name__ == "__main__":
    main()
