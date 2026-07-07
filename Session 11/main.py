from fastapi import FastAPI, Depends, Request
from database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from response import register_exception_handler
from pydantic import BaseModel
from smart_home_services import create_smart_home_services, get_smart_home_services, get_smart_id

app = FastAPI()
register_exception_handler(app)

class CreateSmartHome(BaseModel):
    plan_code: str
    plan_name: str
    device_quantity: int 
    price: float

@app.get("/test-api")
def get_db_connect(db: Session = Depends(get_db)):
    db.execute(text('SELECT 1'))
    return {
        "messsage" : "Thành công"
    }

@app.post('/smart-home-plans')
def post_smart_home(new: CreateSmartHome, request: Request, db: Session = Depends(get_db)):
    items = create_smart_home_services(request, db, new.plan_code, new.plan_name, new.device_quantity, new.price)
    return items

@app.get('/smart-home-plans',)
def get_smart_phone(request: Request, db: Session = Depends(get_db)):
    items = get_smart_home_services(request, db)
    return items

@app.get('/smart-home-plans/{plan_id}')
def get_id_smart_home(plan_id: int , request: Request, db: Session = Depends(get_db)):
    items = get_smart_id(plan_id, request, db)
    return items