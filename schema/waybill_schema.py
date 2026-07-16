from pydantic import BaseModel,ConfigDict
class Waybill(BaseModel):
    id :int
    tracking_number : str
    shipping_status :str
    package_id : int
    