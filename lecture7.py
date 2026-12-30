# file input and output  in python 
# python can be used to perform orperation on a file.(read and write data)
# types of files 1 text file 2 binary files
# first wrtie a filename then before written the code insde that first write open() inside of filename with read or write then call with variable
 
# with open("dom.txt", "r") as f:
#     data = f.read()
#     print(data)

# reading a file f.read() read entire file /// f.readline() reads one line at a time ///
# f = open ("dom.text", "r")
# data = f.readline()
# print(data)
# f.close
# writeing to a file
# f.write("this is a new line") overwrites  the entier file
# f = open("dmo.text", "a")
# # f.write("this is a new line") add to the file
# f = open("demo.text","r+")
# f.write("abc")
# f.close()
# with syntax
# with open("demo.text","r")as f:
#     data = f.read()
#     print(data)
# with open("demo.text","w")as f:
#     data = f.write("new data")
#     print(data)  
# deleting a file using os module 
# module(like a code library)is a file written by another programmer that generally has a functions we can use.
# import os
# os.remove("demo")
# proacties qs probllem sobing/
# 1s
# with open("practice.text","w")as f:
#     f.write("hi every one new pyhton skill learing\n")
#     f.write("using python.\n like programming in pyton.")
# 2qs
# with open("practice.text", "r") as f:
#     data = f.read()

# new_data = data.replace("pthon", "java")

# print(new_data)

# with open("practice.text", "w") as f:
#     f.write(new_data)
# 3rd qs
def check_for_word():
    word = "learning"

    with open("practice.text", "r") as f:
        data = f.read()

        if data.find(word) != -1:
            print("Found")
        else:
            print("Not found")


check_for_word()
def check_for_line():
    word = "learning"
    with open("practice.text", "r") as f:

    
