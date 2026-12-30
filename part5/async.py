import time
import asyncio
import random

def find() -> int:
    return random.randint(1,5)

async def endpoint(route: str) -> str :
    print(f">> handling {route}")
    time_req=find()
    await asyncio.sleep(time_req)
    print(f"<< response {route}")
    return route

async def server():
    tests = (
        "GET /proudcst?id=1001",
        "PATCH /product?id=1004",
        "GET /product?id=1003"
    )
    start = time.perf_counter()

    tasks = [endpoint(route) for route in tests]
    results = await asyncio.gather(*tasks)

    end = time.perf_counter()
    print(f"Results: {results}")
    print(f"Time taken: {end - start:.2f} seconds")

asyncio.run(server())