# Day 08 – Document Loaders and Summarization

## Objective
Learn how to load PDF, text and web documents using LangChain and summarize them using Stuff and Map-Reduce methods.

## Document Loaders
1. PyPDFLoader – Loads PDF documents.
2. TextLoader – Loads text files.
3. WebBaseLoader – Loads web pages.

## Project Features
- Load all PDF files from data/.
- Load all text files from data/.
- Display document counts and metadata.
- Summarize web pages using Stuff.
- Summarize PDF documents using Map-Reduce.
- Add Summarise my notes button to Streamlit.

## Stuff vs Map-Reduce

| Comparison | Stuff | Map-Reduce |
|---|---|---|
| Process | Combines all documents | Summarizes chunks separately |
| LLM calls | Usually one | Multiple |
| Speed | Usually faster for small inputs | Usually slower |
| Large documents | Context limitations | Better suited |

## My Experiment

PDF document: [Your PDF filename]

Website: Python Official Tutorial

PDF document count: [Your result]

Web document count: [Your result]

Text document count: [Your result]

Stuff summary: [Paste a short part of your actual summary]

Map-Reduce summary: [Paste a short part of your actual summary]

## Comparison

More complete summary: [Write your observation]

Faster method: [Write your observation]

Reason: Stuff processes the content together, while Map-Reduce processes smaller chunks and combines their summaries.

## Conclusion
Successfully implemented document loading and summarization in StudyBuddy using LangChain. Integrated a summarization feature into the Streamlit application.