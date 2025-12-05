from sqlalchemy import Column, Integer, String,Text,DateTime,func
from app.database import Base
from sqlalchemy.orm import relationship


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    comments = relationship("Comment")

    def as_dict(self):
         return {
             "id": self.id,
             "title": self.title,
             "content": self.content,
             "created_at": self.created_at.isoformat() if self.created_at else None
         }

