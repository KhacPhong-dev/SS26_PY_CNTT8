
from abc import ABC, abstractmethod


class Champion(ABC):
    """Lớp cha đại diện cho một quân cờ"""

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """Tính sát thương kỹ năng"""
        pass

    def get_combat_power(self):
        """Tính chiến lực"""
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        """Nạp chồng toán tử cộng"""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __gt__(self, other):
        """So sánh chiến lực"""
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """Lớp chiến binh"""

    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """Lớp pháp sư"""

    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def nhap_so_nguyen(thong_bao):
    """Nhập số nguyên"""
    while True:
        try:
            return int(input(thong_bao))
        except:
            print("Vui lòng nhập số nguyên!")


def nhap_so_thuc(thong_bao):
    """Nhập số thực"""
    while True:
        try:
            return float(input(thong_bao))
        except:
            print("Vui lòng nhập số hợp lệ!")


def tim_tuong(ds_tuong, ma):
    """Tìm tướng theo mã"""
    for tuong in ds_tuong:
        if tuong.champion_id == ma:
            return tuong
    return None


def hien_thi_ds(ds_tuong):
    """Hiển thị danh sách tướng"""

    print("\n--- DANH SÁCH QUÂN CỜ ---")
    print("-" * 90)

    for tuong in ds_tuong:
        if isinstance(tuong, Warrior):
            he = "Warrior"
            chi_so = f"Armor: {tuong.shield_bonus}"
        else:
            he = "Mage"
            chi_so = f"AP: {tuong.ability_power}"

        print(
            f"{tuong.champion_id} | "
            f"{tuong.name} | "
            f"{he} | "
            f"HP: {tuong.base_hp} | "
            f"ATK: {tuong.base_atk} | "
            f"{chi_so} | "
            f"Chiến lực: {tuong.get_combat_power():.0f}"
        )

    print("-" * 90)


def them_tuong(ds_tuong):
    """Thêm tướng mới"""

    print("1. Warrior")
    print("2. Mage")

    lua_chon = input("Chọn hệ tướng: ")

    ma = input("Nhập mã tướng: ")

    if tim_tuong(ds_tuong, ma):
        print("Mã tướng đã tồn tại!")
        return

    ten = input("Nhập tên tướng: ")
    hp = nhap_so_nguyen("Nhập HP: ")
    atk = nhap_so_nguyen("Nhập ATK: ")

    if lua_chon == "1":
        armor = nhap_so_nguyen("Nhập Armor: ")
        tuong = Warrior(ma, ten, hp, atk, armor)

    elif lua_chon == "2":
        ap = nhap_so_thuc("Nhập Ability Power: ")
        tuong = Mage(ma, ten, hp, atk, ap)

    else:
        print("Hệ tướng không hợp lệ!")
        return

    ds_tuong.append(tuong)

    print("Thêm tướng thành công!")
    print(f"{tuong.name} - Chiến lực: {tuong.get_combat_power():.0f}")


def so_sanh_tuong(ds_tuong):
    """So sánh hai tướng"""

    ma1 = input("Nhập mã tướng thứ nhất: ")
    ma2 = input("Nhập mã tướng thứ hai: ")

    tuong1 = tim_tuong(ds_tuong, ma1)
    tuong2 = tim_tuong(ds_tuong, ma2)

    if tuong1 is None:
        print(f"Mã {ma1} không tồn tại!")
        return

    if tuong2 is None:
        print(f"Mã {ma2} không tồn tại!")
        return

    print(f"{tuong1.name}: {tuong1.get_combat_power():.0f}")
    print(f"{tuong2.name}: {tuong2.get_combat_power():.0f}")

    if tuong1 > tuong2:
        print(f"{tuong1.name} mạnh hơn {tuong2.name}")
    else:
        print(f"{tuong2.name} mạnh hơn hoặc bằng {tuong1.name}")


def tinh_suc_manh_doi_hinh(ds_tuong):
    """Tính tổng chiến lực đội hình"""

    ds_ma = input(
        "Nhập danh sách mã tướng cách nhau bởi dấu phẩy: "
    ).split(",")

    tong = 0

    for ma in ds_ma:
        ma = ma.strip()

        tuong = tim_tuong(ds_tuong, ma)

        if tuong:
            tong = tuong + tong
        else:
            print(f"Mã tướng {ma} không hợp lệ, bỏ qua!")

    print(f"Tổng chiến lực đội hình: {tong:.0f}")


def main():
    """Chương trình chính"""

    ds_tuong = [
        Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        Mage("MAG01", "Rikkei Wizard", 800, 500, 2)
    ]

    while True:
        print("\n===== MENU =====")
        print("1. Hiển thị danh sách tướng")
        print("2. Thêm tướng")
        print("3. So sánh tướng")
        print("4. Tính chiến lực đội hình")
        print("5. Thoát")

        lua_chon = input("Nhập lựa chọn: ")

        if lua_chon == "1":
            hien_thi_ds(ds_tuong)

        elif lua_chon == "2":
            them_tuong(ds_tuong)

        elif lua_chon == "3":
            so_sanh_tuong(ds_tuong)

        elif lua_chon == "4":
            tinh_suc_manh_doi_hinh(ds_tuong)

        elif lua_chon == "5":
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()

