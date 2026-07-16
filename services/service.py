from sqlalchemy.orm import Session
from schema.warehouse_schema import WarehouseCreate
from models.warehouse_model import WarehouseModel
from models.package_model import PackageModel
from models.waybill_model import WaybillModel
from schema.package_schema import PackageUpdate

def handle_create_new_ware_house(warehouse_info:WarehouseCreate,db:Session):
    new_warehouse = WarehouseModel(
        warehouse_name = warehouse_info.warehouse_name,
        location = warehouse_info.location
    )
    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)
    return new_warehouse

def handle_find_warehouse(ware_id : int,db:Session):
    check_warehouse = db.query(WarehouseModel).filter(WarehouseModel.id == ware_id).first()
    if not check_warehouse:
        return False
    return check_warehouse

def handle_update_package(package_id: int,package_info:PackageUpdate,db:Session):
    check_pack = db.query(PackageModel).filter(PackageModel.id == package_id).first()
    if not check_pack:
        return False
    new_update_pack = package_info.model_dump()
    for key,value in new_update_pack.item():
        setattr(check_pack,key,value)
    db.commit()
    db.refresh(check_pack)
    return check_pack

def handle_delete_waybill(waybill_id:int,db:Session):
    check_waybill = db.query(WaybillModel).filter(WaybillModel.id == waybill_id).first()
    if not check_waybill:
        return False
    db.delete(check_waybill)
    db.commit()
    return True