# function in python 
# function means  block of statement that peform a specific task.
# example program
# def calcL_sum(a,b);  /input
# sum = a+b
# print(sum)
# return sum / output //////
 
# fucntion definition 
# # def calcl_total(a, b)://praramenter
# #     return a * b
# # total = calcl_total(9, 5) //fucntion call //arguments
# print(total)
# whitout function also we used in python function program////////////////////
def mohammad_sofian():
    print("musah")
mohammad_sofian()
def calcl_sum():
    print(2 + 444)
calcl_sum()

def calcl_avg():
    print(1 + 2 + 3 / 3)
calcl_avg()
#  first we write the numbers in parameters after add that then  divided by 3 after print that 
def nums_box(a ,b, c):
    sum = a + b + c
    box = sum / 3
    print(box)
    return box
nums_box(1, 2, 3)
# function types at program 1st as print() is used to first line inside add second line also add
print("mohammad",end = " ")
print("sofian")
# len() is used return the number of items in a container
# type() function 
# range() range object (start,stop,step)
# default parameters are which is used when no argument is passed
# when we do not use a call fucntion that time only use default parameter
# def calc_product(a = 1, b = 2):
#     print(a * b)
# calc_product()
# lets practies problems
# 1st qus
Dog = ["hyd", "dhl", "mp","rag", "muk", "ere"]
# def print_len(list):
#     print(len(Dog))
# print_len(Dog)
# 2 qus
# print("mohammad",end = " ")
# print("sofian")
def print_list(list):
    for items in list:
        print(item,end = " ")
# 3rd question
# i = 1
# while i <= 5:
#     print(i * 2)
#     i +=1
def cal_fact(n):
    fact = 1 
    for i in range(1,n+1):
        fact *=i
        print(fact)
cal_fact(6)
# 4th question usa convert indan rupes
def convter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"usd = ", inr_val, "inr")
# convter(1)
# home work problem
i = 1
while i <= 10:
    if i % 2== 0:
        print("enven number")
    else:
        print("odd")
    print(i)
    i += 1
# recursion are call itself repeatedly
# def show(n):
#     if(n == 0):
#       return
#     print(n)
#     show(n-1)
# show(5)
# def show(n):
#     if(n == 0):
#         rerturn
#     print(n)
#     print(n-1)
# show(5)
def fact(n):
    if(n == 1 or n == 0):
        return 1
    return fact(n-1)* n
print(fact(6))    
# lets proacties problems
# 1st qs
# write a recurise function to print all elements in a list
def sum(n):
    if(n ==0):
        return 0
    return sum(n-1)+ n
 sum = sum(5)
print(sum)

 
