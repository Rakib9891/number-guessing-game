import random, time, json, os
SCORE_FILE = "high_score.json"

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

def hint(number):

    l = 1
    for r in range(1, 101, 9):
        if l <= number <= r:
            print(f"The number is between {l} to {r}")
            return
        l = r

def load_highscore():
    if not os.path.exists(SCORE_FILE):
        with open(SCORE_FILE,'w') as file:
            json.dump({"Easy": 0, "Medium": 0, "Hard": 0}, file)

    with open(SCORE_FILE, 'r') as f:
        return json.load(f)
    
def save_highscore(count):
    with open(SCORE_FILE, 'w') as f:
        json.dump(count, f, indent=4)


def guessingNumber():
    # welcome message
    welcomeText()

    # difficulty option
    option = [('Easy', 10), ('Medium', 5), ('Hard', 3)]

    difficultyChoice()

    # player choose difficulty here ...
    choice = input("Enter your choice: ")
    
    while not choice.isdigit() or choice < "1" or choice > "3":
        print()
        print("Invalid choice. Choice between 1-3")
        choice = input("Enter your choice: ")

    c = int(choice)
    max_attempts = option[c-1][1]
    level = option[c-1][0]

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
                hint(number)
        else:
            print("input should be a number")
        guess = input("Enter your guess: ")

    end = time.time()
    time_taken = end - start


    # result message ...
    attempts_used = option[c-1][1] - max_attempts
    data = load_highscore()
    if max_attempts:
        print()
        print(f"Congratulations! You guessed the correct number in {attempts_used} attempts and {time_taken:.2f} seconds")
        
        if data[level] == 0 or attempts_used < data[level]:
            data[level] = attempts_used
        
        save_highscore(data)
    else:
        print(f"run out of chances | the number was {number}")
    print()
    best = data[level] if data[level] != 0 else "No record yet"
    print(f"Game over | high-score: {best} | level: {level}")
    print()


    
while True:
    # game start here ...
    guessingNumber()
    # player choose keep playing or quit
    keepPlaying = input("Do you wanna play again? (y/n): ")
    if keepPlaying.lower() not in ['y', 'yes']:
        print('quiting ...')
        break
        
    

