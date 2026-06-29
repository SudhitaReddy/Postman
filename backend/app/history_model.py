from sqlalchemy import Column, Integer, String

from .database import Base


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    method = Column(String)
    url = Column(String)
    status = Column(Integer)