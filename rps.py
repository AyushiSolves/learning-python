import random

rock='''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

'''

paper='''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

'''

scissors='''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

'''


gesture_image=[rock,paper,scissors]

user_choice=int(input("welcome to Rock, paper and scissors game!Press 0 for rock,1 for paper and 2 for scissors.\n"))
print ("")

computer_choose = random.randint(a=0,b=2)
print("Computer chose:",gesture_image[computer_choose])

print("You chose:",gesture_image[user_choice])

if()