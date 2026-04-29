# 1) Loop from 0 to 9
for x in range(10):

    # 3) Check if divisible by 20
    if x % 20 == 0:
        print("twist")

    # 4) Check if divisible by 15
    elif x % 15 == 0:
        pass

    # 5) Check if divisible by 5
    elif x % 5 == 0:
        print("fizz")

    # 6) Check if divisible by 3
    elif x % 3 == 0:
        print("buzz")

    # 7) Otherwise print the number
    else:
        print(x)