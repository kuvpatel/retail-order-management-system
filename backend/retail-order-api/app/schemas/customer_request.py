from pydantic import BaseModel

class UpdateCustomerRequest(BaseModel):
    firstName: str
    lastName: str
    email: str
    city: str
    country: str