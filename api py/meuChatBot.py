import os 
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
api_key = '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'

os.environ['GROQ_API_KEY'] = api_key  

chat = ChatGroq(model='llama-3.3-70b-versatile')

def resposta_bot(menssagens):
    menssagens_modelo = [("system", "voce é um assistente amigavel chamado IfcBot")]
    menssagens_modelo = menssagens_modelo + menssagens
    template = ChatPromptTemplate.from_messages(menssagens_modelo)
    chain = template | chat
    return chain.invoke({}).content

print('***Bem Vindo ao IFCBot ***')

mensagens = []

while True:
    pergunta = input("usuario:")
    if pergunta.lower == "x":
        break
    mensagens.append(("user", pergunta))
    resposta = resposta_bot(mensagens)
    mensagens.append(('assistant', resposta))
    print(f'bot: {resposta}')
    
print('obrigado por usar o IFCBot!')
