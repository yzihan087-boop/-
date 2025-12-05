

import csv
from typing import List
from discounts.核心 import Customer, MembershipType




class CustomerFileIO:

    @staticmethod
    def load_csv(path: str, encoding: str = "utf-8") -> List[Customer]:
        customers: List[Customer] = []
        with open(path, newline="", encoding=encoding) as f:
            reader = csv.DictReader(f)
            required = {"id", "name", "membership"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("CSV missing required columns")
            for row in reader:
                # Проверка id
                try:
                    cid = int(row["id"])
                except Exception:
                    raise ValueError(f"Invalid id value: {row.get('id')}")
                name = (row.get("name") or "").strip()
                raw_membership = (row.get("membership") or "").strip()
                # Нормализация: допустим ввод разного регистра
                normalized = raw_membership.capitalize()
                if normalized not in MembershipType._value2member_map_:
                    raise ValueError(f"Unknown membership '{raw_membership}' for id {cid}")
                membership = MembershipType(normalized)
                customers.append(Customer(id=cid, name=name, membership=membership))
        return customers

    @staticmethod
    def save_csv(path: str, customers: List[Customer], encoding: str = "utf-8") -> None:

        with open(path, "w", newline="", encoding=encoding) as f:
            writer = csv.DictWriter(f, fieldnames=["id", "name", "membership"])
            writer.writeheader()
            for c in customers:
                writer.writerow({"id": c.id, "name": c.name, "membership": c.membership.value})
