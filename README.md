# AI-chatbot

"AI-powered healthcare chatbot using NLP and FastAPI, providing multilingual patient support and real-time query handling."

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

3. The API will be available at http://127.0.0.1:8000

4. API documentation at http://127.0.0.1:8000/docs

## Usage

Send a POST request to `/chat` with JSON:
```json
{
  "message": "I have a headache",
  "language": "en"
}
```

## Features

- NLP-powered responses using transformers
- Basic healthcare keyword detection
- FastAPI backend for real-time handling
- Extensible for multilingual support



