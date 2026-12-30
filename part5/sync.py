import time

def endpoint(route: str) -> str :
    print(f">> handling {route}")
    time.sleep(1)
    print(f"<< response {route}")
    return route

def server():
    tests = (
        "GET /proudcst?id=1001",
        "PATCH /product?id=1004",
        "GET /product?id=1003"
    )
    start = time.perf_counter()

    for route in tests:
        endpoint(route)

    end = time.perf_counter()
    print(f"Time taken: {end - start:.2f} seconds")

server()