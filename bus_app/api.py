from fastapi import FastAPI
from bus_app.service import BusService
from bus_app.repository import InMemoryBusRepository
from bus_app.models import BusResponseDTO, BusCreateUpdateDTO, Bus

app = FastAPI()

service = BusService(InMemoryBusRepository())


@app.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "Hello from FastAPI"}


@app.get("/buses")
def get_buses() -> list[BusResponseDTO]:
    return service.get_all()


@app.get("/buses/{bus_id}")
def get_bus_with_id(bus_id: int) -> BusResponseDTO:
    return service.get_by_id(bus_id)


@app.post("/buses")
def create_bus(request: BusCreateUpdateDTO) -> BusResponseDTO:
    return service.create(request)


@app.put("/buses/{bus_id}")
def update_bus(bus_id: int, request: BusCreateUpdateDTO) -> BusResponseDTO:
    return service.update(bus_id, request)


@app.delete("/buses/{bus_id}")
def delete_bus(bus_id: int) -> None:
    service.delete(bus_id)
