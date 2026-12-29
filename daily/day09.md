
# Day 09 – Document Chunking and Embeddings

## Objective

Understand document chunking, embeddings and cosine similarity.

## 1. Document Chunking

Experimented with three chunk sizes.

| Chunk Size | Number of Chunks |
|---|---|
| 300 | [Enter actual count] |
| 1000 | [Enter actual count] |
| 2000 | [Enter actual count] |

### Observations

- 300: [Write your observation]
- 1000: [Write your observation]
- 2000: [Write your observation]

### Sentence Splitting

[Explain whether any chunks cut sentences in half.]

## 2. Embeddings

Used the model:

sentence-transformers/all-MiniLM-L6-v2

Embedded six sentences:
- Three related to Data Science.
- Three unrelated to Data Science.

## 3. Cosine Similarity

Calculated cosine similarity for all 15 sentence pairs.

### Observations

- Related sentences generally showed higher similarity.
- Unrelated sentences generally showed lower similarity.
- Some unexpected similarity scores were observed.

### Surprising Pair

[Enter the two sentences and their actual similarity score.]

## 4. Project Implementation

Created studybuddy/kb.py.

Functions:
1. split_docs(docs)
2. get_embeddings()

## 5. Selected Chunk Size

Selected chunk size: 1000 characters.

Reason:

1000 provides a balance between retaining useful context
and keeping chunks focused. It is a reasonable starting
point for the StudyBuddy knowledge base.

## 6. Learning Outcome

Learned how to split documents, generate sentence embeddings
and compare semantic similarity using cosine similarity.
These concepts are important for building RAG applications.
