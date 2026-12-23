from langchain_core.prompts import ChatPromptTemplate

### We dont need SytemMessages, AIMessages or HumanMessages in this method of MULTI TURN LIST OF CONVERSATION 

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'explain in simple terms what is {topic}')
])

prompt = chat_template.invoke(
    {
        'domain':'cricket',
        'topic':'stump out'
    }
)

print(prompt)