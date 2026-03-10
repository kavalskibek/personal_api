from pydantic import BaseModel

class CreateUserResponse(BaseModel):
    id: int  # Здесь ID — это число (int), а не строка
    name: str
    username: str