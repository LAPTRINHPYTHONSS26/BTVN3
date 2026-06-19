from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, hp, atk):
        # Xử lý Bẫy 2: Giá trị <= 0 thì về 100
        self.champion_id = champion_id
        self.name = name
        self.hp = 100 if hp <= 0 else hp
        self.base_atk = 100 if atk <= 0 else atk

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        # Cho phép cộng 2 tướng hoặc cộng 1 tướng với 1 số
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        return self.get_combat_power() + other

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, hp, atk, shield_bonus):
        super().__init__(champion_id, name, hp, atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, hp, atk, ability_power):
        super().__init__(champion_id, name, hp, atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

# Gợi ý cách xử lý Bẫy 3 (Tìm kiếm trong bể tướng):
def find_champion(champion_pool, cid):
    for champ in champion_pool:
        if champ.champion_id == cid:
            return champ
    return None