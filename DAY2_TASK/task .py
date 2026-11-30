"""
Smart Restaurant AI Assistant
Uses the Groq Python SDK directly (without LangChain).

Install: pip install groq
Set GROQ_API_KEY as an environment variable before running.
In Google Colab, add GROQ_API_KEY in the Secrets panel and enable notebook access.
Never paste your API key into this file or upload it to GitHub.
"""

import os
from groq import Groq


# Edit these items and prices to match your restaurant's actual menu.
RESTAURANT_MENU = {
    "Biryani": 180,
    "Pizza": 250,
    "Burger": 120,
    "Fried Rice": 150,
    "Ice Cream": 80,
}


def get_customer_details():
    print("\n===== SMART RESTAURANT AI ASSISTANT =====\n")
    name = input("Enter your name: ").strip()
    preferences = input("What food would you like? (e.g., spicy, vegetarian, biryani): ").strip()
    guests = input("How many people are ordering? ").strip()
    budget = input("What is your total budget in INR? ").strip()
    dietary_needs = input("Any dietary requirements or allergies? ").strip()
    return name, preferences, guests, budget, dietary_needs


def generate_restaurant_suggestions(name, preferences, guests, budget, dietary_needs):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY was not found. Add it to your environment or Google Colab Secrets."
        )

    client = Groq(api_key=api_key)

    menu_text = "\n".join(
        f"- {item}: Rs. {price}" for item, price in RESTAURANT_MENU.items()
    )

    prompt = f"""
Help this customer choose food from the restaurant's menu.

Customer name: {name}
Food preferences: {preferences}
Number of people: {guests}
Total budget (INR): {budget}
Dietary requirements/allergies: {dietary_needs}

Available restaurant menu and prices:
{menu_text}

Instructions:
1. Suggest suitable items only from the available menu.
2. Use the listed prices when estimating the bill.
3. Try to keep the estimated total within the customer's stated budget.
4. Show item names, quantities (if reasonable), unit prices, and estimated total.
5. If the budget or number of guests is unclear, ask the customer to clarify.
6. Never invent menu items, prices, discounts, delivery times, or restaurant availability.
7. Do not claim that an order has been placed or paid for. This assistant only provides suggestions.
8. Treat allergies and dietary requirements carefully. If the menu does not provide enough information
   to confirm an item is safe, clearly advise the customer to confirm with restaurant staff.
9. Keep the response friendly, clear, and concise.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful restaurant menu and food suggestion assistant. "
                    "Only use the restaurant menu and prices provided by the user."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content


def main():
    try:
        details = get_customer_details()
        suggestions = generate_restaurant_suggestions(*details)

        print("\n===== YOUR RESTAURANT FOOD SUGGESTIONS =====\n")
        print(suggestions)

        with open("restaurant_suggestions.txt", "w", encoding="utf-8") as file:
            file.write(suggestions)

        print("\nYour suggestions were saved to restaurant_suggestions.txt.")

    except ValueError as error:
        print(f"Configuration error: {error}")
    except Exception as error:
        print(f"Something went wrong: {error}")
        print("Check your Groq API key, internet connection, and model access.")


if __name__ == "__main__":
    main()
