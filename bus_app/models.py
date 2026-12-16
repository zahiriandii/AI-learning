from dataclasses import dataclass, field


@dataclass
class Bus:
    bus_name: str
    plate_number: str
    bus_id: int | None = None
    seats: list[int] = field(default_factory=list)


@dataclass(frozen=True)
class BusCreateUpdateDTO:
    bus_name: str
    plate_number: str


@dataclass(frozen=True)
class BusResponseDTO:
    bus_id: int
    bus_name: str
    plate_number: str
    seat_count: int


class BusNotFoundError(Exception):
    def __init__(self, bus_id):
        super().__init__(f"Bus with id: {bus_id} not found")
        self.bus_id = bus_id
