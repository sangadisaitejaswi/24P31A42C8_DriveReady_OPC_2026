
from graph import restaurant_graph

message = input("Customer: ")

result = restaurant_graph.invoke({
    "message": message
})

print("\nRestaurant:", result["reply"])
