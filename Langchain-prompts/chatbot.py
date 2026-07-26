from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(
    model_name = "Llama-3.3-70B-Versatile",
)

chat_history = [
    SystemMessage('You are a helpful assistant')
]


while(True):
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input.lower() == "exit":
        print("Sayonaara!! 😉")
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ",result.content)


print(chat_history)