

from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

question = "What is Machine Learning?"

personalities = {
    "Patient Teacher": "Explain everything slowly using simple English and beginner examples.",

    "Strict Examiner": "Explain formally with definitions and important exam points.",

    "Cricket Friend": "Explain everything using funny cricket examples."
}

# Test three personalities
for name, prompt in personalities.items():

    print("\n==============================")
    print(name)
    print("==============================")

    llm = get_llm(temperature=0)

    messages = [
        SystemMessage(content=prompt),
        HumanMessage(content=question)
    ]

    response = llm.invoke(messages)

    print(response.content)


# Compare temperature 0 and 1
for temp in [0, 1]:

    print("\nTemperature:", temp)

    llm = get_llm(temperature=temp)

    messages = [
        SystemMessage(
            content=personalities["Cricket Friend"]
        ),
        HumanMessage(content=question)
    ]

    response = llm.invoke(messages)

    print(response.content)
