from sqlalchemy import Column, Integer, String,ForeignKey
from app.database import Base


from sqlalchemy.orm import relationship

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"))
    post_id = Column(Integer, ForeignKey("posts.id"))

    user = relationship("User", lazy="selectin")
    post = relationship("Post", lazy="selectin")



