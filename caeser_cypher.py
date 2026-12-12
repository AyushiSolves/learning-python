alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

direction=input("Type 'encode' to encrypt , type 'decode' to decrypt:\n").lower()
text=input("Type your message:\n").upper()
shift=int(input("Enter the shift number:\n"))

def encode():
    letter_list=[]    
    for letter in text:
            letter_list+=letter

    # print(letter_list)

    encoded_list=[]
    for letter in letter_list:
        if letter in alphabet:                   #for and if together like this checks for common element in both lists
            new_index=(alphabet.index(letter)+shift) % len(alphabet)  #25th index ke baad revise ho jaega from index 0
            encoded_list+=alphabet[new_index]
    # print(encoded_list)         

    encoded_word=""
    for letter in encoded_list:
        encoded_word+=letter
    print("Your encoded word is:",encoded_word)      

def decode():
    letter_list=[]    
    for letter in text:
            letter_list+=letter   

    decoded_list=[]
    for letter in letter_list:
        if letter in alphabet:                   #for and if together like this checks for common element in both lists
            new_index=(alphabet.index(letter)-shift) % len(alphabet)  #25th index ke baad revise ho jaega from index 0
            decoded_list+=alphabet[new_index]

    decoded_word=""
    for letter in decoded_list:
        decoded_word+=letter
    print("Your decoded word is:",decoded_word)      



def to_do():
 if direction=="encode":
     encode() 
 else:
     decode()

to_do()     
