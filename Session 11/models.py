from sqlalchemy import Column, Integer, String, Double
from sqlalchemy.orm import declarative_base
from database import engine

Base = declarative_base()

class CreateSmart(Base):
    __tablename__ = 'smart_home'
    id = Column(Integer, autoincrement= True, primary_key = True)
    plan_code = Column(String(50), nullable= True)
    plan_name = Column(String(255), nullable=True)
    device_quantity = Column(Integer, nullable= True)
    price = Column(Double, nullable= True)

Base.metadata.create_all(bind = engine)