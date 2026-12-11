from dataclasses import dataclass, field


class BusNotFoundException(Exception):
    def __init__(self, bus_id):
        super().__init__(f"Bus with ID {bus_id} not found.")
        self.bus_id = bus_id


@dataclass
class Bus:
    bus_id: int
    line: str
    capacity: int
    passengers: int = field(default=0)
    is_active: bool = field(default=True)

    def occupancy(self) -> float:
        if self.capacity == 0:
            return 0.0
        else:
            return (self.passengers / self.capacity) * 100

    def board_pasengers(self, count: int) -> None:
        if self.passengers + count > self.capacity:
            raise ValueError("Cannot board passengers: capacity exceeded.")
        self.passengers += count


fleet = dict[int, Bus](
    {
        1: Bus(bus_id=1, line="A", capacity=50),
        2: Bus(bus_id=2, line="B", capacity=40),
        3: Bus(bus_id=3, line="C", capacity=30),
    }
)
#fleet[1].board_pasengers(54)


def get_bus(fleet: dict[int, Bus], bus_id: int) -> Bus | None:
    if fleet.get(bus_id) is None:
        raise BusNotFoundException(bus_id)
    return fleet.get(bus_id)


bus = Bus(bus_id=4, line="D", capacity=60)
bus.board_pasengers(30)

# print(bus)
# print(get_bus(fleet, 4))

try:
    bus = get_bus(fleet, 4)
except BusNotFoundException as e:
    print(e)
