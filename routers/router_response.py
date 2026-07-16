from fastapi import APIRouter,Depends,status,HTTPException
from sqlalchemy.orm import Session
from schema.warehouse_schema import WarehouseCreate
from models.warehouse_model import WarehouseModel
from models.package_model import PackageModel
from models.waybill_model import WaybillModel
from schema.package_schema import PackageUpdate
from database.database import *
from services.service import *
router = APIRouter(
    prefix='/package',
    tags=['package']
)
@router.post('/',status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse_info:WarehouseCreate,db:Session=Depends(get_db)):
    new_warehouse = handle_create_new_ware_house(warehouse_info,db)
    return new_warehouse

@router.get('/{ware_id}')
def find_warehouse(ware_id : int,db:Session=Depends(get_db)):
    check_warehouse = handle_find_warehouse(ware_id,db)
    if check_warehouse == False:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='id not found')
    return check_warehouse

@router.patch('/{package_id}')
def Update_package(package_id: int,package_info:PackageUpdate,db:Session=Depends(get_db)):
    check_pack = handle_update_package(package_id,package_info,db)
    if check_pack == False:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='id not found')
    return check_pack

@router.delete('/{waybill_id}')
def Delete_waybill(waybill_id:int,db:Session=Depends(get_db)):
    check_waybill = handle_delete_waybill(waybill_id,db)
    if check_waybill == False:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='id not found')
    return {'message':'Delete successfully'}
