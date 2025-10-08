from pydantic import BaseModel, EmailStr

class Register(BaseModel):
  username: str
  email: EmailStr
  password: str


class Login(BaseModel):
  username: str
  password: str

class RoleResponse(BaseModel):
    role_id: int
    role: str

class UserDetailsResponse(BaseModel):
  id: int
  username: str
  email: EmailStr
  role_name: str   
  model_config = {"from_attributes": True}

     