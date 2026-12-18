
def ft_count_harvest_recursive(current: int = 1, days: int | None = None):
    if days is None:
        days = int(input("Days until harvest: "))
    if current > days:
        print("Harvest time!")
        return
    print(f"Day {current}")
    ft_count_harvest_recursive(current + 1, days)


ft_count_harvest_recursive()
