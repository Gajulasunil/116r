import math
"""the area of square"""
def area_square():
    a = int(input("enter side :"))
    print("area of the square:",a**2)
def area_rectangle():
    l = int(input("enter length:"))
    w = int(input("enter weight:"))
    print("area of the rectangle:",l*w)
def area_circle():
    r = int(input("enter the radius :"))
    area = 3.14*r*r
    print("area of the circle:",area)
def area_trapizoid():
    a =int(input('first parallel side :'))
    b =int(input("second parallel side :"))
    h = int(input("height of the side :"))
    area = 0.5*(a+b)*h
    print("area of the trapizoid:",area)
def area_hexagon():
    s= int(input("enter the side :"))
    area = (3*math.sqrt(3)/2)*s*s
    print("area of the hexagon:",area)
def area_cube():
    s = int(input("enter your side value:"))
    area = 6*s*s
    print("area of the cube :",area)
choice = int(input("enter your number:"))
while choice >0:
    if choice ==1:
        area_square()
    elif choice ==2:
        area_rectangle()
    elif choice ==3:
        area_circle()
    elif choice == 4:
        area_trapizoid()
    elif choice == 5:
        area_hexagon()
    elif choice == 6:
        area
    
    