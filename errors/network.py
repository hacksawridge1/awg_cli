class AddressOverflowException(Exception):
    def __init__(self):
        super().__init__("Выданы все возможные адреса")
