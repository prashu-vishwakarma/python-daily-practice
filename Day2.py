#Data Structure in Python

#List , Tuple, Dictonary, Sets

#List [] in ordered value changed or duplicate allow
# fruits = ["Apple", "Banana", "Graphs"]

# print(fruits[1])
# print(fruits)

# fruits[1] = "Mango"
# fruits.append("Orange")

# print(fruits)
# print(len(fruits))

#Tuple () value unchanged but allow duplicate value

# cars = ("eon", "alto", "swift")

# print(cars)
# print(cars[2])
# print(len(cars))

#Dictionary its a data store in the form of key value pair and its a unique key but repate value {key : value}

# students = {
#     "name" : "prashu",
#     "age"  : 22,
#     "weight" : 44,
#     }

# print(students["name"])
# print(students["age"])


# Sets it is unordered not allow duplicate value not key value pair {} west for unique 
# colors = {"red", "green", "blue", "green", "yellow", "black"}

# # print(colors)
# colors.add("white") # add element end
# colors.remove("green") #remove
# colors.update(["brown", "pink"]) #add muliple value
# print(colors) #accessing


# Data types and Variable 
# Variable = its a container to store data value no need to declare data types in python

# name = "alice"
# age = 18
# height = 4.3
# male = True

# print(type(name))

# #Assign same value to muliple variable 
# x = y = z = 100
# print(x,y,z)

# #Assign diff value in one line
# name, age, city = "alice", 12, "delhi"
# print(name, age, city)

# #Type conversion
# a = 10
# print(type(a))

# a = str('100')
# print(type(a))

# result = None
# print(type(result))

# q = 3 + 2j

# print(type(q))

#- Operator Find the sum of 3 digit number in python

# number = int(input("Enter the # digit number:")) #345

# a = number%10 #moduls
 
# number = number//10 #integer division

# b = number%10

# number = number//10

# c = number%10

# print(a + b + c)

# -- if else in python

# email = input('Enter your email')
# passwords = input('Enter your passwords')

# if email == "prashu@gmail.com" and passwords == "1234":
#     print("Welcome")
# else:
#     print("invalid")


# Modules in python keywords, maths, randam, datetime

# import math
# print(math.sqrt(155))
# print(math.floor(4.5))

# import keyword
# print(keyword.kwlist)

# import random
# print(random.randint(1, 100))

# import datetime
# print(datetime.datetime.now())

# loop for while

# number = 1
# while number<= 5:
#     print(number)
#     number += 1

# basic exmaple of loop 

# n = 1
# while n < 11:
#     print(n)
#     n +=1

for i in range(1,10):
    print(i)