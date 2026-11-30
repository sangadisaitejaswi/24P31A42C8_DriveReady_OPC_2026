# ============================================================
# DAY 6 - LANGGRAPH WORKFLOW AND CONDITIONAL ROUTING
# PROJECT: FOODIEHUB RESTAURANT
# ============================================================

from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display


# ============================================================
# TASK 1: DEFINE STATE USING TYPEDDICT
# ============================================================

class RestaurantState(TypedDict):
    customer_message: str
    intent: Literal["menu", "order", "general"]
    response: str


# ============================================================
# TASK 2: CLASSIFIER NODE
# ============================================================

def classify_node(state: RestaurantState):
    """
    Identify the customer's intent based on their message.
    """

    message = state["customer_message"].lower()

    order_words = [
        "order", "buy", "purchase", "place an order",
        "want to eat", "get me", "book a table"
    ]

    menu_words = [
        "menu", "price", "cost", "available", "food",
        "biryani", "dosa", "idly", "pizza", "burger",
        "meals", "drink", "item"
    ]

    if any(word in message for word in order_words):
        intent = "order"

    elif any(word in message for word in menu_words):
        intent = "menu"

    else:
        intent = "general"

    print("Classified intent:", intent)

    return {"intent": intent}


# ============================================================
# TASK 3: MENU NODE
# ============================================================

def menu_node(state: RestaurantState):
    """
    Handle food menu and price-related questions.
    """

    message = state["customer_message"].lower()

    menu = {
        "idly": "Rs. 30",
        "dosa": "Rs. 50",
        "masala dosa": "Rs. 70",
        "veg fried rice": "Rs. 100",
        "paneer biryani": "Rs. 160",
        "chicken biryani": "Rs. 180",
        "veg meals": "Rs. 120",
        "burger": "Rs. 90",
        "pizza": "Rs. 150",
        "tea": "Rs. 15",
        "coffee": "Rs. 25"
    }

    answer = None

    # Check longer item names first to avoid partial matches.
    for item in sorted(menu, key=len, reverse=True):
        if item in message:
            answer = f"The price of {item.title()} at FoodieHub is {menu[item]}."
            break

    if answer is None:
        answer = (
            "FoodieHub offers idly, dosa, fried rice, biryani, "
            "meals, burgers, pizza, tea and coffee. "
            "Please mention a food item to know its price."
        )

    return {"response": answer}


# ============================================================
# TASK 4: ORDER NODE
# ============================================================

def order_node(state: RestaurantState):
    """
    Handle customer food-order requests.
    """

    answer = (
        "Welcome to FoodieHub Restaurant! We can help you place "
        "a food order. Please provide your name, food item, "
        "quantity and delivery address or choose takeaway."
    )

    return {"response": answer}


# ============================================================
# TASK 5: GENERAL ENQUIRY NODE
# ============================================================

def general_node(state: RestaurantState):
    """
    Handle general restaurant-related questions.
    """

    message = state["customer_message"].lower()

    if "location" in message or "where" in message or "address" in message:
        answer = "FoodieHub Restaurant is located in Kakinada."

    elif "time" in message or "hours" in message or "open" in message:
        answer = "FoodieHub is open from 9 AM to 10 PM."

    elif "payment" in message or "pay" in message:
        answer = "FoodieHub accepts cash, UPI and card payments."

    elif "delivery" in message or "home delivery" in message:
        answer = "Home delivery is available at FoodieHub."

    elif "cancel" in message:
        answer = "You can request order cancellation by contacting the restaurant."

    elif "table" in message or "reservation" in message:
        answer = "You can contact FoodieHub to reserve a table."

    else:
        answer = (
            "Welcome to FoodieHub Restaurant! "
            "We can help with menu details, food orders, "
            "restaurant location, timings, payments and delivery."
        )

    return {"response": answer}


# ============================================================
# TASK 6: CONDITIONAL ROUTER
# ============================================================

def route_intent(
    state: RestaurantState
) -> Literal["menu", "order", "general"]:
    """
    Route the workflow to the correct node based on intent.
    """

    return state["intent"]


# ============================================================
# TASK 7: BUILD LANGGRAPH WORKFLOW
# ============================================================

builder = StateGraph(RestaurantState)

# Add nodes
builder.add_node("classify", classify_node)
builder.add_node("menu_node", menu_node)
builder.add_node("order_node", order_node)
builder.add_node("general_node", general_node)

# Start with classifier
builder.add_edge(START, "classify")

# Add conditional routing
builder.add_conditional_edges(
    "classify",
    route_intent,
    {
        "menu": "menu_node",
        "order": "order_node",
        "general": "general_node"
    }
)

# Connect all branches to END
builder.add_edge("menu_node", END)
builder.add_edge("order_node", END)
builder.add_edge("general_node", END)

# Compile graph
graph = builder.compile()

print("FoodieHub LangGraph workflow created successfully!")


# ============================================================
# TASK 8: VISUALIZE THE GRAPH
# ============================================================

print("Displaying FoodieHub workflow graph...")

try:
    display(Image(graph.get_graph().draw_mermaid_png()))
except Exception as error:
    print("Graph visualization could not be displayed:", error)
    print("The workflow is compiled and ready to run.")


# ============================================================
# TASK 9: TEST EVERY CONDITIONAL BRANCH
# ============================================================

test_messages = [
    {
        "message": "What is the price of dosa?",
        "expected": "menu"
    },
    {
        "message": "I want to place an order for biryani.",
        "expected": "order"
    },
    {
        "message": "Where is FoodieHub located?",
        "expected": "general"
    }
]

passed_tests = 0

for i, test in enumerate(test_messages, start=1):

    print("\\n====================================")
    print("TEST", i)
    print("Customer:", test["message"])
    print("Expected branch:", test["expected"])
    print("STREAMED OUTPUT:")
    print("====================================")

    final_state = {
        "customer_message": test["message"],
        "intent": "general",
        "response": ""
    }

    # Stream each graph update
    for update in graph.stream(
        {
            "customer_message": test["message"],
            "intent": "general",
            "response": ""
        },
        stream_mode="updates"
    ):
        print(update)

        # Merge updates into the final state
        for node_update in update.values():
            if isinstance(node_update, dict):
                final_state.update(node_update)

    # Check the actual selected branch
    if final_state.get("intent") == test["expected"]:
        passed_tests += 1
        print("TEST PASSED")
    else:
        print("TEST FAILED")

    print("Final response:", final_state.get("response", "No response"))


# ============================================================
# TASK 10: TEST SUMMARY
# ============================================================

total_tests = len(test_messages)
failed_tests = total_tests - passed_tests
pass_rate = (passed_tests / total_tests) * 100

print("\\n====================================")
print("DAY 6 TEST SUMMARY")
print("====================================")
print("Total tests:", total_tests)
print("Passed tests:", passed_tests)
print("Failed tests:", failed_tests)
print("Pass rate:", pass_rate, "%")

if passed_tests == total_tests:
    print("All workflow branches tested successfully!")
else:
    print("Review the failed branches and try again.")
