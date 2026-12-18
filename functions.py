# import math
# """the area of square"""
# def area_square():
#     a = int(input("enter side :"))
#     print("area of the square:",a**2)
# def area_rectangle():
#     l = int(input("enter length:"))
#     w = int(input("enter weight:"))
#     print("area of the rectangle:",l*w)
# def area_circle():
#     r = int(input("enter the radius :"))
#     area = 3.14*r*r
#     print("area of the circle:",area)
# def area_trapizoid():
#     a =int(input('first parallel side :'))
#     b =int(input("second parallel side :"))
#     h = int(input("height of the side :"))
#     area = 0.5*(a+b)*h
#     print("area of the trapizoid:",area)
# def area_hexagon():
#     s= int(input("enter the side :"))
#     area = (3*math.sqrt(3)/2)*s*s
#     print("area of the hexagon:",area)
# def area_cube():
#     s = int(input("enter your side value:"))
#     area = 6*s*s
#     print("area of the cube :",area)
# choice = int(input("enter your number:"))
# while choice >0:
#     if choice ==1:
#         area_square()
#     elif choice ==2:
#         area_rectangle()
#     elif choice ==3:
#         area_circle()
#     elif choice == 4:
#         area_trapizoid()
#     elif choice == 5:
#         area_hexagon()
#     elif choice == 6:
#         area_cube
    
# def Strong(a):
#     temp = a
#     strong = 0
#     while temp > 0:
#         rem = temp %10
#         sum = 1
#         for i in range(1,rem+1):
#             sum = sum * i
#         temp = temp //10
#         strong +=sum
#     return strong
# print(Strong(145))

# def larg(a):
#     largest = 0
#     while a>0:
#         rem = a%10
#         if rem>=largest:
#             largest = rem
#         a=a//10
#     return largest
# print(larg(59832))

# def second_largest(a):
#     largest = -1
#     second = -1
#     while a>0:
#         rem = a%10
#         if rem > largest :
#             second = largest 
#             largest = rem
#         elif rem > second and rem != largest:
#             second = rem
#         a = a//10
#     return second
# print(second_largest(397492374))

# def sum_digits(a):
#     sum = 0
#     while a>0:
#         rem = a%10
#         sum = sum +rem
#         a = a//10
#     return sum
# print(sum_digits(12345))
 
# def reverse(a):
#     rev = 0
#     while a>0:
#         rem = a%10
#         rev =rev*10+rem
#         a //=10
#     return rev
# print(reverse(12345))

# def palindrome(a):
#     temp = a
#     rev = 0
#     while a >0:
#         rem = a%10
#         rev = rev*10+rem
#         a //=10
#     return rev==temp
# print(palindrome(1512))

# def even_or_odd(a):
#     even_c = 0
#     odd_c = 0
#     while a>0:
#         rem = a%10
#         if rem%2==0:
#             even_c +=1
#         else:
#             odd_c +=1
#         a //=10
#     return ("even count",even_c,"odd_c",odd_c)
# print(even_or_odd(1234567890))

# def prime(a):
#     for i in range(2,a):
#         if a%i==0:
#             print("not prime")
#             break
#         else:
#             print(" prime ")
# print(prime(15))


