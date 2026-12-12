import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm','n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z','A','B','C','D','E']

symbols = ['!', '#', '$', '%', '&', '*', '/','?', '@']

numbers=['1','2','3','4','5','6','7','8','9','0']

print("Welcome to Pypassword generator!")
user_letter=int(input("Please enter ther number of letters you want in password.\n "))
user_symbol=int(input("Please enter ther number of symbols you want in password.\n "))
user_number=int(input("Please enter ther number of numbers you want in password.\n "))


# for letter in range(0,user_letter):
#   random_letter=(random.choice(letters))
# print(random_letter)  

# # random_symbol= print(random.choice(symbols))
# # random_number= print(random.choice(numbers))


#EASY ONE
# password=""

# for char in range(0,user_letter): # or write 1,user_letter+1
#     password+=random.choice(letters)

# for char in range(0,user_symbol): 
#     password+=random.choice(symbols)

# for char in range(0,user_number): 
#     password+=random.choice(numbers)        

# print(password)    


# HARD LEVEL

password_list=[]

for char in range(0,user_letter): 
    password_list.append(random.choice(letters))

for char in range(0,user_symbol): 
    password_list+=random.choice(symbols)  #u can use+= or append

for char in range(0,user_number): 
    password_list+=random.choice(numbers)    

# print(password_list)
random.shuffle(password_list)
# print(password_list)

password=""
for char in password_list:
    password+=char

print("Your password is:",password)    