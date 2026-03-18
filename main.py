from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import re
import random

# Download NLTK data
nltk.download('punkt')
nltk.download('stopwords')

app = FastAPI(title="AI Healthcare Chatbot", description="Multilingual patient support chatbot")

class ChatRequest(BaseModel):
    message: str
    language: str = "en"  # Default to English

class ChatResponse(BaseModel):
    response: str
    language: str

# Simple knowledge base for healthcare responses
health_responses = {
    "pain": [
        "I'm sorry you're experiencing pain. Please consult a healthcare professional for proper diagnosis and treatment.",
        "Pain can be a symptom of various conditions. It's important to see a doctor for accurate assessment."
    ],
    "fever": [
        "A fever can indicate an infection. Monitor your temperature and seek medical attention if it persists or is high.",
        "Stay hydrated and rest if you have a fever. Contact a healthcare provider if symptoms worsen."
    ],
    "headache": [
        "Headaches can have many causes. Rest, hydration, and over-the-counter pain relievers may help, but see a doctor if severe.",
        "Try relaxation techniques or apply a cold compress. If headaches are frequent, consult a medical professional."
    ],
    "cough": [
        "A cough can be due to allergies, infection, or other causes. Stay hydrated and consider seeing a doctor if persistent.",
        "For cough relief, try honey and lemon tea. If accompanied by other symptoms, seek medical advice."
    ],
    "fatigue": [
        "Feeling tired could be due to many factors. Ensure adequate sleep, nutrition, and exercise. Consult a doctor if ongoing.",
        "Fatigue might indicate anemia or other conditions. A healthcare professional can help identify the cause."
    ],
    "default": [
        "I'm here to help with general health questions. For personalized medical advice, please consult a healthcare professional.",
        "Please provide more details about your symptoms for better assistance. Remember, I'm not a substitute for professional medical care.",
        "For medical concerns, it's best to speak with a qualified healthcare provider who can give you proper diagnosis and treatment."
    ]
}

def preprocess_text(text: str) -> list:
    """Basic text preprocessing"""
    # Lowercase
    text = text.lower()
    # Remove punctuation
    text = re.sub(r'[^\w\s]', '', text)
    # Tokenize and remove stopwords
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [word for word in tokens if word not in stop_words]
    return filtered_tokens

def get_response(tokens: list) -> str:
    """Get appropriate response based on keywords"""
    keywords = ['pain', 'fever', 'headache', 'cough', 'fatigue']
    for keyword in keywords:
        if keyword in tokens:
            return random.choice(health_responses[keyword])
    return random.choice(health_responses['default'])

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Preprocess the input
        tokens = preprocess_text(request.message)
        
        # Get response
        response = get_response(tokens)
        
        # For multilingual support, you could translate here
        # For now, assume English
        return ChatResponse(response=response, language=request.language)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "AI Healthcare Chatbot API", "status": "running"}