from pydantic import BaseModel, ConfigDict
from datetime import datetime


class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    firstName: str
    lastName: str
    email: str
    city: str
    country: str
    dateCreated: datetime