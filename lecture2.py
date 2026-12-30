# string  chapter 
# concutenation mens join togeter 
str1 = "mohammed"
str2 = "sofian"
final_str = str1 + " " + str2
print(len(final_str))
# lenght of string  mens how many character in string prapse is called length
name = str("mohammed")
print(len(name))
# index means position of charcter in string
# print(name[0])
str = "mohammed_ali"
print(str[9])
# slicing is used  to get a part of string at staring and
#  ending index is used to get a part of string atcually it used only middle of terms
str = "mohammed ali"
print(str[0:8])
# slicing is used to negative index means from last to first index
str = "strabarry"
print(str[-3:-1])
# string function in python str.endwith() is used to check the ending of part charter
str = "apna college"
print(str.endswith("ege"))
# string captalize() is used to convert first letter  into capital letter
str = "master python"
print(str.capitalize())
# replace() is used to replace the part of string with new string
str = "mohammed sofian"
print(str.replace("s", "a")) 
# str.find() is used to find the index of string 
str =  "i am intalegent boy"
print(str.find("y"))
# count() is used to count the number of charcter in string
str = "i am intalegent and most excellent programmer"
print(str.count("l"))


# lets pratcies problems write a input user first name and print its length
first_name = input("enter your first name: ")
print(len(first_name))
# write to find the occurrence of '$' in a string.
string = "how many $ are there in this string: $100$200$300"
print(string.count("$"))
# conditional statmets if statemnts is used  to check the condition is true or false
#  if it is true  execute
# age = 35
# if(age >= 18):
# print("you are elgible for voting")
# print("you are drive license")
# elif is used to check the second condition if first condition is false
num = 5

if (num > 2):
    print("greater than 2")
elif (num > 3):
    print("greater than 3")
    # else is used to check the conditio if all the codition is false then execute the else statement
light = "yellow"

if light == "green":
    print("go")
elif light == "yellow":
    print("wait")
elif light == "red":
    print("stop")
else:
    print("end of color")
    # conditional statements we are useing if else
marks=int(input("enter student marks :"))
if(marks >= 90):
   grade = "A"
elif(marks >= 80 and marks < 90):
    grade = "b"
elif(marks >=70 and marks < 80):
    grade = "c"
else:
    grade = "d"
print("grade of the student ->",grade)
# nested if else is used to check the condition inside the condition
# age = 18
# if(age >= 35):
#      if(age >= 45):
#         print("you are elgible for voting")
#       else:
#         print("you are not elgible for voting")
#       else:
#         print("you are not elgible for voting")
# let practies problem write a program to check the number is odd or even number
number = int(input("enter a number: "))
if(number %2 ==0):
    print("even number")
else:
    print("odd number")
 

    # write to find the greates of 3 numbers entered by the user
    num1 = int(input("enter first number: "))
    num2 = int(input("enter second number: "))
    num3 = int(input("enter third number: "))
    if(num1>num2 and num1>num3):
        print("greatest number is:",num1)
    elif(num2>num1 and num2>num3):
        print("greatest number is:",num2)
    else:
        print("greatest number is:",num3)
        # check if a number is multiple of 7 or not
        number = int(input("enter a number: "))
        if(number % 7 == 0):
            print("the number is a multiple of 7")
        else:
            print("the number is not a multiple of 7,")
