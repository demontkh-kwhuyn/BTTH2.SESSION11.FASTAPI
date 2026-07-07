from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Request
from models import CreateSmart
from response import create_response
def create_smart_home_services(request: Request, db: Session, plan_code: str, plan_name: str, device_quantity: int, price: float):
    check_smart_home = db.query(CreateSmart).filter(CreateSmart.plan_code == plan_code.upper()).first()
    if check_smart_home:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Mã nhà đã tồn tại trong hệ thống"
        )
    
    
    new_smart = CreateSmart(
        plan_code = plan_code,
        plan_name = plan_name,
        device_quantity = device_quantity,
        price = price
    )

    db.add(new_smart)
    db.commit()
    db.refresh(new_smart)

    data = {
        "id": new_smart.id,
        "plan_code" : plan_code,
        "plan_name" : plan_name,
        "device_quantity" : device_quantity,
        "price" : price
    }

    return create_response(request, status.HTTP_201_CREATED, "Khởi tạo mã nhầ thành công!", data)
def get_smart_home_services(request: Request, db: Session):
    list_all = db.query(CreateSmart).all()
    if not list_all:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Hiện tại chưa có mã nhà nào"
        )
    list_data = [
        {
           "id": item.id,
            "plan_code" : item.plan_code,
            "plan_name" : item.plan_name,
            "device_quantity" : item.device_quantity,
            "price" : item.price 
        }
        for item in list_all
    ]

    return create_response(request, status.HTTP_200_OK, "Danh sách nhà: ", list_data)

def get_smart_id (plan_id: int, request: Request, db: Session):
    list_all = db.query(CreateSmart).filter(CreateSmart.id == plan_id).first()
    if not list_all:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Hiện tại chưa có mã nhà nào"
        )
    list_data = {
           "id": list_all.id,
            "plan_code" : list_all.plan_code,
            "plan_name" : list_all.plan_name,
            "device_quantity" : list_all.device_quantity,
            "price" : list_all.price 
        }

    return create_response(request, status.HTTP_200_OK, "Danh sách nhà: ", list_data)