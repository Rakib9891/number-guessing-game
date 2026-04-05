import random, time
high_score = 0
score = 0

def welcomeText():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("You have some chances according to difficulty level to guess the correct number.")
    print()

def difficultyChoice():
    print("Please select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")
    print()

def hint(number, guess):
    guess = int(guess)
    ask = input("Do you need a hint? (y/n): ")
    if ask == 'y':
        l = 1
        for r in range(1, 101, 9):
            if l <= number <= r:
                if guess > l:
                    l = guess
                print(f"The number is between {l} to {r}")
                return
            l = r
    

def guessingNumber(high_score, score):
    # welcome message
    welcomeText()

    # difficulty option
    option = [('Easy', 10), ('Medium', 5), ('Hard', 3)]

    difficultyChoice()

    # player choose difficulty here ...
    choice = input("Enter your choice: ")
    c = int(choice)
    while c < 1 or c > 3:
        print()
        print("Invalid choice. Choice between 1-3")
        choice = input("Enter your choice: ")
        c = int(choice)

    max_attempts = option[c-1][1]

    print(f"Great! You have selected the {option[c-1][0]} difficulty level.")


    # try to guess the number ...
    number = random.randint(1, 100)
    start = time.time()
    guess = input("Enter your guess: ")

    while max_attempts > 0 and str(number) != guess:

        if guess.isdigit():
            max_attempts -= 1
            if not max_attempts: break
            print()
            print(f"{max_attempts} attempts remaining!")

            if int(guess) < number:
                print(f"Incorrect! The number is greater than {guess}.")
            else:
                print(f"Incorrect! The number is less than {guess}.")

            if max_attempts <= (option[c-1][1] // 2) + 1:
                hint(number, guess)
        else:
            print("input should be a number")
        guess = input("Enter your guess: ")

    end = time.time()
    time_taken = end - start


    # result message ...
    if max_attempts:
        print()
        print(f"Congratulations! You guessed the correct number in {option[c-1][1]-max_attempts} max_attempts and {time_taken:.2f} seconds")
        score += 1
        high_score = max(high_score, score)
    else:
        print(f"run out of chances | the number was {number}")
    print()
    print(f"Game over | your-score: {score} high-score: {high_score}")
    print()
    
while True:
    # game start here ...
    guessingNumber(high_score, score)
    # player choose keep playing or quit
    keepPlaying = input("Do you wanna play again? (y/n): ")
    if keepPlaying.lower() not in ['y', 'yes']:
        print('quiting ...')
        break
        
    

