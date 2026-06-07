from pydantic import BaseModel, ValidationError, Field, EmailStr, HttpUrl, SecretStr, model_validator, ValidationInfo, field_validator
from uuid import UUID, uuid4
from datetime import datetime
from typing import Literal, Annotated

class UserRegistration(BaseModel) : 
    email : EmailStr
    password : str
    confirm_password : str

    @model_validator(mode = "after")
    def passwords_match(self) -> "UserRegistration":
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self
    
try: 
    user1 = UserRegistration(email = "bishow@example.com", password = "secret", confirm_password = "secret")
    print(user1)
except ValidationError as e:
    print(e)
