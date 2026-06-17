class CoffeeOrder:

    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price
            print(f"Da them mon {price:,} VNĐ vao {self.table_number}")
        else:
            print("Gia mon khong hop le!")

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
            print(
                f"Da cap nhat VAT cho toan he thong thanh {new_rate * 100:.0f}%"
            )
        else:
            print("Muc VAT khong hop le!")

    def show_order(self):
        print("\n----------------------------")
        print(f"So ban: {self.table_number}")
        print(f"Tien mon an: {self.__total_amount:,.0f} VNĐ")
        print(f"VAT hien tai: {CoffeeOrder.vat_rate * 100:.0f}%")
        print(
            f"Tong thanh toan: {self.calculate_final_bill():,.0f} VNĐ"
        )
        print("----------------------------")


order_table1 = CoffeeOrder("Ban 1")
order_table2 = CoffeeOrder("Ban 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

print("\n=== HOA DON BAN DAU ===")

order_table1.show_order()
order_table2.show_order()

print("\n=== THU TAN CONG HE THONG ===")

try:
    order_table1.total_amount = 0
except AttributeError as e:
    print("Khong the sua tong tien truc tiep!")
    print("Loi:", e)

print(
    f"Tong tien Ban 1 van la: {order_table1.total_amount:,.0f} VNĐ"
)

print("\n=== CAP NHAT VAT TOAN HE THONG ===")

CoffeeOrder.update_vat_rate(0.08)

print(f"Ban 1: {order_table1.vat_rate * 100:.0f}%")
print(f"Ban 2: {order_table2.vat_rate * 100:.0f}%")

print("\n=== HOA DON SAU KHI DOI VAT ===")

order_table1.show_order()
order_table2.show_order()