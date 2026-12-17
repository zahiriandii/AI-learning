from bus_app.models import BusCreateUpdateDTO, BusNotFoundError
from bus_app.repository import InMemoryBusRepository
from bus_app.service import BusService


def main() -> None:
    service = BusService(InMemoryBusRepository())

    bus_1 = service.create(
        BusCreateUpdateDTO(bus_name="Mercedes", plate_number="KU-1234-AB")
    )
    bus_2 = service.create(BusCreateUpdateDTO(bus_name="MAN", plate_number="01-111-AZ"))
    bus_3 = service.create(
        BusCreateUpdateDTO(bus_name="Setra", plate_number="KU-3333-AZ")
    )

    # update bus_2
    service.update(
        bus_2.bus_id,
        BusCreateUpdateDTO(bus_name="MAN Explorer", plate_number="01-111-AZ"),
    )

    # service.delete(bus_id=1)

    # service.get_by_id(1)
    print(service.get_all())


if __name__ == "__main__":
    main()
