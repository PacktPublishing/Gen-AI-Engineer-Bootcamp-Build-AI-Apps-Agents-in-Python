from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

user_prompt = "create me an image of a boss bird swimming in the sea"

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

response = client.models.generate_content(
    model='gemini-3-pro-image',
    contents=[user_prompt]
)

for part in response.parts:
    if part.inline_data is not None:
        image =part.as_image()


image.save("generated_image_gem3.png")