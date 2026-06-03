import random

words =["apple","ball","benish","cat","dog","egg","frog"]

secret_word=random.choice(words)

print("Guess the first letter of the word")
print("words===Guess game")

Guess = input("Enter a letter only one letter:").lower()

print("computer guess the word",secret_word) 

if Guess == secret_word[0]:

    print("computer correct guess the word")
    print("computer winner!😄")
else:
    print("computer wrong guess the word 😥")
    print("you are winner😊")


