class IfaceNotExists(Exception):
    def __init__(self, iface: str) -> None:
        super().__init__(f"Интерфейс {iface} не существует")
