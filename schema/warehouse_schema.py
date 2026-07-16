from pydantic import BaseModel,ConfigDict
from schema.package_schema import *
class Warehouse(BaseModel):
    id : int
    warehouse_name : str
    location : str
    
class WarehouseCreate(BaseModel):
    warehouse_name : str
    location : str
    
class WarehouseDetailResponse(BaseModel):
    id : int
    warehouse_name : str
    location : str
    package_id : list[Package]
    
    model_config = ConfigDict(from_attributes=True)