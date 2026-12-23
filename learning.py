import random
# friends=["x","y","z","a"]

#option 1
# print(random.choice(friends))

#option 2
# ran_index=random.randint(0,3)
# print(friends[ran_index])

# # to find no. of items in list
# print(len(friends))

# print(friends[3])
# print(friends[len(friends)-1]) #used to print last item in list

# fruits=["apple","banana","guava"]
# vegetables=["gobhi","aaloo","tamatar"]

# full_stack=(fruits,vegetables)
# #combining two lists

# # print(full_stack)
# print(full_stack[0][2])  #0 means first element of full_stack..then further 2 means third element of that list
# print(full_stack[1][1]) #prints aaloo

#for loop

# fruits=["Apple","Mango","Banana","Strawberry"]

# for fruit in fruits:
#     print(fruit)
#     print(fruit+" pie")
#     print(fruits)

# games=["foot","basket","cricket"]
# for game in games:
#     print(game)
#     print(game+"ball")

# students_score=[12,23,24,25,34,56,45,87,64,95,39,80,76]
# # print(max(students_score))
# # print(sum(students_score))

# sum=0
# for score in students_score:
#     sum+=score
#     print("the sum is,:",sum) #the for loop works every single time for each task

#way 2 for max score

# max_score=0

# for score in students_score:
#     if score > max_score:
#         max_score=score    #jis value ko update krna hota h use left side likhte hai

# print(max_score)            

# for number in range(1,12,2): # 12 is not included and 2 tells teh step size
#     print(number)

# printing sum from 1 to 100..100 included

# sum=0
# for number in range(1,101,1):
#     sum+=number
#     # if number==100:
#     #print("The total sum is:",sum)

# #or we can take use of intendation and directlty print sum without running loop of printing sum again and again..like below
# print(sum)    

#DAY 6
#functions

# def my_function():
#     print("hello")
#     print("my name is name") #functions bundle ups all those instruction that need to be performed in order at the same time

# my_function()    

#karel the robot in raeborg's world

#while loops

# while something_is_true:

# eg.
# number_of_hurdles=6
# while number_of_hurdles>0:
#     jump()
#     number_of_hurdles-=1
#     print(number_of_hurdles)

#------------DAY 8------------------------------

#using function without parameter

# 'def greet():
#     print("Hello Ayushi")
#     print("How are you Ayushi?")
# greet()    

#functions which allows inputs

# def greet_with_name(name):
#     # print(f"Hello {name}")          # with f string
#     # print(f"How are you {name}?") 

#     print("Hello",name)         
#     print("How are you", name,"?")    #without f string

# greet_with_name("Ayushi")   #here name is parameter and Ayushi is argument..it is like name=Ayushi..name variable stores Ayushi

#functions with more than 1 input

# def greet(name,age):
#     print("Hello, this is ",name,".")
#     print("My age is",age)

# # greet("Ayushi",21)
# greet(name="Ayushi",age=21)    

# a = 10
# b = 5

# print(a > b) #prints true

#from 68

# programming_dictionary={
#     "hii":"xdfcgvhjk",
#     "hello":"xcvbn"
# }

# # print(programming_dictionary["hello"])
# programming_dictionary["mee"]="i am fantastic"
# print(programming_dictionary)

# # programming_dictionary={}       #this emptied all the dictionary content
# # print(programming_dictionary)



# # empty_dictionary={}   #to create empty dictionary or empty and existing one 
# # empty_dictionary[]   # to fill in that empty dictionary
# programming_dictionary["hii"]="this is how we greet"   #updated the existing value
# print(programming_dictionary)

# for key in programming_dictionary:
#     print (key)
#     print(programming_dictionary[key])

# travel_log= {
#     "India":{
#         "cities_visited":["kanpur","indore","bhopal"],
#         "total_visitors":12
#         } , 
#     "China":{
#         "visitor_name":["Riya","Alia"]
#     }
# }

# print(travel_log["India"]["cities_visited"][1])


# nested_list=["a","b",["c","d"]]

# print(nested_list[2][1])

#89 global scope

# enemies=1

# def game():
#     global enemies      #need to do this to acess above globally described enemies=1
#     enemies+=1
#     print(f"enemies are:{enemies}")

# game()

