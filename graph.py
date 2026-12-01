
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# Shared information between agents
class RestaurantState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str

# Node 1: Sales & Support
def sales(state):
    return {
        "order": {
            "customer_message": state["message"],
            "status": "Waiting for owner approval"
        }
    }

# Node 2: Owner Approval
def owner_approval(state):
    decision = input("Owner: Approve this order? (yes/no): ")
    return {"approved": decision.lower() == "yes"}

# Node 3: Operations
def operations(state):
    return {
        "reply": "Order approved! Operations can record the order."
    }

# Node 4: Decline
def decline(state):
    return {
        "reply": "Order was not approved. It was not saved."
    }

# Choose the next node
def after_approval(state):
    if state["approved"]:
        return "operations"
    return "decline"

# Build workflow
builder = StateGraph(RestaurantState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

restaurant_graph = builder.compile()
