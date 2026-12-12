import random
words=["jazz","chrome","tamarind","drama","firefox"]

hangman = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========''']


selected_word=random.choice(words)
print(selected_word)

word_length=len(selected_word)
placeholder=""
for position in range(word_length):
    placeholder+="_"
print(placeholder)


lives=6

game_over=False
correct_letters=[]

while not game_over:
    guess=input("Guess a leter:\n").lower()
    display=""

    for letter in selected_word:
        if letter == guess:
            display+=letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display+=letter    
        else:
            display+="_"
    print(display)    

    if guess not in selected_word:
        lives-=1
        if lives ==0:
            print("You lose.")        

    if "_" not in display:
         game_over=True
         print("You won.")   

    print(hangman[lives])   