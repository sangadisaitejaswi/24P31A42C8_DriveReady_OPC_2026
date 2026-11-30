# 🍽️ Smart Restaurant AI Assistant

## 📌 Project Overview

Smart Restaurant AI Assistant is an AI-powered food recommendation application developed using Python and Groq LLM.

It helps customers choose suitable food items based on their food preferences, number of people, budget, and dietary requirements.

The application analyzes customer details and generates personalized restaurant food suggestions with estimated bills.

## 🎯 Objectives

- Build an AI-powered restaurant assistant.
- Understand customer food preferences.
- Recommend suitable food items.
- Generate estimated bills based on menu prices.
- Suggest food according to customer budgets.
- Consider dietary requirements and allergies.

## 🛠️ Technologies Used

- Python
- Groq Python SDK
- Groq LLM
- Google Colab
- OS Module

## 🤖 AI Model

- Model: `openai/gpt-oss-120b`
- Temperature: `0.3`
- API: Groq API

## 🍕 Restaurant Menu

| Food Item | Price |
|---|---:|
| Biryani | ₹180 |
| Pizza | ₹250 |
| Burger | ₹120 |
| Fried Rice | ₹150 |
| Ice Cream | ₹80 |

## ⚙️ Working Process

1. Import the required Python libraries.
2. Configure the Groq API key.
3. Initialize the Groq client.
4. Define the restaurant menu and prices.
5. Collect customer details.
6. Accept food preferences, budget, number of people, and dietary requirements.
7. Construct a prompt using customer information.
8. Send the prompt to the Groq LLM.
9. Generate personalized food recommendations.
10. Calculate and display the estimated bill.
11. Save the suggestions in a text file.

## ✨ Key Features

- **Personalized Recommendations:** Suggests food based on customer preferences.
- **Budget-Based Suggestions:** Recommends items within the customer's budget.
- **Menu-Based Responses:** Uses predefined restaurant menu items and prices.
- **Dietary Requirements:** Considers customer dietary needs and allergies.
- **Estimated Billing:** Displays item quantities, prices, and estimated totals.
- **File Storage
