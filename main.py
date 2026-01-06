from fastapi import FastAPI, status 
from datetime import UTC, datetime
from pydantic import BaseModel

app = FastAPI()

fake_db = [
            {'title': f'Criando uma aplicação com Django', 'date': datetime.now(UTC), 'published' : True}, 
            {"title": f"internacionalizando uma app FastAPI", "date" : datetime.now(UTC), 'published' : True},
            {'title': f'Criando uma aplicação com Starlett', 'date': datetime.now(UTC), 'published' : True}, 
            {"title": f"internacionalizando uma app flask", "date" : datetime.now(UTC), 'published' : False},
                      ]

class Post(BaseModel):
    title: str
    date: datetime = datetime.now(UTC)
    published: bool = False
  

@app.post("/posts/", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
  fake_db.append(post.model_dump())
  return post


@app.get("/posts")
def read_posts(skip: int = 0 , limit: int = len(fake_db), published: bool = True):
    
    posts = []
    for post in fake_db:
      if len(posts) == limit:
        break
      if post["published"] is published:
        posts.append(post)
        
    return posts
  

@app.get("/posts/{framework}")
def read_posts(framework: str):
    return {"posts": [{'title': f'Criando uma aplicação com {framework}', 'date': datetime.now(UTC)}, 
                      {"title": f"internacionalizando uma app {framework}", "date" : datetime.now(UTC)}
                        ]
            }