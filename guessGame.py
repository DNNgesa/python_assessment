guess_count = 0  # Initialize a guess counter
secret_number = 7  # The secret number to guess

while guess_count < 3:  # Loop continues until 3 guesses are made
  guess = int(input("Guess a number between 1 and 10: "))
  guess_count += 1  # Increment guess counter

  if guess == secret_number:
    print("You guessed it!")
    break  # Exit the loop if the guess is correct

# Code after the loop (executes only if the guess wasn't correct in 3 tries)
print("Sorry, you ran out of guesses. The number was", secret_number)