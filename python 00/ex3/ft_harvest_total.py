def ft_harvest_total():
    i = 1
    sum = 0
    for x in range(3):
        sum += int(input(f"Day {i} harvest: "))
        i+=1
    print(f"Total harvest: {sum}")