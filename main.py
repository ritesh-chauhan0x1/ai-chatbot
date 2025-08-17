# AI Chatbot Example
from transformers import pipeline

chatbot = pipeline('conversational', model='microsoft/DialoGPT-medium')
response = chatbot('Hello, how are you?')
print(response)
