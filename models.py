from typing import List, Optional
from datetime import datetime
from sqlalchemy import String, ForeignKey, Text, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

# 定义基类
class Base(DeclarativeBase):
    pass

class User(Base):
    """用户模型"""
    __tablename__ = "user"
    __table_args__ = {"comment": "系统用户表"}

    id: Mapped[int] = mapped_column(primary_key=True, comment="用户ID")
    username: Mapped[str] = mapped_column(String(50), unique=True, comment="用户名")
    email: Mapped[str] = mapped_column(String(100), unique=True, comment="电子邮箱")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, comment="注册时间")
    
    # 关系定义
    posts: Mapped[List["Post"]] = relationship(back_populates="author", cascade="all, delete-orphan")
    comments: Mapped[List["Comment"]] = relationship(back_populates="author")

class Post(Base):
    """文章模型"""
    __tablename__ = "post"
    __table_args__ = {"comment": "博客文章表"}

    id: Mapped[int] = mapped_column(primary_key=True, comment="文章ID")
    title: Mapped[str] = mapped_column(String(200), comment="文章标题")
    content: Mapped[str] = mapped_column(Text, comment="文章内容")
    published: Mapped[bool] = mapped_column(default=False, comment="是否发布")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, comment="创建时间")
    
    # 外键
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), comment="作者ID")
    
    # 关系定义
    author: Mapped["User"] = relationship(back_populates="posts")
    comments: Mapped[List["Comment"]] = relationship(back_populates="post", cascade="all, delete-orphan")

class Comment(Base):
    """评论模型"""
    __tablename__ = "comment"
    __table_args__ = {"comment": "文章评论表"}

    id: Mapped[int] = mapped_column(primary_key=True, comment="评论ID")
    content: Mapped[str] = mapped_column(Text, comment="评论内容")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, comment="评论时间")
    
    # 外键
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), comment="评论者ID")
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"), comment="文章ID")
    
    # 关系定义
    author: Mapped["User"] = relationship(back_populates="comments")
    post: Mapped["Post"] = relationship(back_populates="comments")

