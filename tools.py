
from pydantic import BaseModel, Field

class RestaurantOrder(BaseModel):
    customer_name: str = Field(description="Customer name")
    item: str = Field(description="Food item ordered")
    quantity: int = Field(description="Number of items", ge=1)
    order_type: str = Field(description="Dine-in or takeaway")
    special_request: str = Field(description="Any special request")
