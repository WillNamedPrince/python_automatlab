import re

hashtag = re.compile(r'#\w+')

sentence = input("Enter a caption with hashtags:  ")
for i in hashtag.findall(sentence):
    print(i)
    
