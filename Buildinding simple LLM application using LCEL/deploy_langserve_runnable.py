from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq


import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

output_parser = StrOutputParser()
llm_model = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=GROQ_API_KEY)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a simple chat-bot assistant your ain work si to reply to the queries whatever that is asked from the user"),
        ("user", "Query {input}")
    ]
)

chain = prompt | llm_model | output_parser

from langserve import add_routes

app = FastAPI(
    title = "Simple AI chatBot Interface", 
    version = "1.5", 
    description = "A simple API that is responsible For answering all the queries that comes as request"
)

add_routes(
    app,
    chain,
    path="/simple-chatbot"
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=5200)