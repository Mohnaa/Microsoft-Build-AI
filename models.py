from sqlalchemy import Column, Integer, String, Text
from database import Base

class Knowledge(Base):
    __tablename__ = "knowledge"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String)
    author = Column(String)
    channel = Column(String)
    content = Column(Text)
    timestamp = Column(String)