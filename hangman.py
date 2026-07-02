import random

#List of pre-defined words
words=["apple","mango","grapes","berry","papaya"]

#Choosing a random word from the list
word=random.choice(words)

#displaying _ in place of words
display=[]
for letter in word:
    display.append("_")

lives=6

guesses_letters=[]

while lives>0:
    print("\nword:"," ".join(display))
    print("Lives left:",lives)

    guess=input("Enter the letter:-")

    if guess in guesses_letters:
        print("You already guessed that letter")
        continue

    guesses_letters.append(guess)

    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i]==guess:
                display[i]=guess
            
    else:
        lives-=1
        print("Wrong guess!")
    
    #win condition
    if "_" not in display:
        print("\nword:"," ".join(display))
        print("You won! Congratulations")
        break

#Lose condition
if lives==0:
    print("\nYou Lose!")
    print("The word is",word)
        