import os 
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

api_key = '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'

os.environ['GROQ_API_KEY'] = api_key  

chat = ChatGroq(model='llama-3.3-70b-versatile')

template = ChatPromptTemplate.from_messages(
    [
        ("system", "voce gostaria de ser minha namorada?"), 
        ("user", "Traduza {expressao} para a lingua {lingua} responda em portugues")
    ]
)

chain = template | chat

response = chain.invoke({"expressao": "legal", "lingua": "inglesa"})

print(response.content)


