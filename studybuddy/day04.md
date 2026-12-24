
# Day 04 – Building Chains in LangChain

## Objective

Build two LangChain workflows:
1. explain_chain
2. study_chain

## Concepts Learned

- ChatPromptTemplate
- StrOutputParser
- RunnablePassthrough
- LangChain Expression Language (LCEL)
- Sequential workflows
- Batch processing using .batch()

## Chain 1 – Explain Chain

The explain_chain explains a selected topic according
to the user's learning level.

Input:
- Topic
- Learning level (school, college or professional)

Output:
- A clear explanation of the selected topic.

## Chain 2 – Study Chain

The study_chain is a two-step workflow.

Step 1: Explain the selected topic.
Step 2: Convert the explanation into three revision points.

## Topics Tested

1. Python Lists
2. Machine Learning
3. SQL Joins

## Batch Processing

Used .batch() to process all three topics.

## Workflow Diagram

User Input
    |
    v
Explain Chain
    |
    v
Generated Explanation
    |
    v
Revision Prompt
    |
    v
Three Revision Points

## Workflow vs Agent

A workflow follows predefined steps, whereas an agent
makes decisions about which actions or tools to use.

## Learning Outcome

Learned how to build reusable LangChain chains,
connect multiple prompts and process multiple topics
using batch execution.
