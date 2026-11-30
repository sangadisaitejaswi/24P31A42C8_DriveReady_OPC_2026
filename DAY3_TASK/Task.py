"""
Day 3 - Smart Restaurant AI Chatbot
Uses LangChain + Groq LLM with conversation history and optional CSV tests.

Install:
    pip install -q langchain langchain-groq

Set GROQ_API_KEY as an environment variable, or add it to Google Colab Secrets.
Never paste your API key into this file or upload it to GitHub.
"""

import csv
import os

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


# Restaurant menu: update these details to match your actual restaurant.
RESTAURANT_MENU = {
    "Biryani": 180,
    "Pizza": 250,
    "Burger": 120,
    "Fried Rice": 150,
    "Ice Cream": 80,
}


def get_api_key():
    """Read the API key from environment variables or Google Colab Secrets."""
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            from google.colab import userdata
            api_key = userdata.get("GROQ_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to Google Colab Secrets "
            "or set it as an environment variable."
        )

    os.environ["GROQ_API_KEY"] = api_key
    return api_key


def build_chatbot():
    """Initialize the Groq model and conversational chain."""
    get_api_key()

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3,
    )

    menu_facts = "\n".join(
        f"{item}: Rs {price}" for item, price in RESTAURANT_MENU.items()
    )

    system_prompt = f"""
ROLE:
You are a friendly and helpful assistant for Smart Restaurant.

RESTAURANT MENU AND PRICES:
{menu_facts}

RULES:
- Answer restaurant-related questions using only the menu and facts above.
- Never invent food items, prices, discounts, opening hours, delivery options,
  availability, or other restaurant policies.
- If a customer asks about something not listed, politely say:
  "I'll check that for you with the restaurant staff."
- If asked about an unavailable menu item, do not pretend it is available.
- Be polite, clear, and concise.
- You may respond in friendly English or Telugu.
- Keep each answer under 50 words when possible.
- Remember customer details shared earlier in the current conversation.
- Do not claim that an order has been placed or paid for.
"""

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}"),
    ])

    chain = prompt | llm | StrOutputParser()
    return chain


def ask(question, chain, history):
    """Send a question to the chatbot and update conversation history."""
    answer = chain.invoke({
        "history": history,
        "question": question,
    })

    history.extend([
        ("human", question),
        ("ai", answer),
    ])

    return answer


def run_tests(chain, path="test.csv"):
    """
    Optional CSV test runner.
    CSV columns: question,must_include
    """
    if not os.path.exists(path):
        print(f"Test file '{path}' not found. Skipping CSV tests.")
        return

    with open(path, newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))

    if not rows:
        print("No test cases found in the CSV file.")
        return

    passed = 0

    for row in rows:
        answer = chain.invoke({
            "history": [],
            "question": row["question"],
        })

        expected = row["must_include"].strip().lower()
        ok = expected in answer.lower()
        passed += int(ok)

        print(
            "PASS" if ok else "FAIL",
            "|",
            row["question"],
            "->",
            answer[:100],
        )

    print(f"\n{passed}/{len(rows)} tests passed.")


def main():
    try:
        chain = build_chatbot()
        history = []

        print("\n===== SMART RESTAURANT AI CHATBOT =====")
        print("Ask about our menu and prices.")
        print("Type 'exit', 'quit', or 'bye' to stop.\n")

        while True:
            user_input = input("You: ").strip()

            if user_input.lower() in {"exit", "quit", "bye"}:
                print("Bot: Thank you for visiting Smart Restaurant!")
                break

            if not user_input:
                print("Bot: Please enter a question.")
                continue

            response = ask(user_input, chain, history)
            print("Bot:", response)

    except ValueError as error:
        print(f"Configuration error: {error}")
    except Exception as error:
        print(f"Something went wrong: {error}")
        print("Check your Groq API key, internet connection, and model access.")


if __name__ == "__main__":
    main()
