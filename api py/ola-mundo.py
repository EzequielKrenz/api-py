api_key = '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'

import os

os.environ['GROQ_API_KEY'] = api_key   

from langchain_groq import ChatGroq

chat = ChatGroq(model='llama-3.3-70b-versatile')

response = chat.invoke('Quantos meses tem um ano?')

print(response.content)