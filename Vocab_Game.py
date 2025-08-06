from nltk import download
from nltk.data import path
from nltk.corpus import words
from time import sleep
download('words',download_dir='.')
path.append('.')
word_dic=set(words.words())
def word_exist(user_input):
    return user_input.lower() in word_dic or user_input.capitalize() in word_dic 

word_list=[]
run=True
print('How many words do you know?')
sleep(2)
print("Let's find out!")
sleep(2)
print('''Rules are simple: input a word and see if it exists!\nGame will continue until you fail!''')
sleep(2)
print("Let's begin!")
while run:
    user_input=input('Input a word here: ')
    exist=word_exist(user_input)
    sleep(1)
    if exist and user_input not in word_list:
        word_list.append(user_input)
        print('Word exists')
    elif not exist:
        print('Nope. Game over.')
        print(f'Word count: {len(word_list)}')
        run=False
    if len(word_list)==len(word_dic):
        print("That's every word on this list! Incredible!")
        sleep(2)
        print('You know alot of words!')
        sleep(2)
        print(f'Word count: {len(word_list)}')
        run=False
