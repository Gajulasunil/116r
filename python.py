'''check a prime number'''
# n = int(input("enter a number:"))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         count +=1
# if count ==2:
#     print("enter number is a prime number",n)
# else:
#     print("not a prime number",n)
'''all prime number from 1 - N'''
# a = int(input("enter the start range:"))
# b = int(input("enter the end range:"))
# for i in range(a,b+1):
#     count = 0
#     for j in range(1,i+1):
#         if i%j==0:
#             count +=1
#     if count ==2:
#         print("prime :",i)

'''count all prime 1-100'''
# count = 0
# for i in range(1,101):
#     c = 0
#     for j in range(1,i+1):
#         if i%j==0:
#             c+=1
#     if c==2:
#         print(i)
#         count +=1
# print("count :",count)

'''sum of all prime 1-100'''
# sum = 0
# for i in range(1,101):
#     c = 0
#     for j in range(1,i+1):
#         if i%j == 0:
#             c+=1
#     if c == 2:
#         print(i)
#         sum+=i
#         print("sum:",sum)
# print("all prime numbers sum:",sum)

'''perfect number logic :- sum of the factors excluding itself
example :- 6 =1+2+3
'''
# a = int(input('enter a numnber:'))
# sum = 0
# for i in range(1,a):
#     if a%i==0:
#         sum = sum+i
# if sum == a:
#     print("perfect number")
# else:
#     print("not a perfect number")

