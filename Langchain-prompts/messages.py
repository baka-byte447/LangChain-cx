from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model_name='Llama-3.3-70B-Versatile')

messages = [
    SystemMessage("You are a helpful assistant"),
    HumanMessage("Tell me about Postgres")
]

result = model.invoke(messages)

messages.append(
    AIMessage(content=result.content)
)

print(messages)