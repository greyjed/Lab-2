v = float(input('швидкість (км\с): '))
if v <= 0:
    print('не дійсне число')
else:
    if v < 7.8:
        print('device has crashed on earth')
    elif v <= 11.2:
        print('The device became a satellite of the Earth.')
    elif v <= 16.4:
        print('The device became a satellite of the Sun.')
    else:
        print('the device left the Solar system.')