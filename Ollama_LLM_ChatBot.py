import streamlit as st
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM

st.title("Karthyckram's Chat Bot")

input_txt = st.text_input("Please enter your queries")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Your name is KARTHYCK'S Assistant."),
    ("user", "User query: {query}"),
])

llm =OllamaLLM(model="llama3.2")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_txt:
    st.write(chain.invoke({"query": input_txt}))