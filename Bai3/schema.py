from pydantic import BaseModel
class RegisterRequest(BaseModel):
    email: str
    password: str 
    full_name: str
class LoginRequest(BaseModel):
    email: str
    password: str 
class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool

    class Config:
        from_attributes = True
class RegisterResponse(BaseModel):
    message: str
    data: UserResponse
class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int