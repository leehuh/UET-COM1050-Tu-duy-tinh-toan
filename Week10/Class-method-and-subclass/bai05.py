class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name: str, price: float):
        self.items.append({"name": name, "price": price})

    def remove_item(self, name: str):
        for i, item in enumerate(self.items):
            if item["name"] == name:
                self.items.pop(i)
                print(f"Da xoa san pham '{name}'.")
                return
        print(f"Khong tim thay san pham '{name}'.")

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def total_price(self) -> float:
        return sum(item["price"] for item in self.items)

    def show_items(self):
        if self.is_empty():
            print("Gio hang rong.")
        else:
            for item in self.items:
                print(f"- {item['name']}: {item['price']}")

    def clear_cart(self):
        self.items.clear()
        print("Da xoa toan bo gio hang.")

cart = ShoppingCart()
while True:
    print("\n2. Them SP | 3. Xoa SP | 4. Kiem tra rong | 5. Tong tien | 6. Hien thi | 7. Xoa het")
    choice = input("Nhap lua chon (2-7): ").strip()

    if choice == "2":
        name = input("Ten san pham: ").strip()
        price = float(input("Gia san pham: "))
        cart.add_item(name, price)
    elif choice == "3":
        name = input("Ten san pham can xoa: ").strip()
        cart.remove_item(name)
    elif choice == "4":
        print("Gio hang rong" if cart.is_empty() else "Gio hang khong rong")
    elif choice == "5":
        print(f"Tong tien: {cart.total_price():.2f}")
    elif choice == "6":
        cart.show_items()
    elif choice == "7":
        cart.clear_cart()
    else:
        print("Lua chon khong hop le.")

    if input("Có muốn thoát khỏi chương trình không? ").strip().lower() == "yes":
        break