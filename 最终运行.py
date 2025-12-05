from discounts.核心 import Customer, MembershipType
from discounts.strategy import strategy_for_membership

def show_demo():
    # 构造几个示例客户
    customers = [
        Customer(id=1, name="Алина", membership=MembershipType.PREMIUM),
        Customer(id=2, name="Игорь", membership=MembershipType.GOLD),
        Customer(id=3, name="Саяна", membership=MembershipType.SILVER),
        Customer(id=4, name="Мария", membership=MembershipType.NONE),
    ]
    service_amount = 5000.0
    print(f"示例服务金额: {service_amount}\n")

    # 遍历客户，计算并打印结果
    for c in customers:
        strat = strategy_for_membership(c.membership)
        discount_value, final_price = strat.calculate(service_amount)
        print(
            f"{c.display_info()} | 折扣: {strat.get_discount_percent()}% "
            f"({discount_value}) | 最终价格: {final_price}"
        )

if __name__ == "__main__":
    show_demo()
