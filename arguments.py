# def add(*args):
#     sum = 0
#     for i in args:
#         sum = sum+i
#     print(sum)
# add(1,2,3)
def details(**kwargs):
    for key,values in kwargs.items():
        print(key,":",values)
details(name="sunil",age=22,gender = "male")