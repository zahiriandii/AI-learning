from bus_app.models import Bus


class InMemoryBusRepository:
    def __init__(self) -> None:
        self._buses: dict[int, Bus] = {}
        self._next_id = 1

    def find_all(self) -> list[Bus]:
        return list(self._buses.values())

    def find_by_id(self, bus_id: int) -> Bus | None:
        return self._buses.get(bus_id)

    def save(self, bus: Bus) -> Bus:
        if bus.bus_id is None:
            bus.bus_id = self._next_id
            self._next_id += 1
        self._buses[bus.bus_id] = bus
        return bus

    def exists_by_id(self, bus_id: int) -> bool:
        return bus_id in self._buses

    def delete_by_id(self, bus_id: int) -> None:
        del self._buses[bus_id]
