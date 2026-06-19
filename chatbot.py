import google.generativeai as genai

import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

chat = model.start_chat(history=[])

print("AI Chatbot Started!")

while True:
    user = input("You: ")

    if user.lower() == "bye":
        break

    response = chat.send_message(user)

    print("Bot:", response.text)