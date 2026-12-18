import random

def get_word_hint(secret_word, guess_word):
    secret = list(secret_word)
    guess = list(guess_word)
    hint =[]
    for i in range(5):
        if  guess[i] == secret[i]:
            hint.append('O')
        elif guess[i] in secret:
            hint.append('o')
        else:
            hint.append('x')
    return ''.join(hint)

words = ['mitts', 'float', 'brick', 'liked',
         'dwarf', 'comma', 'gnash', 'rooms',
         'unite', 'bears', 'spool', 'armor',
         'crush', 'flesh', 'brick', 'tramp']



for i in range(5):
    print('''\n-------------------------------------------
Guess the secret five-letter word:
O = right letter and position
o = letter in word but wrong position
x = letter not in word
-------------------------------------------\n\n''')
    secret_word = random.choice(words)
    for i in range(6):
        guess_word = input().lower()
        if len(guess_word) != 5:
            print('Enter only 5-letter words')
            continue
        else:
            a = get_word_hint(secret_word,guess_word)
            print(a,"\n")
            if a == 'OOOOO':
                print(f'Correct! The secret word was {secret_word.upper()}')
                break
    else:
        print(f"Out of guesses. The secret word was {secret_word.upper()}")

                
                
        
                
        
