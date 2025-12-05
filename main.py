import argparse
from typing import List
from discounts.fileio import CustomerFileIO
from discounts.strategy import strategy_for_membership
from discounts.核心 import Customer, MembershipType


def demo_price_for_service(customers: List[Customer], service_amount: float = 5000.0) -> None:
    print(f"Пример суммы услуги: {service_amount}")
    for c in customers:
        strat = strategy_for_membership(c.membership)
        discount_value, final_price = strat.calculate(service_amount)
        print(
            f"{c.display_info()} | Скидка: {strat.get_discount_percent()}% "
            f"({discount_value}) | Итог: {final_price}"
        )

def input_customer() -> Customer:
    cid_text = input("id: ").strip()
    try:
        cid = int(cid_text)
    except ValueError:
        raise ValueError("id must be integer")
    name = input("Имя: ").strip()
    raw = input("Уровень членства (Premium/Gold/Silver/None): ").strip().capitalize()
    if raw not in MembershipType._value2member_map_:
        raise ValueError("Unknown membership type")
    membership = MembershipType(raw)
    return Customer(id=cid, name=name, membership=membership)

def main():
    parser = argparse.ArgumentParser(description="Discounts demo")
    parser.add_argument("--csv", default="customers.csv", help="path to customers CSV")
    parser.add_argument("--amount", type=float, default=5000.0, help="service amount")
    parser.add_argument("--interactive", action="store_true", help="input one test customer interactively")
    args = parser.parse_args()

    try:
        customers = CustomerFileIO.load_csv(args.csv)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    demo_price_for_service(customers, service_amount=args.amount)

    if args.interactive:
        try:
            c = input_customer()
            strat = strategy_for_membership(c.membership)
            d, f = strat.calculate(args.amount)
            print(f"Result: {c.display_info()} | Скидка: {strat.get_discount_percent()}% ({d}) | Итог: {f}")
        except Exception as e:
            print(f"Input error: {e}")

if __name__ == "__main__":
    main()
