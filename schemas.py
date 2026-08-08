from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime
from enum import Enum


class StatusEnum(str, Enum):
    publish = "publish"
    draft = "draft"
    thrash = "thrash"


class ArticleCreate(BaseModel):
    title: str
    content: str
    category: str
    status: StatusEnum

    @field_validator("title")
    @classmethod
    def title_min_length(cls, v: str) -> str:
        if len(v.strip()) < 20:
            raise ValueError("Title minimal 20 karakter")
        return v.strip()

    @field_validator("content")
    @classmethod
    def content_min_length(cls, v: str) -> str:
        if len(v.strip()) < 200:
            raise ValueError("Content minimal 200 karakter")
        return v.strip()

    @field_validator("category")
    @classmethod
    def category_min_length(cls, v: str) -> str:
        if len(v.strip()) < 3:
            raise ValueError("Category minimal 3 karakter")
        return v.strip()


class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None
    status: Optional[StatusEnum] = None

    @field_validator("title")
    @classmethod
    def title_min_length(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and len(v.strip()) < 20:
            raise ValueError("Title minimal 20 karakter")
        return v.strip() if v else v

    @field_validator("content")
    @classmethod
    def content_min_length(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and len(v.strip()) < 200:
            raise ValueError("Content minimal 200 karakter")
        return v.strip() if v else v

    @field_validator("category")
    @classmethod
    def category_min_length(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and len(v.strip()) < 3:
            raise ValueError("Category minimal 3 karakter")
        return v.strip() if v else v


class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str
    category: str
    status: str
    created_date: datetime
    updated_date: datetime

    model_config = {"from_attributes": True}
