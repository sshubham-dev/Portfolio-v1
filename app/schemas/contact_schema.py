from pydantic import BaseModel, EmailStr, Field

class ContactSchema(BaseModel):
    name: str = Field(strict=True, min_length=3)
    email: EmailStr = Field(strict=True)
    phoneNo: str = Field()
    project_type: str = Field(strict=True)
    message: str = Field(min_length=20)