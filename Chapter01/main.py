from langchain.chat_models import init_chat_model

GOOGLE_API_KEY = "YOUR_GOOGLE_API_KEY"

model = init_chat_model(
    model="gemini-3.5-flash-lite",
    model_provider="google-genai",
    api_key=GOOGLE_API_KEY)

with open('wood.txt') as file:
    wood = file.read()

response = model.invoke(f"Which of these is best for furniture: {wood}")
print(response.text)

