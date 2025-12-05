

from abc import ABC, abstractmethod
from typing import Tuple
from discounts.核心 import MembershipType



class DiscountStrategy(ABC):

    @abstractmethod
    def get_discount_percent(self) -> float:
        raise NotImplementedError

    def calculate(self, amount: float) -> Tuple[float, float]:
        if amount < 0:
            raise ValueError("amount must be non-negative / сумма не может быть отрицательной")
        pct = self.get_discount_percent()
        discount_value = round(amount * pct / 100.0, 2)
        final_price = round(amount - discount_value, 2)
        return discount_value, final_price


class PremiumDiscount(DiscountStrategy):
    def get_discount_percent(self) -> float:
        return 20.0


class GoldDiscount(DiscountStrategy):
    def get_discount_percent(self) -> float:
        return 15.0


class SilverDiscount(DiscountStrategy):
    def get_discount_percent(self) -> float:
        return 10.0


class NoDiscount(DiscountStrategy):
    def get_discount_percent(self) -> float:
        return 0.0


def strategy_for_membership(membership: MembershipType) -> DiscountStrategy:
    if membership == MembershipType.PREMIUM:
        return PremiumDiscount()
    if membership == MembershipType.GOLD:
        return GoldDiscount()
    if membership == MembershipType.SILVER:
        return SilverDiscount()
    if membership == MembershipType.NONE:
        return NoDiscount()
    raise ValueError(f"Unknown membership type: {membership}")
