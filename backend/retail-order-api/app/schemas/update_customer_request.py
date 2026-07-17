from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UpdateCustomerRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )

    first_name: str = Field(
        alias="firstName",
        max_length=50
    )

    last_name: str = Field(
        alias="lastName",
        max_length=50
    )

    email: EmailStr

    city: str = Field(max_length=100)

    country: str = Field(max_length=100)