
from studybuddy.chains import explain_chain, study_chain
topics = [
    {"topic": "Machine Learning", "level": "college"},
    {"topic": "Data Science", "level": "college"},
    {"topic": "Python Programming", "level": "college"}
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print("\nTopic:", topic["topic"])
    print(result)


# Three Data Science topics
topics = [
    {
        "topic": "Python Lists",
        "level": "college"
    },
    {
        "topic": "Machine Learning",
        "level": "college"
    },
    {
        "topic": "SQL Joins",
        "level": "college"
    }
]


# ----------------------------------
# TEST 1: EXPLAIN CHAIN
# ----------------------------------

print("\n========== EXPLAIN CHAIN ==========\n")

explanations = explain_chain.batch(topics)

for topic, explanation in zip(topics, explanations):
    print("\nTopic:", topic["topic"])
    print("Explanation:", explanation)


# ----------------------------------
# TEST 2: STUDY CHAIN
# ----------------------------------

print("\n========== STUDY CHAIN ==========\n")

revision_results = study_chain.batch(topics)

for topic, result in zip(topics, revision_results):
    print("\nTopic:", topic["topic"])
    print("Revision Points:")
    print(result)
