from typing import List

class UserManager:
    def __init__(self):
        self.users = {}

    def add_user(self, username, email):
        if username in self.users:
            raise ValueError('User already exists')
        self.users[username] = email
        return True

    def get_user(self, username):
        return self.users.get(username)

class ItemDatabase:
    def __init__(self):
        pass

    def get(self, item: str) -> float:
        pass

class ShoppingCart:
    def __init__(self, max_size: int) -> None:
        self.max_size = max_size
        self.items: List[str] = []

    def add(self, item: str):
        if self.size() > self.max_size:
            raise OverflowError('You can not apply more items')
        self.items.append(item)

    def size(self) -> int:
        return len(self.items)

    def get_items(self) -> List[str]:
        return self.items

    def get_total_price(self, price_map: dict):
        total_price = 0
        for item in self.items:
            total_price += price_map.get(item)
        return total_price

