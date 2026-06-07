from pydantic import BaseModel, ValidationError,Field ,EmailStr,HttpUrl,SecretStr,model_validator,ValidationInfo,field_validator,computed_field,ConfigDict
from uuid import UUID, uuid4
from datetime import datetime
from typing import Literal,Annotated
import json



#if there is no default value then it is a required field 
# and must be provided when creating an instance of the model.
# it validates the data type at runtime and      
# raises a ValidationError if the data does not conform to the specified types or constraints.

#alias is used to specify an alternative name for a field when serializing or deserializing data.
class User(BaseModel):
    model_config = ConfigDict(
         populate_by_name = True,
        strict = True,
        extra = "forbid",
        validate_assignment = True,
        frozen = True
        )

    uid : Annotated[UUID,Field(default_factory = uuid4,alias = "id")]
    username : Annotated[str,Field(min_length = 3, max_length = 50)]
    email : EmailStr
    website : HttpUrl | None = None
    password : SecretStr
    verified_at : datetime | None = None
    bio : Annotated[str,Field(max_length = 200)] = ''
    is_active : bool = True
    first_name : str
    last_name : str
    follower_count : int = 0

    @field_validator("username")
    @classmethod
    def validate_username(cls, v: str )-> str:
            if not v.replace("_","").isalnum():
                  raise ValueError("Username must be alphanumeric and can contain underscores")
            return v.lower()
    
    @field_validator("website",mode = "before")
    @classmethod
    def website_validator(cls, v:str | None)-> str | None:
         if v and not v.startswith(("https://","http://")):
             return f"https://{v}"
         return v
            
    @computed_field
    @property
    def full_name(self)-> str :
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return self.first_name or self.last_name or ""
    
    @computed_field
    @property
    def is_influencer(self)-> bool : 
         return self.follower_count > 1000
    


try:
     user_data = {"username": "bishow_Rai", "email": "bishow@example.com", "password": "secret", "first_name": "Bishow", "last_name": "Rai"}
     user = User.model_validate_json(json.dumps(user_data))
     print(user.model_dump_json(indent=2 , by_alias = True))
except ValidationError as e:
    print(e)


# try: 
#      user = User(username = "bishow_Rai", email = "bishow@example.com", password = "secret", first_name = "Bishow", last_name = "Rai", )
#      print(user)
#      print(user.model_dump_json(indent=2))
# except ValidationError as e:
#     print(e)
# try:
#     user2 = User(username = "bishow_Rai", email = "bishow@example.com", password = "secret",website="empli.com")
#     print(user2)
# except ValidationError as e:
#     print(e)



# when assignig a value of string in the field of int it will type coerce the value of str to int
# try:
#     user = User(uid = "101",username="john_doe", email="john_doe@example.com")
#     print(user)
#     #when you re-assign a value to a field that has default value then it will not raise an error 
#     user.bio = 123
#     print(user.bio)
#     # it will create a dictionary represnetation of the model
#     print(user.model_dump())
#     # it will create a json representation of the model
#     print(user.model_dump_json(indent=2))
# except ValidationError as e:
#     print(e)