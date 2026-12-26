
# Day 06 – StudyBuddy Chat with Memory

## Objective

Build a terminal chatbot using LangChain
that remembers previous conversations
using chat history.

## Features

1. Created a terminal chat loop.
2. Added conversation history.
3. Created a friendly StudyBuddy system persona.
4. Used SystemMessage, HumanMessage and AIMessage.
5. Implemented a history trimming function.
6. Preserved the system message while trimming.
7. Kept only the last four conversation messages.

## Files Created

- studybuddy/chat.py
- daily/day06.md

## Challenge 1 – Before Trimming

I told StudyBuddy my name and exam date.

Then I asked unrelated questions and
asked StudyBuddy to recall my details.

Result:
StudyBuddy successfully recalled my
name and exam date.

## Challenge 2 – After Trimming

I used the /trim command.

The system message and last four messages
were preserved.

I repeated the memory questions.

Result:
StudyBuddy could no longer reliably
recall the older information.

## Learning Outcomes

1. Understood how LLM conversation history works.
2. Learned how to maintain chat history.
3. Understood system, human and AI messages.
4. Learned how to trim older messages.
5. Understood why older information can be forgotten.

## Conclusion

Successfully built a terminal-based
StudyBuddy chatbot with conversation
history and memory trimming using LangChain.
