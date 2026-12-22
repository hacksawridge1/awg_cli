import json

class PeerExists(Exception):
    def __init__(self, user_name: str) -> None:
        super().__init__(f"Пользователь {user_name} уже существует")

class PeerNotExists(Exception): 
    def __init__(self, user_name) -> None:
        super().__init__(f"Пользователь с именем {user_name} не зарегистрирован")

class MultiplePeersWithSameName(Exception):
    def __init__(self, name: str, users: list) -> None:
        res = f"Обнаружено несколько пользователей с одинаковым именем ({name}):\n"
        for user in users:
            res += f"{json.dumps(user, indent=2)}\n"
        super().__init__(res)
        
class IfaceNotExists(Exception):
    def __init__(self, iface: str) -> None:
        super().__init__(f"Интерфейс {iface} не существует")

class PeerSetupError(Exception):
    def __init__(self, peer_name: str, reason: str) -> None:
        super().__init__(f"Невозможно добавить пира {peer_name}: {reason}")
