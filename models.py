from sqlalchemy import String,Boolean,Integer,Column 

from database import Base 

class users(Base):
    __tablename__ ='users'

    id = Column(Integer,primary_key= True,index=True)
    username = Column(String(20),unique=True)


class Post(Base):
    __tablename__ = 'posts'

    id = Column(Integer,primary_key=True,index = True)
    title = Column(String(50))
    content = Column(String(100))
    userid = Column(Integer)


