from fastapi import FastAPI,Depends
from database.database import Base,engine,get_db
from sqlalchemy.orm import Session
from routers.router_response import router as package_router
from models.package_model import PackageModel
from models.warehouse_model import WarehouseModel
from models.waybill_model import WaybillModel
from schema.warehouse_schema import Warehouse
from schema.package_schema import Package
from schema.waybill_schema import Waybill

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(package_router)

@app.get('/')
def check_api(db:Session=Depends(get_db)):
    return print(Base.metadata.tables.keys())