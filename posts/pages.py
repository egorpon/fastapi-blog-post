from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from core.database import get_db
from core.templating import templates
from posts.models import Post

router = APIRouter(include_in_schema=False)


@router.get("/", name="home")
@router.get("/posts", name="posts")
async def home(request: Request, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(Post).options(selectinload(Post.author)).order_by(Post.date_posted.desc()))
    posts = result.scalars().all()
    context = {"posts": posts, "title": "Home"}
    return templates.TemplateResponse(request, "home.html", context=context)


@router.get("/post/{post_id}", name="post_page")
async def post_page(request: Request, post_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(Post).options(selectinload(Post.author)).where(Post.id == post_id))
    post = result.scalars().first()
    if post:
        context = {
            "post": post,
            "title": post.title[:50],
        }
        return templates.TemplateResponse(request, "post.html", context=context)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
