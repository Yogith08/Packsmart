from google import genai

# Initialize Gemini client with your API key
client = genai.Client(api_key="AIzaSyCFEG4DHNJJJhA8-gGHrQCgz8SWcvfGf7c")

def generate_content_gemini(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text.strip()
