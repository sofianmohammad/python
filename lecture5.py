# loops in python
# loops are used to repeat  instructions it wile conditon used in code
# count = 1
# while count <= 8:
#     print("intalengent")
#     count += 1
#     # both are same processed in while loop
# i = 5
# while i <= 6 :
#     print(i)
#     i -= 1
# print("loop is ended")
# lets practise question problems 
# 1st question and 2sd question
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1
# # 3rs quesiton multiplication table
# i = 1
# while i <=10:
#     print(20* i)
#     i += 1
    # 4qs find the  length of index values  
subject = ["python", "javascript", "java"]

index = 0
while index < len(subject):
    print(index)
    index += 1

#  5th qrs finding the exact value 
numbers = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x = 36
idx = 0
while idx < len(numbers):
    if numbers[idx] == x:
        print("Found at idx:", idx)
    idx += 1

    # break is used to stop values and with also string character
# i = 1
# while i <= 5:
#     if(i ==4):
#         print("found at ind", i)
#         break
#     else:
#         print("finding..")
#     print(i)
#     i += 1
#     print("end of loop")
# continue  is used to execution in the current iteratio  and continues ,
# execution of the loop with the next iteration.
# continue process is  used to skip values in list /1 2 4/ 
# i = 0
# while i <= 5:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)
#     i += 1
#    //for loops are used for sequential traversal. for traversing list,string,tuple etc.
    # for loops are used only varaible ex: for /loop/ element in list 
    # nums = [1,2,3,4,5]
    # for val in nums:
    #     print(val)
 # for loop with else ///////
# str = "apnacollage"

# for cha in str:
#     if cha == 'a':
#         print("a founded")
#         break
#     print(cha)
# else:
    # print("end")
    # lets practies problems
    nums = (1,4,9,16,25,36,49,64,81,100)
    x = 49
    idx = 0
    for valu in nums:
        if (valu == x):
            print("number",idx)
        idx += 1
    # (range) is used to start form 0 and end with befor ending the number [0,5]
    # example 0,1,2,3,4, range(stat? ,stop, step?) start(5), start stop(2,10) s,s,s (2,10,2)
#  this  can stored in variable only in  the range
for el in range(10): 
    print(el)
for val in range(2, 10, 2):
    print(val)
#  lets practies  problems of by using for loop and range()
for i in range(100, 0, -1):
    print(i)
    # multiplication table using by while loop
# n = int(input("enter number :"))
# for el in range(1,11):
#     print(n *el)
    # bboth example here !!
#     i = 1
# while i <= 10:
#     print(12* i)
#     i += 1
# pass statement ("pass means it is null statement"), that does nothing
# when we write null statement does nothing 
# it is used a placeholder for future code.
for i in range(5):
    pass
    print("i am intalengent")
    # lets practies problems
    # find the sum of the first n numbers (using while)
n = 4
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1
    print("toatal sum :",sum)
    # to find the factorial of first n numbers.(using for)
# n = 5
# fact = 1
# i = 1
# while i <=n:
#     fact *=i
#     i += 1
#     print("toal sum: ",foact)
n = 5
fact = 1
for i in range(1,n+1):
    fact *=1
    print("factioreal: ", fact)

