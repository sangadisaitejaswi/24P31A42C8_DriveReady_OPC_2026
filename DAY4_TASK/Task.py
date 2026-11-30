# DAY 4 - SMART RESTAURANT ORDER ASSISTANT
# LangChain Agent + Groq + Google Sheets
#
# Run in Google Colab.
# Before running:
# 1. Add GROQ_API_KEY in Colab Secrets and enable notebook access.
# 2. Run the Google authentication step when prompted.
# 3. The first run creates a Google Sheet named "Smart Restaurant Orders".
#    On later runs, replace gc.create(...) with gc.open("Smart Restaurant Orders").

!pip install -q langchain langchain-groq gspread

import os
from google.colab import userdata, auth

# Load Groq API key from Colab Secrets
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

# Connect Google Sheets
auth.authenticate_user()

import gspread
from google.auth import default

creds, _ = default()
gc = gspread.authorize(creds)

# Run this creation line only once.
# If the sheet already exists, use:
# sh = gc.open("Smart Restaurant Orders")
sh = gc.create("Smart Restaurant Orders")
ws = sh.sheet1

ws.append_row(["name", "item", "qty", "date", "total"])
print("Google Sheet ready:", sh.url)


# Restaurant menu and opening hours
from typing import Literal
from pydantic import BaseModel, Field
from langchain.tools import tool

MENU = {
    "biryani": 180,
    "pizza": 250,
    "burger": 120,
    "fried rice": 150,
    "ice cream": 80
}

# Demo timings; change these to match your restaurant's actual timings.
HOURS = {
    "monday": "10 am to 10 pm",
    "tuesday": "10 am to 10 pm",
    "wednesday": "10 am to 10 pm",
    "thursday": "10 am to 10 pm",
    "friday": "10 am to 10 pm",
    "saturday": "10 am to 10 pm",
    "sunday": "10 am to 10 pm"
}


class Order(BaseModel):
    """An order collected from a restaurant customer's chat message."""
    name: str = Field(description="Customer's first name")
    item: Literal[
        "biryani", "pizza", "burger", "fried rice", "ice cream"
    ] = Field(description="Restaurant menu item")
    qty: int = Field(description="Number of items", ge=1)
    date: str = Field(description="Order date or pickup date as the customer said it")


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one menu item.

    Args:
        item: Menu item, e.g. biryani, pizza, burger, fried rice or ice cream.
        qty: Number of items.
    """
    price = MENU.get(item.lower().strip())
    if price is None:
        return f"'{item}' is not on the menu. Available items: {', '.join(MENU)}."
    if qty < 1:
        return "Quantity must be at least 1."
    return f"{qty} x {item} = Rs {price * qty}"


@tool
def is_open(day: str) -> str:
    """Check the restaurant's opening hours for a day of the week, e.g. sunday."""
    hours = HOURS.get(day.lower().strip())
    return f"Open {hours} on {day}." if hours else f"'{day}' is not a day of the week."


@tool
def log_order(name: str, item: str, qty: int, date: str) -> str:
    """Save a customer's confirmed restaurant order to the Google Sheet.
    Use only after the customer has provided their name, item, quantity and date,
    and has explicitly confirmed that the order should be placed.
    """
    try:
        order = Order(
            name=name,
            item=item.lower().strip(),
            qty=qty,
            date=date
        )
    except Exception as e:
        return f"Could not save the order: {e}. Ask the customer to correct the details."

    total = MENU[order.item] * order.qty
    ws.append_row([order.name, order.item, order.qty, order.date, total])

    return (
        f"Order saved: {order.qty} x {order.item} for {order.name} "
        f"on {order.date}. Total: Rs {total}."
    )


# Create the restaurant assistant agent
from langchain.agents import create_agent

SYSTEM = """ROLE: You are the friendly order assistant for Smart Restaurant.

MENU:
- Biryani: Rs 180
- Pizza: Rs 250
- Burger: Rs 120
- Fried Rice: Rs 150
- Ice Cream: Rs 80

RULES:
- Always use get_price for menu prices and totals.
- Always use is_open for opening hours. Never guess prices or timings.
- If an item is not on the menu, politely show the available menu items.
- Before saving an order, collect the customer's name, item, quantity and date.
- Read the complete order details and total to the customer.
- Ask the customer to explicitly confirm the order.
- Call log_order only after the customer explicitly confirms.
- Never claim an order was saved unless log_order succeeds.
- Do not claim that online payment or delivery is available.
- Keep replies under 60 words.
- Reply in English or Telugu according to the customer's language.
"""

agent = create_agent(
    model=llm,
    tools=[get_price, is_open, log_order],
    system_prompt=SYSTEM
)

history = []

def chat(text: str) -> str:
    """Send a message to the restaurant assistant and retain conversation history."""
    global history
    try:
        result = agent.invoke({
            "messages": history + [{"role": "user", "content": text}]
        })
        history = result["messages"]
        return history[-1].content
    except Exception as e:
        print("Agent error:", e)
        return "Sorry, I'm a little busy. Please try again in a minute."


# Example conversations
print(chat("What is the price of 2 biryanis?"))
print(chat("Are you open on Sunday?"))

# Example order conversation:
# print(chat("My name is Ravi. I want 2 biryanis for today."))
# print(chat("Yes, please confirm my order."))

# View the conversation history
for message in history:
    message.pretty_print()
