from sqlalchemy import Column, Integer, String, Text

from .database import Base


class Collection(Base):
    __tablename__ = "collections"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    method = Column(String, nullable=False)

    url = Column(String, nullable=False)

    headers = Column(Text, default="")

    body = Column(Text, default="")