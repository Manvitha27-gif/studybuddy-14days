# Day 05 – AI Flashcards and Quiz Generator

## Objective
Build an AI-powered flashcard and quiz generator using LangChain and Pydantic.

## Features

1. Generate five flashcards for a given topic.
2. Generate three multiple-choice questions.
3. Provide four options for every question.
4. Validate correct answer indexes between 0 and 3.
5. Run an interactive terminal quiz.
6. Calculate and display the final score.

## Files Created / Updated

- studybuddy/schemas.py
- studybuddy/chains.py
- run_quiz.py
- test_day05.py
- daily/day05.md

## Concepts Learned

- Pydantic models
- Structured LLM output
- Data validation
- Multiple-choice questions
- Python loops and conditions
- Interactive terminal applications
- Score calculation

## Testing

- Python syntax validation: Passed
- Schema import test: Passed
- Invalid correct-index validation: Passed (index 4 rejected)
- Flashcard generation test: Initially returned only 1 card instead of 5; retry fix added, final result pending.
- Quiz generation test: Pending
- Terminal quiz execution: Pending

## Outcome

Extended StudyBuddy with AI-powered flashcard and quiz generation. Final testing is pending.