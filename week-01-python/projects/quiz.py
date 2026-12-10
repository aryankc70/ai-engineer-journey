"""
Store 5 questions as a list of dicts, 
each with a question, a list of options and the answer. 
Write ask_question(q) that returns True or False, plus a play() 
function that keeps score, shuffles the questions (import random) 
and gives a grade at the end (A/B/C by score). 
Let the player choose to play again.
"""

import random

# 1. Store 5 questions in a list of dictionaries

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. London", "B. Paris", "C. Rome", "D. Madrid"],
        "answer": "B"
    },
    {
        "question": "Which language is used for Machine Learning?",
        "options": ["A. HTML", "B. CSS", "C. Python", "D. XML"],
        "answer": "C"
    },
    {
        "question": "What is 5 * 6?",
        "options": ["A. 11", "B. 25", "C. 30", "D. 35"],
        "answer": "C"
    },
    {
        "question": "Which data structure stores key-value pairs in Python?",
        "options": ["A. List", "B. Tuple", "C. Set", "D. Dictionary"],
        "answer": "D"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B"
    }
]


# 2. Ask one question
def ask_question(q):

    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    while True:
        user_answer = input("Your answer (A/B/C/D): ").upper()

        if user_answer in ["A", "B", "C", "D"]:
            break
        else:
            print("Invalid choice! Enter A, B, C, or D.")

    if user_answer == q["answer"]:
        print("Correct answer!")
        return True
    else:
        print(f"Wrong answer! Correct answer: {q['answer']}")
        return False


# 3. Play the quiz
def play():

    score = 0

    random.shuffle(questions)

    print("\n========== PYTHON QUIZ ==========")

    for q in questions:

        result = ask_question(q)

        if result == True:
            score += 1

    # Calculate grade
    print("\n========== QUIZ RESULTS ==========")

    print(f"Your score: {score}/{len(questions)}")

    if score >= 4:
        grade = "A"
    elif score >= 3:
        grade = "B"
    else:
        grade = "C"

    print(f"Your grade: {grade}")

    print("=================================")


# 4. Main program: Play again option
while True:

    play_again = input("\nDo you want to play? (yes/no): ").lower()

    if play_again == "yes":
        play()

    elif play_again == "no":
        print("Thanks for playing!")
        break

    else:
        print("Please enter yes or no.")
