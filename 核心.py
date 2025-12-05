from dataclasses import dataclass
from enum import Enum

class MembershipType(str, Enum):
    PREMIUM = "Premium"
    GOLD = "Gold"
    SILVER = "Silver"
    NONE = "None"

@dataclass(frozen=True)
class Customer:
    id: int
    name: str
    membership: MembershipType

    def display_info(self) -> str:
        return f"Клиент[{self.id}] Имя: {self.name}, Уровень: {self.membership.value}"
