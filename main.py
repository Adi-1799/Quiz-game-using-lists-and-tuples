questions = ("Which planet is known as the Red Planet?: ",
             "What is the capital of Japan?: ",
             "Who invented the telephone?: ",
             "What is the chemical symbol for Gold?: ",
             "Which data structure works on FIFO (First In First Out)?: ")

options = (("A. Earth", "B. Mars", "C. Jupiter", "D. Venus"),
           ("A. Beijing", "B. Seoul", "C. Tokyo", "D. Bangkok"),
           ("A. Thomas Edison", "B. Nikola Tesla", "C. Alexander Graham Bell", "D. Albert Einstein"),
           ("A. Ag", "B. Au", "C. Fe", "D. Pb"),
           ("A. Stack", "B. Queue", "C. Tree", "D. Graph"))

answers = ("B", "C", "C", "B", "B")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("---------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter your guess (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("Correct!")
    else:
        print("Incorrect!")
        print(f"{answers[question_num]} is the correct answer.")
    question_num += 1

print("---------------------------")
print("          RESULTS          ")
print("---------------------------")

print("Answers: ", end="")
for answer in answers:
    print(answer,end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess,end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")