from studybuddy.chains import make_flashcards, make_quiz

topic = "Python"

print("\nGENERATING FLASHCARDS")

cards = make_flashcards(topic)

for number, card in enumerate(cards.flashcards, start=1):
    print(f"\nCard {number}")
    print("Question:", card.question)
    print("Answer:", card.answer)


print("\nGENERATING QUIZ")

quiz = make_quiz(topic)

for number, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {number}:", question.question)
    print("Options:", question.options)
    print("Correct index:", question.correct_index)