# 🍰 Sweet Crumbs Home Bakery – AI Assistant

## 📌 Project Overview
Sweet Crumbs Home Bakery AI Assistant is a simple AI-powered chatbot developed using Python, LangChain, and Groq LLM.

It acts as a virtual assistant for a home bakery and answers customer questions about cake orders, eggless cake availability, and order requirements.

## 🎯 Objectives
- Build an AI-powered bakery assistant.
- Answer customer queries automatically.
- Provide information about cake ordering.
- Inform customers about advance order requirements.
- Generate polite and concise responses.

## 🛠️ Technologies Used
- Python
- LangChain
- LangChain Groq
- Groq LLM
- Google Colab

## 🤖 AI Model
- Model: `openai/gpt-oss-120b`
- Temperature: 0

## ✨ Key Features

- **AI Chatbot:** Answers bakery-related customer questions.
- **Order Information:** Explains bakery ordering requirements.
- **Eggless Cake Support:** Informs customers that all cakes have eggless versions.
- **Advance Booking:** Communicates the 24-hour order notice requirement.
- **Response Control:** Keeps responses polite and under 60 words.
- **Safe Responses:** Avoids promising unknown delivery times.

## ⚙️ Working Process

1. Install the LangChain Groq package.
2. Import the ChatGroq library.
3. Configure the Groq API key using Google Colab Secrets.
4. Initialize the Groq language model.
5. Define the bakery assistant's system prompt.
6. Create an `ask()` function to process customer questions.
7. Generate responses using the LLM.
8. Test the chatbot with customer queries.

## 💻 Installation

```bash
pip install langchain_groq
```

## 🔑 API Configuration

Add your Groq API key to Google Colab Secrets.

Secret Name:

```text
GROQ_API_KEY
```

## ▶️ How to Run

1. Open the notebook in Google Colab.
2. Install the required package.
3. Add your Groq API key to Colab Secrets.
4. Execute all cells in order.
5. Ask bakery-related questions.
6. View the AI-generated responses.

## 🧪 Sample Interaction

**User:** Can I get my order tomorrow?

**AI Assistant:** We require 24 hours' notice for orders. Please share your order details so we can assist you.

## 🔮 Future Enhancements

- Online cake ordering.
- WhatsApp chatbot integration.
- Customer order tracking.
- Voice-based bakery assistant.
- Payment integration.
- Website-based chatbot interface.

## 📌 Project Type
Generative AI / Conversational AI / LLM Application

## 📝 Conclusion
This project demonstrates how LangChain and Groq LLM can be used to develop a simple AI-powered bakery assistant that responds to customer queries using predefined business information and instructions.
