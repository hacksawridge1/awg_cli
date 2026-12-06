import json

class UserExists(Exception):
    def __init__(self, user_name: str) -> None:
        super().__init__(f"Пользователь {user_name} уже существует")

class UserNotExists(Exception): 
    def __init__(self, user_name) -> None:
        super().__init__(f"Пользователь с именем {user_name} не зарегистрирован")

class MultipleUsersWithSameName(Exception):
    def __init__(self, name: str, users: list) -> None:
        res = f"Обнаружено несколько пользователей с одинаковым именем ({name}):\n"
        for user in users:
            res += f"{json.dumps(user, indent=2)}\n"
        super().__init__(res)
