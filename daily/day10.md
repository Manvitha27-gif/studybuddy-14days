# Day 10 – Chroma Vector Database

## 1. Objective
- Stored document chunks in Chroma.
- Used a persistent database.
- Tested semantic search with five questions.
- Compared k=2 and k=6.
- Compared Similarity Search and MMR.

## 2. Chroma Configuration
- Database: Chroma
- Persistence directory: chroma_db/
- Embedding model: sentence-transformers/all-MiniLM-L6-v2
- Chunk size: 1000
- Chunk overlap: 100

## 3. Five Question Retrieval Results

| No. | Question | Retrieved page | Correct passage? |
|---|---|---|---|
| 1 | [Your question] | [Page] | Yes/No |
| 2 | [Your question] | [Page] | Yes/No |
| 3 | [Your question] | [Page] | Yes/No |
| 4 | [Your question] | [Page] | Yes/No |
| 5 | [Your question] | [Page] | Yes/No |

Correct results: [Actual number]/5.

## 4. k=2 vs k=6

- k=2: [Write your observation]
- k=6: [Write your observation]

Conclusion: [Which gave more useful context and why?]

## 5. Similarity Search vs MMR

- Similarity Search: [Write your observation]
- MMR: [Write your observation]

Conclusion: [Which gave more diverse results?]

## 6. Learning Outcomes

- Learned to store embeddings in Chroma.
- Implemented persistent vector storage.
- Prevented duplicate indexing.
- Retrieved relevant document passages.
- Understood Similarity Search and MMR.

## 7. GitHub

Completed Day 10 of the StudyBuddy 14-Day LangChain Challenge.