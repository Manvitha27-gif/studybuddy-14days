
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# LLM setup
llm = get_llm()
parser = StrOutputParser()


# Chain 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful educational tutor. Explain topics clearly using simple language and examples."
    ),
    (
        "human",
        "Explain this topic: {topic}. Learning level: {level}."
    )
])

explain_chain = explain_prompt | llm | parser


# Chain 2: Create three revision points
revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a study assistant. Create exactly three short revision points."
    ),
    (
        "human",
        "Topic: {topic}\nExplanation: {explanation}\nGive exactly three numbered revision points."
    )
])

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | revision_prompt
    | llm
    | parser
)



def make_flashcards(topic):
    structured_llm = llm.with_structured_output(FlashcardSet)

    prompt = f"""
    Create exactly FIVE different flashcards about {topic}.

    Return a FlashcardSet containing exactly 5 flashcards.
    Every flashcard must contain:
    - question
    - answer

    Do not return only one flashcard.
    Make all five questions different.
    """

    result = structured_llm.invoke(prompt)

    # Retry if the model returns fewer than 5 cards
    if len(result.flashcards) < 5:
        prompt = f"""
        Generate exactly 5 flashcards about {topic}.
        You MUST include exactly five question-answer pairs.
        Return all five flashcards.
        """

        result = structured_llm.invoke(prompt)

    if len(result.flashcards) < 5:
        raise ValueError(
            f"Expected 5 flashcards, but received {len(result.flashcards)}. Try again."
        )

    result.flashcards = result.flashcards[:5]

    return result

# Chain 4: Generate three quiz questions
def make_quiz(topic):

    structured_llm = llm.with_structured_output(QuizSet)

    result = structured_llm.invoke(
        f"""
        Create exactly three multiple-choice questions
        about {topic}.

        Each question must have:
        - One question
        - Exactly four options
        - One correct answer
        - Correct answer index between 0 and 3

        Use index 0 for the first option,
        1 for the second,
        2 for the third,
        and 3 for the fourth.

        Ensure the correct index matches the actual
        correct answer.
        """
    )

    if len(result.questions) != 3:
        raise ValueError("Quiz must contain exactly 3 questions")

    for question in result.questions:

        if len(question.options) != 4:
            raise ValueError("Each question needs 4 options")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index")

    return result
