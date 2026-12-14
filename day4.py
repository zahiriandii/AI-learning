import asyncio
import random
import time

# async def fetch_bus_position(bus_id: int) -> str:
#     print(f"Fetching bus with ID: {bus_id}")
#     await asyncio.sleep(2)
#     return f"Bus {bus_id}: Plärrer"


# async def main() -> None:
#     result = await fetch_bus_position(1)
#     print(result)


# asyncio.run(main())
# ---------------------------------

# async def fetch_bus_position(bus_id: int) -> str:
#     await asyncio.sleep(2)
#     return f"Bus {bus_id}: Plärrer"


# async def sequantial_fetch() -> None:
#     start = time.perf_counter()
#     for bus_id in [1, 2, 3]:
#         print(await fetch_bus_position(bus_id))
#     print(f"Sequential fetch took {time.perf_counter() - start:.2f} seconds")


# async def concurrent_fetch() -> None:
#     start = time.perf_counter()
#     results = await asyncio.gather(
#         *(fetch_bus_position(bus_id) for bus_id in [1, 2, 3])
#     )
#     print("\n".join(results))
#     print(f"Concurrent fetch took {time.perf_counter() - start:.2f} seconds")


# async def main() -> None:
#     await sequantial_fetch()
#     await concurrent_fetch()


# asyncio.run(main())
# ----------------------------------

# async def flaky(bus_id: int) -> str:
#     await asyncio.sleep(2)
#     if bus_id == 2:
#         raise ConnectionError(f"Bus {bus_id} is unreachable")
#     return f"Bus {bus_id} OK"


# async def main() -> None:
#     results = await asyncio.gather(
#         *(flaky(bus_id) for bus_id in [1, 2, 3]), return_exceptions=True
#     )
#     for r in results:
#         if isinstance(r, Exception):
#             print(f"Error: {r}")
#         else:
#             print(r)

#     try:
#         await asyncio.wait_for(asyncio.sleep(5), timeout=2)
#     except TimeoutError:
#         print("Timeout occurred while waiting for the operation to complete.")


# asyncio.run(main())


async def fetch_occupancy(bus_id: int) -> int:
    await asyncio.sleep(random.uniform(0.5, 2.0))
    if bus_id == 3:
        raise ConnectionError(f"Bus {bus_id} is unreachable")
    print(f"Bus {bus_id} OK.")
    return random.randint(0, 65)  # Simulate occupancy percentage


async def fetch_occupancy_with_timeout(bus_id: int) -> int:
    return await asyncio.wait_for(fetch_occupancy(bus_id), timeout=1.5)


async def fetch_occuopancy_sequantially() -> None:
    start = time.perf_counter()
    for bus_id in [1, 2, 3]:
        try:
            print(await fetch_occupancy(bus_id))
        except ConnectionError as e:
            print(f"Error,", e)
    print(f"Concurrent fetch took {time.perf_counter() - start:.2f} seconds")


async def fetch_occupancy_concurrently(bus_ids: list[int]) -> None:
    start = time.perf_counter()
    results = await asyncio.gather(
        *(fetch_occupancy(bus_id) for bus_id in bus_ids), return_exceptions=True
    )
    for bus_id, r in zip(bus_ids, results):
        if isinstance(r, TimeoutError):
            print(f"Bus: {bus_id} timeout Error")
        elif isinstance(r, Exception):
            print(f"Bus {bus_id} error {r}")
        else:
            print(f"Bus {bus_id} , passengers {r}")
    print(f"Concurrent fetch took {time.perf_counter() - start:.2f} seconds")


async def main() -> None:

    try:
        await fetch_occupancy_concurrently([1, 2, 3, 4])
    except TimeoutError:
        print("Timeout occurred while waiting for the operation to complete.")


asyncio.run(main())
