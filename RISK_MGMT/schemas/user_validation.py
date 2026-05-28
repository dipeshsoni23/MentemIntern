from pydantic import BaseModel



# what user send when register
class UserCreate(BaseModel):
    name     : str
    email    : str
    password : str
    role     : str = "Employee"


# what user send when login
class UserLogin(BaseModel):
    email    : str
    password : str


# what user recieve as responses
class UserResponse(BaseModel):
    id    : int
    name  : str
    email : str
    role  : str

    class Config:
        from_attributes = True