
import random
word_list=["aardvark", "baboon", "camel"]
chosen_word=random.choice(word_list)
print(chosen_word)
emptysting=chosen_word.replace(chosen_word, "_" *len(chosen_word))
print("guess a word please")
lives=6

game_over = False          # Game is still running
correct_Letters = []    # Stores correct guesses

while not game_over:       # Keep playing until game is over
    guess = input("Guess a letter: ").lower()  # Get a lowercase guess
    
    

    if guess in correct_Letters:
        print("You already guessed this letter")
        continue            # Skips the rest of this turn and asks for another guess

    display = ""            # Builds the word shown to player

    for letter in chosen_word:  # Check each letter in the word
        if letter == guess:     # If the guess matches
            display += letter   # Show the letter
            correct_Letters.append(letter)  # Stores the letter so it remembers it
    
        elif letter in correct_Letters:  # If the letter was guessed before
            display += letter            # Show it again

        else:
            display += "_"      # Hide unguessed letters

    print(display)              # Show current word


    if "_" not in display:      # If no letters are hidden
        game_over = True        # End the game
        print("You win")        # Winning message
        
    if guess not in chosen_word:  # If the guessed letter is not in the word
        print(guess +" :not in the word ")
        lives = lives - 1         # Wrong guess = lose one life
        print(lives)  # Show remaining lives
        
        if lives == 0:            # If lives reach 0
            print("You lost")     # Losing message
            break                 # Stop the game