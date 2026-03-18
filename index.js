const express = require('express');
const app = express();
const port = 3000;

// Middleware to parse JSON
app.use(express.json());

// Simple healthcare chatbot responses
const responses = {
  pain: [
    "I'm sorry you're experiencing pain. Please consult a healthcare professional for proper diagnosis and treatment.",
    "Pain can be a symptom of various conditions. It's important to see a doctor for accurate assessment."
  ],
  fever: [
    "A fever can indicate an infection. Monitor your temperature and seek medical attention if it persists or is high.",
    "Stay hydrated and rest if you have a fever. Contact a healthcare provider if symptoms worsen."
  ],
  headache: [
    "Headaches can have many causes. Rest, hydration, and over-the-counter pain relievers may help, but see a doctor if severe.",
    "Try relaxation techniques or apply a cold compress. If headaches are frequent, consult a medical professional."
  ],
  cough: [
    "A cough can be due to allergies, infection, or other causes. Stay hydrated and consider seeing a doctor if persistent.",
    "For cough relief, try honey and lemon tea. If accompanied by other symptoms, seek medical advice."
  ],
  fatigue: [
    "Feeling tired could be due to many factors. Ensure adequate sleep, nutrition, and exercise. Consult a doctor if ongoing.",
    "Fatigue might indicate anemia or other conditions. A healthcare professional can help identify the cause."
  ],
  default: [
    "I'm here to help with general health questions. For personalized medical advice, please consult a healthcare professional.",
    "Please provide more details about your symptoms for better assistance. Remember, I'm not a substitute for professional medical care.",
    "For medical concerns, it's best to speak with a qualified healthcare provider who can give you proper diagnosis and treatment."
  ]
};

function getResponse(message) {
  const lowerMessage = message.toLowerCase();
  const keywords = ['pain', 'fever', 'headache', 'cough', 'fatigue'];

  for (const keyword of keywords) {
    if (lowerMessage.includes(keyword)) {
      const keywordResponses = responses[keyword];
      return keywordResponses[Math.floor(Math.random() * keywordResponses.length)];
    }
  }

  const defaultResponses = responses.default;
  return defaultResponses[Math.floor(Math.random() * defaultResponses.length)];
}

app.post('/chat', (req, res) => {
  const { message, language = 'en' } = req.body;

  if (!message) {
    return res.status(400).json({ error: 'Message is required' });
  }

  const response = getResponse(message);

  res.json({
    response,
    language
  });
});

app.get('/', (req, res) => {
  res.json({ message: 'AI Healthcare Chatbot API', status: 'running' });
});

app.listen(port, () => {
  console.log(`Chatbot API listening at http://localhost:${port}`);
});