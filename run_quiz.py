
from studybuddy.chains import make_quiz


def run_quiz():
    topic = input("Enter your quiz topic: ")

    quiz = make_quiz(topic)

    score = 0

    print("\n================================")
    print("       STUDYBUDDY QUIZ")
    print("================================")

    for number, question in enumerate(quiz.questions, start=1):

        print(f"\nQ{number}. {question.question}")

        for index, option in enumerate(question.options):
            print(f"{index}. {option}")

        while True:
            try:
                answer = int(input("\nYour answer (0-3): "))

                if 0 <= answer <= 3:
                    break

                print("Enter a number between 0 and 3.")

            except ValueError:
                print("Please enter a valid number.")

        if answer == question.correct_index:
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
            print(
                "Correct answer:",
                question.options[question.correct_index]
            )

    print("\n================================")
    print("          QUIZ RESULT")
    print("================================")
    print(f"Your score: {score}/{len(quiz.questions)}")

    if score == len(quiz.questions):
        print("Excellent work!")
    elif score >= 2:
        print("Good job!")
    else:
        print("Keep practicing!")

    print("================================")


if __name__ == "__main__":
    run_quiz()
