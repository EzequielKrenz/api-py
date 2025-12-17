from langchain_core.prompts import ChatPromptTemplate

template = ChatPromptTemplate.from_messages(
    [("user", "traduza {expressao} para a lingua {lingua}")]
)

resultado = template.invoke({"expressao": "legal", "lingua":"inglesa"})

print(resultado)