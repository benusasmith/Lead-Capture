from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
import datetime

Base = declarative_base()

class Lead(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True)
    tg_id = Column(Integer)
    username = Column(String, nullable=True)
    message_text = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
