~
from abc import ABC, abstractmethod


class Equipment(ABC):

    @abstractmethod
    def calculate_total_damage(self):
        pass


class Weapon(Equipment):

    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + self.upgrade_level * 10

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể so sánh giữa các trang bị!")
            return False

        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp giữa các trang bị!")
            return None

        ten_moi = f"Fusion({self.name} + {other.name})"

        damage_moi = self.base_damage + other.base_damage

        level_moi = self.upgrade_level + other.upgrade_level

        return Weapon(
            ten_moi,
            damage_moi,
            level_moi
        )


class MagicMixin:

    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"{self.name} đang phát sáng bởi ma thuật!")


class MagicSword(Weapon, MagicMixin):

    def __init__(
            self,
            name,
            base_damage,
            upgrade_level,
            magic_power
    ):
        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):
        return (
            self.base_damage
            + self.upgrade_level * 10
            + self.magic_power
        )


inventory = []


def nhap_so(thong_bao):
    while True:
        try:
            value = int(input(thong_bao))

            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
                continue

            return value

        except:
            print("Vui lòng nhập số!")


def xem_kho():
    print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")

    if len(inventory) == 0:
        print("Kho vũ khí hiện đang trống.")
        return

    print(
        f"{'STT':<5}"
        f"{'Tên vũ khí':<30}"
        f"{'Loại':<15}"
        f"{'Cấp':<10}"
        f"{'Sát thương'}"
    )

    for i, item in enumerate(inventory, start=1):

        loai = type(item).__name__

        print(
            f"{i:<5}"
            f"{item.name:<30}"
            f"{loai:<15}"
            f"{item.upgrade_level:<10}"
            f"{item.calculate_total_damage()}"
        )


def tao_weapon():
    print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")

    ten = input("Nhập tên vũ khí: ").title()

    damage = nhap_so("Nhập sát thương gốc: ")

    level = nhap_so("Nhập cấp cường hóa: ")

    weapon = Weapon(
        ten,
        damage,
        level
    )

    inventory.append(weapon)

    print("\nRèn vũ khí thành công!")
    print(f"Tên: {weapon.name}")
    print(f"Sát thương: {weapon.calculate_total_damage()}")


def tao_magic_sword():
    print("\n--- RÈN KIẾM MA THUẬT ---")

    ten = input("Nhập tên kiếm ma thuật: ").title()

    damage = nhap_so("Nhập sát thương gốc: ")

    level = nhap_so("Nhập cấp cường hóa: ")

    magic = nhap_so("Nhập sức mạnh phép thuật: ")

    sword = MagicSword(
        ten,
        damage,
        level,
        magic
    )

    inventory.append(sword)

    print("\nRèn kiếm ma thuật thành công!")
    print(f"Tên: {sword.name}")
    print(f"Sát thương tổng: {sword.calculate_total_damage()}")


def tham_dinh():
    print("\n--- THẨM ĐỊNH VŨ KHÍ ---")

    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí!")
        return

    vk1 = inventory[0]
    vk2 = inventory[1]

    print(
        f"{vk1.name} : "
        f"{vk1.calculate_total_damage()}"
    )

    print(
        f"{vk2.name} : "
        f"{vk2.calculate_total_damage()}"
    )

    if vk1 > vk2:
        print(f"{vk1.name} mạnh hơn {vk2.name}")

    elif vk2 > vk1:
        print(f"{vk2.name} mạnh hơn {vk1.name}")

    else:
        print("Hai vũ khí ngang sức nhau.")


def dung_hop():
    print("\n--- DUNG HỢP VŨ KHÍ ---")

    if len(inventory) < 2:
        print("Cần ít nhất 2 vũ khí!")
        return

    vk1 = inventory[0]
    vk2 = inventory[1]

    new_weapon = vk1 + vk2

    if new_weapon is None:
        return

    inventory.remove(vk1)
    inventory.remove(vk2)

    inventory.append(new_weapon)

    print("\nDung hợp thành công!")
    print(f"Đã xóa {vk1.name}")
    print(f"Đã xóa {vk2.name}")

    print(f"Vũ khí mới: {new_weapon.name}")
    print(
        f"Sát thương: "
        f"{new_weapon.calculate_total_damage()}"
    )


while True:

    print("\n===== LÒ RÈN VŨ KHÍ =====")
    print("1. Xem kho vũ khí")
    print("2. Rèn Weapon")
    print("3. Rèn MagicSword")
    print("4. Thẩm định")
    print("5. Dung hợp")
    print("6. Thoát")

    lua_chon = input(
        "Chọn chức năng (1-6): "
    )

    if lua_chon == "1":
        xem_kho()

    elif lua_chon == "2":
        tao_weapon()

    elif lua_chon == "3":
        tao_magic_sword()

    elif lua_chon == "4":
        tham_dinh()

    elif lua_chon == "5":
        dung_hop()

    elif lua_chon == "6":
        print(
            "Thoát Lò Rèn. "
            "Hẹn gặp lại Anh hùng!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ!")

