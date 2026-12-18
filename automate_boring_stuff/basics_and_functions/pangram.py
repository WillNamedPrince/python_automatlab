
def pangram(sentence):
    sentence = sentence.lower()
    for i in letters:
        if i not in sentence:
            return False
            break
    return True





letters = []
pan = 'a quick brown fox jumps over the lazy dog'
for i in pan:
    if i == ' ':
        pass
    elif i not in letters:
        letters.append(i)



print("""Welcome to Pangram!
A Pangram is a sentence which contains
All the letters of the Alphabet.
Enter a sentence to see if it is a PANGRAM\n\n""")


for i in range(5):
    sentence = input(f'Sentence {i+1}:  ')
    print(pangram(sentence))

    
    
