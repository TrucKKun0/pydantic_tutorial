from pydantic import BaseModel,ValidationError,Field,ConfigDict
from datetime import datetime, UTC
from functools import partial
from typing import Literal,Annotated
from main import User


class BlogPost(BaseModel):
    title : Annotated[str, Field(min_length = 5, max_length = 100)]
    content : Annotated[str, Field(min_length = 10)]
    author : User
    # Field with default_factory allows you to specify a function that will be called to generate a default value for the field when an instance of the model is created without providing a value for that field. In this case, it uses partial to create a function that returns the current datetime in UTC timezone when called.
    published_at : datetime=Field(default_factory = partial(datetime.now,tz = UTC))
    is_published : bool = False
    tags : list[str] = Field(default_factory=list)
    status : Literal["draft","published","archieved"] = ["draft"]
    view_count : int = 0
    slug : Annotated[str, Field(pattern = r"^[a-z0-9-]+$")]
    comments : list["Comment"] = Field(default_factory=list)

class Comment(BaseModel):
    content : Annotated[str, Field(min_length = 1, max_length = 500)]
    title : Annotated[str, Field(min_length = 5, max_length = 100)]
    created_at : datetime = Field(default_factory = partial(datetime.now,tz = UTC))

post_data={
    "title": "My First Blog Post",
    "content": "This is the content of my first blog post.",
    "author": {
        "username": "bishow_Rai",
        "email": "bishow@gmail.com",
        "password": "secret",
        "first_name": "Bishow",
        "last_name": "Rai"
    },  
    "tags": ["introduction", "personal"],
    "status": "published",  
    "slug": "my-first-blog-post",
    "comments": [
        {
            "content": "Great post! Looking forward to more.",
            "title":"My First Blog Post"
        },
        {
            "content": "Thanks for sharing your thoughts.",
            "title":"My First Blog Post"
        }
    ]

}

try:
    blog_post = BlogPost.model_validate(post_data)
    print(blog_post.model_dump_json(indent=2))
except ValidationError as e:
    print(e)