from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from api_collector.database import Base


class Post(Base):
    __tablename__="posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, index=True)
    title: Mapped[str] = mapped_column(String(300))
    body: Mapped[str] = mapped_column(Text)

    