from database.database import Base
from sqlalchemy import Column,String,Integer,Float,ForeignKey
from sqlalchemy.orm import relationship

class PackageModel(Base):
    __tablename__ = 'Package'
    id = Column(Integer,primary_key=True,autoincrement=True)
    package_code = Column(String(50),nullable=False,unique=True)
    weight = Column(Float,nullable=False)
    warehouse_id = Column(Integer,ForeignKey('Warehouse.id'))
    
    warehouse = relationship('WarehouseModel',back_populates='package')
    waybill = relationship('WaybillModel',back_populates='package')