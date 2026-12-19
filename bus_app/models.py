from dataclasses import dataclass, field
from pydantic import BaseModel, Field, ConfigDict, field_validator


@dataclass
class Bus:
    bus_name: str
    plate_number: str
    bus_id: int | None = None
    seats: list[int] = field(default_factory=list)


class BusCreateUpdateDTO(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    bus_name: str = Field(min_length=1, max_length=50)
    plate_number: str = Field(min_length=1, max_length=50)

    # field validator to change the plate number to uppecase
    @field_validator("plate_number")
    @classmethod
    def convert_plate_to_uppercase(cls, value: str) -> str:
        if value != value.upper():
            return value.upper()


class BusResponseDTO(BaseModel):
    bus_id: int
    bus_name: str = Field(min_length=1, max_length=50)
    plate_number: str = Field(min_length=1, max_length=50)
    seat_count: int


class BusNotFoundError(Exception):
    def __init__(self, bus_id):
        super().__init__(f"Bus with id: {bus_id} not found")
        self.bus_id = bus_id
