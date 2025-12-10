from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str 

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True


class TransactionCreate(BaseModel):
    description: str
    value: float
    category: str
    user_id: int

class TransactionResponse(BaseModel):
    id: int
    description: str
    value: float
    category: str
    user_id: int

    class Config:
        from_attributes = True