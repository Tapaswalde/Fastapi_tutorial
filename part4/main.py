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
from functools import wraps
import time

def timer(func):

    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter()
        result = func(*args,**kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper

@timer
def process_data():
    time.sleep(0.5)
    return "Done"

process_data()