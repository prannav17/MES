from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    phone: str = Field(min_length=7, max_length=20)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    phone: str = Field(min_length=7, max_length=20)
    password: str = Field(min_length=8, max_length=128)


class GoogleOAuthRequest(BaseModel):
    id_token: str
    phone: str | None = Field(default=None, min_length=7, max_length=20)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
