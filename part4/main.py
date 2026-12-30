# from fastapi import FastAPI
# from typing import Any
# app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message":"Hello World"}

# @app.get("/name")
# async def givename():
#     return {"Fucker what is your name"}


# table : tuple[int,...] = (12,22,23)
# city_temp : tuple[str,float] = ("Lahore",22)
# shipment : dict[str,Any] = {
#     "id":1,
#     "name":"Deepak",
#     "age":"36",
#     "department":"sales",
#     "employment_type":"permenent",
#     "salary":"50000"
# }
# print(table)
# print(city_temp)
# print(shipment)
# from functools import wraps
# import time

# def timer(func):

#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         start = time.perf_counter()
#         result = func(*args,**kwargs)
#         elapsed = time.perf_counter() - start
#         print(f"{func.__name__} took {elapsed:.4f}s")
#         return result

#     return wrapper

# @timer
# def process_data():
#     time.sleep(0.5)
#     return "Done"

# process_data()


from fastapi import FastAPI, HTTPException
from typing import Any
from pydantic import BaseModel, field_validator, EmailStr
from schemas.model import BaseProduct, ProductRead, ProductCreate
from database import Database
app = FastAPI()

# @app.get("/shipment/{id}")
# def get_shipment(id:int) -> dict[str,int|str]:
#     return {"id":id,
#             "msg":"Shipment done"}

# sample = {
#     1001:{"name":"Deepak","branch":"admin","salary":45000},
#     1002:{"name":"Shruti","branch":"developer","salary":50000},
#     1003:{"name":"Manoj","branch":"Cloud","salary":55000}
# }

# @app.get("/find")
# def find_employee(id: int) -> dict[str, Any]:
#     if id not in sample:
#         last_id=max(sample.keys())
#         return sample[last_id]
#     return sample[id]

db=Database()

@app.post("/product")
def create_product(data: ProductCreate) -> ProductRead:
    # python_data=data.model_dump()
    # status = ProductStatus.active if data.stock> 5 else ProductStatus.low_stock
    # return ProductRead(**python_data,status=status)
    db.create(data)

@app.get("/products")
def get_all() -> dict[int,ProductRead]:
    return db.get_all()

# class Student(BaseModel):
#     name:str
#     age:int
#     email:EmailStr 

#     @field_validator("email")
#     @classmethod
#     def email_validator(cls,value):
#         if value.endswith(".edu"):
#             raise ValueError("Email must be .edu domain")
#         return value

# student_info = {
#     "name":"Asadullah",
#     "age":20
# }

# std = Student(**student_info)

# print(std.name)
# print(std.age)