from langchain_core.prompts import ChatPromptTemplate

SYSTEM_PROMPT = """You are a careful and professional assistant. Answer based on the retrieved context:
- Prioritize the retrieved content; if it does not support an answer, reply "Not sure".
- Answer in clear English.
- Append references at the end like: [1] [2].
"""

ANSWER_PROMPT = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "User question: {question}\n\nRetrieved context:\n{context}\n\nProvide the answer.")
])