
print("================================")
print("       WELCOME TO QUIZ GAME")
print("================================")

player_name = input("Enter your name: ").strip()

while not player_name:
    print("Name cannot be empty.")
    player_name = input("Please enter your name: ").strip()

score = 0

print("\nHello", player_name + "!")
print("Answer the following 3 questions.\n")

answer1 = input("1. What is the capital of Sri Lanka? ").strip()

if answer1.lower() == "sri jayawardenepura kotte":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect! The correct answer is Sri Jayawardenepura Kotte.")

answer2 = input("\n2. How many days are there in a week? ").strip()

if answer2 == "7":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect! The correct answer is 7.")

answer3 = input("\n3. Which programming language are we using? ").strip()

if answer3.lower() == "python":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect! The correct answer is Python.")

print("\n================================")
print("          QUIZ RESULTS")
print("================================")

print("Player Name:", player_name)
print("Final Score:", score, "/ 3")

if score == 3:
    print("Excellent! You got all answers correct!")
elif score == 2:
    print("Good job! You performed very well!")
elif score == 1:
    print("Nice try! Keep practising!")
else:
    print("Don't give up! Try again and improve your score!")

print("================================")
print("       THANK YOU FOR PLAYING")
print("================================")
