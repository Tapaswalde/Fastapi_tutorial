from typing import Any, Callable

# routes is dict , key -> path and value is function Callable of type any
routes: dict[str,Callable[[Any],Any]] = {}

def route(path: str):
    def register_route(func):
        routes[path]=func
        return func
    return register_route

@route("/shipment")
def get_shipment():
    return "Shipment<1122, in delivery phase"

request : str = ""

while request != "quit":
    request = input("> ")
    if request in routes:
        response=routes[request]()
        print(response)
    else:
        print("404 - Not Found")
