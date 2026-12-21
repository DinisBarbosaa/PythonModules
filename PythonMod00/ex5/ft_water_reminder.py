
def ft_water_reminder():
    days_dry = int(input("Days since last watering: "))
    if (days_dry > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")


ft_water_reminder()
