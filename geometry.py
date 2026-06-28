pi = 3.14159265359


def triangle_area():
    while True:
        cnt = 0
        base = (input("Insert triangle base: ")).strip()
        if base.count(".") == 1 and base[0].isdigit() and base[len(base)-1] != ".":
            for i in range(len(base)):
                if base[i].isdigit():
                    cnt += 1
            if cnt == len(base) - 1:
                base = float(base)
                break
        elif base.isdigit():
            base = float(base)
            break
    while True:
        cnt = 0
        height = (input("Insert triangle height: ")).strip()
        if height.count(".") == 1 and height[0].isdigit() and height[len(height)-1] != ".":
            for i in range(len(height)):
                if height[i].isdigit():
                    cnt += 1
            if cnt == len(height) - 1:
                height = float(height)
                break
        elif height.isdigit():
            height = float(height)
            break
    return (base * height) / 2


def square_perimeter():
    while True:
        cnt = 0
        side = (input("Insert a square side: ")).strip()
        if side.count(".") == 1 and side[0].isdigit() and side[len(side)-1] != ".":
            for i in range(len(side)):
                if side[i].isdigit():
                    cnt += 1
            if cnt == len(side) - 1:
                side = float(side)
                break
        elif side.isdigit():
            side = float(side)
            break
    return 4*side


def square_area():
    while True:
        cnt = 0
        side = (input("Insert a square side: ")).strip()
        if side.count(".") == 1 and side[0].isdigit() and side[len(side)-1] != ".":
            for i in range(len(side)):
                if side[i].isdigit():
                    cnt += 1
            if cnt == len(side) - 1:
                side = float(side)
                break
        elif side.isdigit():
            side = float(side)
            break
    return side*side


def circle_perimeter():
    while True:
        cnt = 0
        radius = (input("Insert a radius: ")).strip()
        if radius.count(".") == 1 and radius[0].isdigit() and radius[len(radius)-1] != ".":
            for i in range(len(radius)):
                if radius[i].isdigit():
                    cnt += 1
            if cnt == len(radius) - 1:
                radius = float(radius)
                break
        elif radius.isdigit():
            radius = float(radius)
            break
    return 4*pi*radius


def circle_area():
    while True:
        cnt = 0
        radius = (input("Insert a radius: ")).strip()
        if radius.count(".") == 1 and radius[0].isdigit() and radius[len(radius)-1] != ".":
            for i in range(len(radius)):
                if radius[i].isdigit():
                    cnt += 1
            if cnt == len(radius) - 1:
                radius = float(radius)
                break
        elif radius.isdigit():
            radius = float(radius)
            break
    return pi*radius**2


print("Triangle Area: ", end="")
area = triangle_area()
print(area)
print("Square Perimeter: ", end="")
perimeter = square_perimeter()
print(perimeter)
print("Square Area: ", end="")
squaria = square_area()
print(squaria)
print("Circle Perimeter: ", end="")
circperimeter = circle_perimeter()
print(circperimeter)
print("Circle Area: ", end="")
circaria = circle_area()
print(circaria)

