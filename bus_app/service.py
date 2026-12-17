from bus_app.repository import InMemoryBusRepository
from bus_app.models import Bus, BusCreateUpdateDTO, BusNotFoundError, BusResponseDTO


class BusService:
    def __init__(self, repository: InMemoryBusRepository) -> None:
        self._repository = repository

    def get_all(self) -> list[BusResponseDTO]:
        return [self._to_dto(bus) for bus in self._repository.find_all()]

    def get_by_id(self, bus_id: int) -> BusResponseDTO:
        bus = self._get_bus_or_raise(bus_id)

        return self._to_dto(bus)  # return BusResponseDTO

    def create(self, request: BusCreateUpdateDTO) -> BusResponseDTO:
        bus = Bus(request.bus_name, request.plate_number)
        saved_bus = self._repository.save(bus)

        return self._to_dto(saved_bus)  # return BusResponseDTO

    def update(self, bus_id: int, request: BusCreateUpdateDTO) -> BusResponseDTO:
        bus = self._get_bus_or_raise(bus_id)
        bus.bus_name = request.bus_name
        bus.plate_number = request.plate_number
        updated_bus = self._repository.save(bus)

        return self._to_dto(updated_bus)  # return BusResponseDTO

    def delete(self, bus_id: int) -> None:
        if not self._repository.exists_by_id(bus_id):
            raise BusNotFoundError(bus_id)
        self._repository.delete_by_id(bus_id)

    def _get_bus_or_raise(self, bus_id: int) -> Bus:
        bus = self._repository.find_by_id(bus_id)
        if bus is None:
            raise BusNotFoundError(bus_id)
        return bus

    def _copy(self, bus: Bus, dto: BusCreateUpdateDTO) -> None: ...

    def _to_dto(self, bus: Bus) -> BusResponseDTO:
        if bus.bus_id == None:
            raise ValueError(f"Cannot map unsaved Bus to a DTO")
        return BusResponseDTO(
            bus_id=bus.bus_id,
            bus_name=bus.bus_name,
            plate_number=bus.plate_number,
            seat_count=len(bus.seats),
        )
