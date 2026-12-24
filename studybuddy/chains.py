
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from llm import get_llm

llm = get_llm()
parser = StrOutputParser()

# Chain 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful educational tutor. Explain topics clearly using simple language and examples."),
    ("human", "Explain this topic: {topic}. Learning level: {level}.")
])

explain_chain = explain_prompt | llm | parser

# Chain 2: Create three revision points
revision_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a study assistant. Create exactly three short revision points."),
    ("human", "Topic: {topic}\nExplanation: {explanation}\nGive exactly three numbered revision points.")
])

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | revision_prompt
    | llm
    | parser
)
