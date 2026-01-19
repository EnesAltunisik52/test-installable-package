from pydantic import BaseModel
class User(BaseModel):
    id: int
    name: str
    email: str

def auth_user() -> User:
    return User(id=1, name="Enes Altunisik", email="join.doe@email.de")

def greet() -> User:
    print("Hello from test-installable-package!")
    
