# lits and tuples this chapter
# lits can store elements of diffeet types(int float string) etc
# multiple data type we will store in list
# string are immutable and list are mutable in python
# immutable means = does not change of string
# mutable mens = it can change of list
marks = [34.5, 23.4, 89.6, 56.7, 11.9]
print(marks)
print(type(marks))
print(marks[2])
print(marks[4])
student = ["mohammad",88 ,"saudi"]
print(student)
student[2] = "dubai"
print(student)
# list slicing similar to string slicing staritn and ending point get a middel terms
student = ["sofian",222 , "rakesh","srinivas", "karthik"]
print(student[-4:-2])
# list mthods 
# list.append() is used to add the element at the end of list
student = ["sofian",222 , "rakesh","srinivas", "karthik",]
student.append("sanjany")
print(student)
#list.sort() is used to keep on ascending  and order we also used in charater of string
student = [2,1,4,2,3]
student.sort()
print(student)
# decending order also same this like only in above list.sort method program same
# list.insert(idex,element) insert are used to idex values we only change the position inserted vlaues into index
student = [2,1,3,8]
student.insert(3, 5)
print(student)
# romove the occurence of element [12345]
student = [1,3,3,4,5]
student.remove(3)
print(student)
# pop also remove element at idx values
student = [1,3,3,4,5]
student.pop(3)
print(student)
# tuple in python
# typle are used to built in data type lets create immutable sequences of vlaues
tuple = (2,3,5,6,7,7,6)
print(tuple[0])
print(tuple[2])
# empty tuple are used only single ,,,  multiple tupel we keep ,,, at last also
tup = (1,2,)
print(tup)
print(type(tup))
tuple = ("sofian","sudha", "sowmysree","rakesh","sanjay")
print(tuple[0:3])
# tuple methods 
# tup.index(el)  first we insert element after  that find index value 
tup = (1,2,3,4,33,)
print(tup.index(3))
# tuple.count(el) count means number of  times values count
tup = (1,2,3,4,33,3,3,3)
print(tup.index(3))

# lets practise problems
# movies = []
# movie1 =input("enter your first movie:")
# movie2 =input("enter your second movie:")
# movie3 = input("enter your third movie:")
 
# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)
# print(movies)
films = []
films.append(input("enter your first film:"))
films.append(input("enter your second film:"))
films.append(input("enter your third film:"))
print(films)
# palindrome list are used to same names revers also similar 
list1 = [1, 2, 3]

copy_list = list1.copy()
copy_list.reverse()

if copy_list == list1:
    print("palindrome")
else:
    print("not palindrome")
#  2nd question
grade = ("c","d","A","A","b", "b", "A")
print(grade.count("A"))
# 3rd question
student = [1, 5, 3, 4, 2, 0]
student.sort()
print(student)

