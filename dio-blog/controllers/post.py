from fastapi import status, Cookie, Response, Header, APIRouter
from datetime import UTC, datetime
from typing import Annotated
from schemas.post import PostIn
from views.post import PostOut

router = APIRouter()

fake_db = [
            {'title': f'Criando uma aplicação com Django', 'date': datetime.now(UTC), 'published' : True}, 
            {"title": f"internacionalizando uma app FastAPI", "date" : datetime.now(UTC), 'published' : True},
            {'title': f'Criando uma aplicação com Starlett', 'date': datetime.now(UTC), 'published' : True}, 
            {"title": f"internacionalizando uma app flask", "date" : datetime.now(UTC), 'published' : False},
                      ]


@router.post("/posts/", status_code=status.HTTP_201_CREATED, response_model=PostOut)
def create_post(post: PostIn):
  fake_db.append(post.model_dump())
  return post


@router.get("/posts", response_model=list[PostOut])
def read_posts(
    response: Response,
    published: bool = True,  
    limit: int = 10,         
    skip: int = 0, 
    ads_id: Annotated[str | None, Cookie()] = None,
    user_agent: Annotated[str | None, Header()] = None,
):
    response.set_cookie(key="user", value="gabrielmarinhorosa@gmail.com")
    print(f"Cookie: {ads_id}")
    print(f"User-agent: {user_agent}")
    tail = skip + limit
    return [post for post in fake_db[skip:tail] if post["published"] is published]



@router.get("/posts/{framework}", response_model=PostOut)
def read_posts(framework: str):
    return {"posts": [{'title': f'Criando uma aplicação com {framework}', 'date': datetime.now(UTC)}, 
                      {"title": f"internacionalizando uma app {framework}", "date" : datetime.now(UTC)}
                        ]
            }