def start(day , harvestDay):

    if (day == harvestDay):
        print("Harvest time !")
        return
    day += 1
    print(f"Day {day}")
    start(day, harvestDay)



def  ft_count_harvest_recursive():

    harvestDay = int(input("Days until harvest: "))
    start(0, harvestDay)