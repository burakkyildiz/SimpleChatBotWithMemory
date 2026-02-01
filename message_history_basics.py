from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

model = ChatOllama(
    model = 'llama3.1:8b',
    temperature=0.1
)

if __name__ == '__main__':
    messages = [
        HumanMessage(content='hello my name is burak'),
        AIMessage(content="Hello Burak! It's nice to meet you."),
        HumanMessage('What is my name?')
    ]
    response = model.invoke(messages)
    print(response.content)
