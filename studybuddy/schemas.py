from pydantic import BaseModel, Field, field_validator


class Flashcard(BaseModel):
    question: str
    answer: str


class FlashcardSet(BaseModel):
    flashcards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(
        description="Exactly four answer options"
    )
    correct_index: int = Field(
        description="Index of correct option, from 0 to 3"
    )

    @field_validator("options")
    @classmethod
    def validate_options(cls, value):
        if len(value) != 4:
            raise ValueError("Exactly four options are required")
        return value

    @field_validator("correct_index")
    @classmethod
    def validate_correct_index(cls, value):
        if not 0 <= value <= 3:
            raise ValueError("Correct index must be between 0 and 3")
        return value


class QuizSet(BaseModel):
    questions: list[QuizQuestion]