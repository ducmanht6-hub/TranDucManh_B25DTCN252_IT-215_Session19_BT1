from database.database import Base
from sqlalchemy import Column,String,Integer
from sqlalchemy.orm import relationship

class WarehouseModel(Base):
    __tablename__ = 'Warehouse'
    id = Column(Integer,primary_key=True,autoincrement=True)
    warehouse_name = Column(String(50),nullable=False)
    location = Column(String(50),nullable=False)
    
    package = relationship('PackageModel',back_populates='warehouse',uselist=False)