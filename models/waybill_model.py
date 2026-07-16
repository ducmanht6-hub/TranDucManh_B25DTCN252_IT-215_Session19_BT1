from database.database import Base
from sqlalchemy import Column,String,Integer,Float,ForeignKey
from sqlalchemy.orm import relationship

class WaybillModel(Base):
    __tablename__ = 'Waybill'
    id = Column(Integer,primary_key=True,autoincrement=True)
    tracking_number = Column(String(50),nullable=False,unique=True)
    shipping_status = Column(String(50),nullable=False)
    package_id = Column(Integer,ForeignKey('Package.id'),unique=True)
    
    package = relationship('PackageModel',back_populates='waybill',uselist=False)