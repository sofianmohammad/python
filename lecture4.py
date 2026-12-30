# Dictionaries in python
# dictionaries are used to store data values in key:vlues pairs
# they are unordered,mutable(changeable)and don't allow duplicate keys
# example 
info = {
    "key" : "value",
    "name": "sofian",
    "learing": "coding"
}
print(info)
# down program showing that /name changes/ process
dict = {
    "name" : "sofian",
    "topics": "structure",
    "age" : 21,
}
dict["name"] = "sudha"
print(dict)
# dictiornary empty process
null_dict = {}
null_dict["name"] = "i am strong"
print(null_dict)
# nested dictornary prcess
# student = {
#     "name" : "sofian",
#     "subject":{
#     "phy" : 90,
#     "math": 95,
#     "pyth": 60,
#     }
# }
# print(student["subject"]["math"])
# dictonary methods 
# mydict.keys() is used to return all keys
student = {
    "name": "sofian",
    "subject": {
        "phy": 90,
        "math": 95,
        "pyth": 60,
    }
}
# print(len(list(student.keys())))

# mydict//.values// is used to return all  values
# print(list(student.values()))

# mydict.items() is used to return both /key and vlaues/ with pairs as tuples
# print(student.items())/////////////

# mydict.get("key") retrun the key according to value explain the method 
# i canot undersatnd

# mydict.update(newdict) is used to specified items to the dictionar
# student.update({"city" : "hyderabad"}) student.update({"city": "hyderabad"})//

# set in python set is collection of unordered items.each element in the set must be unique and immutable
collection = {"hello", "sets",1, 2, 4, 5}
print(collection)
print(len(collection))
# set methods 
# /set.add(el)/ is used to adds an element  and /set.remove(el)/ remove element
# set.clear/ set.pop /
collection = set()
collection.add(1)
# collection.remove(2)
collection.add(3)
collection.clear()
collection = ["hellow","aman", "trigun", "debjani", "naresh"]
print(collection.pop())
print(collection.pop())
print(len(collection))
# set methods with union and interaction process
# set union(set2) it is used combines both set values and return values
set1 ={1,2,3,4,5}
set2 ={6,7,8,1}
print(set1.union(set2))
# set.intersection(set2) is used to combines common values and return new
set1 = {1,1,2,4,3,4}
set2 = {2,5,6,3,1}
print(set1.intersection(set2))
# lets practies problems 1st question
dict = {
    "table": ["a piece of furniture","list of facts and figures"],
    "cat"  : "a small animals",
}
print(dict)
# second quesitons
collection = {"python","java", "c++", "javascript", "c","python","python","c++"}
print(len(collection))
 
#  third quesitons
marks = {}
a =  int(input("enter phy : "))
marks.update({"phy" : a})

a =  int(input("enter chem : "))
marks.update({"chem" : a})

a =  int(input("enter math : "))
marks.update({"math" : a})

print(marks)

# 3rd qustion
values = {
    ("float", 9.0),
    ("int", 9),
    }

print(values)






