import random

# -------------------------------
# QUIZ GAME
# -------------------------------

# Quiz requirements:
# - 10 questions
# - Multiple choice
# - 1 point for each correct answer
# - Questions are displayed in random order
# - User must enter A, B, C, or D

questions = {
    "What is the capital of India?": {
        "options": {
            "A": "Mumbai",
            "B": "New Delhi",
            "C": "Kolkata",
            "D": "Chennai"
        },
        "answer": "B"
    },

    "Which programming language is known for its simplicity and readability?": {
        "options": {
            "A": "Python",
            "B": "Assembly",
            "C": "Machine Code",
            "D": "Binary"
        },
        "answer": "A"
    },

    "How many continents are there in the world?": {
        "options": {
            "A": "5",
            "B": "6",
            "C": "7",
            "D": "8"
        },
        "answer": "C"
    },

    "Which planet is known as the Red Planet?": {
        "options": {
            "A": "Venus",
            "B": "Mars",
            "C": "Jupiter",
            "D": "Mercury"
        },
        "answer": "B"
    },

    "What is 12 × 8?": {
        "options": {
            "A": "86",
            "B": "96",
            "C": "108",
            "D": "112"
        },
        "answer": "B"
    },

    "Which keyword is used to define a function in Python?": {
        "options": {
            "A": "function",
            "B": "define",
            "C": "def",
            "D": "fun"
        },
        "answer": "C"
    },

    "Which data type stores key-value pairs in Python?": {
        "options": {
            "A": "List",
            "B": "Tuple",
            "C": "Set",
            "D": "Dictionary"
        },
        "answer": "D"
    },

    "Which symbol is used for comments in Python?": {
        "options": {
            "A": "//",
            "B": "#",
            "C": "/*",
            "D": "--"
        },
        "answer": "B"
    },

    "What does CPU stand for?": {
        "options": {
            "A": "Central Processing Unit",
            "B": "Computer Personal Unit",
            "C": "Central Program Utility",
            "D": "Computer Processing User"
        },
        "answer": "A"
    },

    "Which module is used to generate random numbers in Python?": {
        "options": {
            "A": "math",
            "B": "random",
            "C": "numbers",
            "D": "generate"
        },
        "answer": "B"
    }
}


# Function to display the welcome message
def show_welcome():
    print("=" * 50)
    print("        WELCOME TO THE PYTHON QUIZ GAME")
    print("=" * 50)
    print("Rules:")
    print("1. There are 10 questions.")
    print("2. Each correct answer gives you 1 point.")
    print("3. Enter A, B, C, or D.")
    print("4. Your final score will be displayed at the end.")
    print("=" * 50)


# Function to ask a question
def ask_question(question, question_data):
    print("\n" + question)

    # Display the options
    for letter, option in question_data["options"].items():
        print(f"{letter}. {option}")

    # Get user input
    while True:
        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        if user_answer in ["A", "B", "C", "D"]:
            break
        else:
            print("Invalid input. Please enter A, B, C, or D.")

    # Check the answer
    if user_answer == question_data["answer"]:
        print("Correct!")
        return 1
    else:
        correct_answer = question_data["answer"]
        correct_option = question_data["options"][correct_answer]

        print(f"Wrong! The correct answer is {correct_answer}. {correct_option}")
        return 0


# Function to calculate the final score
def calculate_score(score, total_questions):
    percentage = (score / total_questions) * 100
    return percentage


# Function to display the final result
def show_result(score, total_questions):
    percentage = calculate_score(score, total_questions)

    print("\n" + "=" * 50)
    print("                 QUIZ COMPLETE")
    print("=" * 50)

    print(f"Correct answers : {score}")
    print(f"Wrong answers   : {total_questions - score}")
    print(f"Final score     : {score}/{total_questions}")
    print(f"Percentage      : {percentage:.2f}%")

    # Conditional statements for performance
    if percentage == 100:
        print("Excellent! You got every question correct!")
    elif percentage >= 80:
        print("Great job! You have a very good score!")
    elif percentage >= 60:
        print("Good effort! Keep practicing.")
    elif percentage >= 40:
        print("You can do better. Keep learning!")
    else:
        print("Keep practicing and try again!")

    print("=" * 50)


# -------------------------------
# MAIN PROGRAM
# -------------------------------

def main():
    show_welcome()

    score = 0

    # Get all question names
    question_list = list(questions.keys())

    # Randomize the question order
    random.shuffle(question_list)

    # Loop through all questions
    for question in question_list:
        score += ask_question(question, questions[question])

    # Calculate and display final score
    show_result(score, len(question_list))


# Start the game
if __name__ == "__main__":
    main()