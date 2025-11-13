"""
Item and Inventory system demonstrating OOP concepts:
- INHERITANCE: Item hierarchy with different item types
- COMPOSITION: Inventory HAS-A collection of Items
- ENCAPSULATION: Private inventory management
- DECORATOR PATTERN: Equipment that modifies character stats
"""

from abc import ABC, abstractmethod
from typing import List, Optional, TYPE_CHECKING
from enum import Enum

if TYPE_CHECKING:
    from game.character import Character


class ItemType(Enum):
    """
    Enumeration for item types
    OOP Concept: ENUMERATION - Type safety
    """
    WEAPON = "weapon"
    ARMOR = "armor"
    POTION = "potion"
    ACCESSORY = "accessory"


class Item(ABC):
    """
    Abstract base class for all items
    OOP Concepts: ABSTRACTION, INHERITANCE, ENCAPSULATION
    """

    def __init__(self, name: str, description: str, item_type: ItemType):
        """
        Constructor demonstrating ENCAPSULATION
        """
        self._name = name
        self._description = description
        self._item_type = item_type

    @property
    def name(self) -> str:
        """Getter - ENCAPSULATION"""
        return self._name

    @property
    def description(self) -> str:
        """Getter - ENCAPSULATION"""
        return self._description

    @property
    def item_type(self) -> ItemType:
        """Getter - ENCAPSULATION"""
        return self._item_type

    @abstractmethod
    def use(self, character: 'Character') -> str:
        """
        Abstract method for using item
        OOP Concept: ABSTRACTION, POLYMORPHISM
        """
        pass

    def __str__(self) -> str:
        """
        String representation
        OOP Concept: OPERATOR OVERLOADING
        """
        return f"{self._name} - {self._description}"


class Potion(Item):
    """
    Potion class - consumable item
    OOP Concept: INHERITANCE, POLYMORPHISM
    """

    def __init__(self, name: str, heal_amount: int):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__(name, f"Restores {heal_amount} HP", ItemType.POTION)
        self._heal_amount = heal_amount

    def use(self, character: 'Character') -> str:
        """
        Override use method - POLYMORPHISM
        """
        character.heal(self._heal_amount)
        return f"💊 {character.name} used {self._name} and restored {self._heal_amount} HP!"


class Equipment(Item):
    """
    Base class for equippable items
    OOP Concept: INHERITANCE, DECORATOR PATTERN (modifies character stats)
    """

    def __init__(self, name: str, description: str, item_type: ItemType,
                 attack_bonus: int = 0, defense_bonus: int = 0, hp_bonus: int = 0):
        """
        Constructor demonstrating INHERITANCE and COMPOSITION
        """
        super().__init__(name, description, item_type)
        self._attack_bonus = attack_bonus
        self._defense_bonus = defense_bonus
        self._hp_bonus = hp_bonus

    @property
    def attack_bonus(self) -> int:
        """Getter - ENCAPSULATION"""
        return self._attack_bonus

    @property
    def defense_bonus(self) -> int:
        """Getter - ENCAPSULATION"""
        return self._defense_bonus

    @property
    def hp_bonus(self) -> int:
        """Getter - ENCAPSULATION"""
        return self._hp_bonus

    def use(self, character: 'Character') -> str:
        """
        Equipment is equipped, not consumed
        OOP Concept: POLYMORPHISM
        """
        return f"⚔️ {self._name} equipped!"

    def __str__(self) -> str:
        """
        String representation showing bonuses
        OOP Concept: OPERATOR OVERLOADING, METHOD OVERRIDING
        """
        bonuses = []
        if self._attack_bonus > 0:
            bonuses.append(f"+{self._attack_bonus} ATK")
        if self._defense_bonus > 0:
            bonuses.append(f"+{self._defense_bonus} DEF")
        if self._hp_bonus > 0:
            bonuses.append(f"+{self._hp_bonus} HP")

        bonus_str = ", ".join(bonuses) if bonuses else "No bonuses"
        return f"{self._name} ({bonus_str}) - {self._description}"


class Weapon(Equipment):
    """
    Weapon class
    OOP Concept: INHERITANCE (multi-level: Weapon -> Equipment -> Item)
    """

    def __init__(self, name: str, attack_bonus: int):
        """
        Constructor demonstrating MULTI-LEVEL INHERITANCE
        """
        super().__init__(name, f"A weapon with +{attack_bonus} attack", ItemType.WEAPON,
                         attack_bonus=attack_bonus)


class Armor(Equipment):
    """
    Armor class
    OOP Concept: INHERITANCE (multi-level: Armor -> Equipment -> Item)
    """

    def __init__(self, name: str, defense_bonus: int, hp_bonus: int = 0):
        """
        Constructor demonstrating MULTI-LEVEL INHERITANCE
        """
        super().__init__(name, f"Armor with +{defense_bonus} defense", ItemType.ARMOR,
                         defense_bonus=defense_bonus, hp_bonus=hp_bonus)


class Inventory:
    """
    Inventory class managing items
    OOP Concepts: COMPOSITION (HAS-A relationship), ENCAPSULATION
    """

    def __init__(self, max_size: int = 20):
        """
        Constructor demonstrating ENCAPSULATION
        """
        self._items: List[Item] = []  # COMPOSITION: Inventory HAS-A list of Items
        self._max_size = max_size

    @property
    def items(self) -> List[Item]:
        """
        Getter returning copy of items list
        OOP Concept: ENCAPSULATION - Controlled access
        """
        return self._items.copy()

    @property
    def size(self) -> int:
        """
        Get current inventory size
        OOP Concept: ENCAPSULATION
        """
        return len(self._items)

    def add_item(self, item: Item) -> bool:
        """
        Add item to inventory
        OOP Concept: ENCAPSULATION - Controlled modification
        """
        if len(self._items) < self._max_size:
            self._items.append(item)
            print(f"✅ Added {item.name} to inventory!")
            return True
        else:
            print(f"❌ Inventory full! Cannot add {item.name}")
            return False

    def remove_item(self, item: Item) -> bool:
        """
        Remove item from inventory
        OOP Concept: ENCAPSULATION - Controlled modification
        """
        if item in self._items:
            self._items.remove(item)
            return True
        return False

    def remove_item_by_index(self, index: int) -> Optional[Item]:
        """
        Remove item by index
        OOP Concept: ENCAPSULATION
        """
        if 0 <= index < len(self._items):
            return self._items.pop(index)
        return None

    def get_item(self, index: int) -> Optional[Item]:
        """
        Get item by index without removing
        OOP Concept: ENCAPSULATION
        """
        if 0 <= index < len(self._items):
            return self._items[index]
        return None

    def get_items_by_type(self, item_type: ItemType) -> List[Item]:
        """
        Get all items of a specific type
        OOP Concept: ENCAPSULATION - Filtered access
        """
        return [item for item in self._items if item.item_type == item_type]

    def display_inventory(self):
        """
        Display all items in inventory
        OOP Concept: ENCAPSULATION - Presentation layer
        """
        if not self._items:
            print("🎒 Inventory is empty!")
            return

        print(f"\n🎒 Inventory ({len(self._items)}/{self._max_size}):")
        for i, item in enumerate(self._items):
            print(f"  {i + 1}. {item}")

    def __len__(self) -> int:
        """
        Length operator overload
        OOP Concept: OPERATOR OVERLOADING
        """
        return len(self._items)

    def __str__(self) -> str:
        """
        String representation
        OOP Concept: OPERATOR OVERLOADING
        """
        return f"Inventory ({len(self._items)}/{self._max_size} items)"


class ItemFactory:
    """
    Factory for creating items
    OOP Concept: FACTORY PATTERN
    """

    @staticmethod
    def create_health_potion() -> Potion:
        """Create health potion - FACTORY PATTERN"""
        return Potion("Health Potion", 50)

    @staticmethod
    def create_super_potion() -> Potion:
        """Create super potion - FACTORY PATTERN"""
        return Potion("Super Potion", 100)

    @staticmethod
    def create_iron_sword() -> Weapon:
        """Create iron sword - FACTORY PATTERN"""
        return Weapon("Iron Sword", attack_bonus=10)

    @staticmethod
    def create_steel_sword() -> Weapon:
        """Create steel sword - FACTORY PATTERN"""
        return Weapon("Steel Sword", attack_bonus=20)

    @staticmethod
    def create_excalibur() -> Weapon:
        """Create legendary sword - FACTORY PATTERN"""
        return Weapon("Excalibur", attack_bonus=50)

    @staticmethod
    def create_leather_armor() -> Armor:
        """Create leather armor - FACTORY PATTERN"""
        return Armor("Leather Armor", defense_bonus=5, hp_bonus=20)

    @staticmethod
    def create_chain_mail() -> Armor:
        """Create chain mail - FACTORY PATTERN"""
        return Armor("Chain Mail", defense_bonus=15, hp_bonus=50)

    @staticmethod
    def create_dragon_armor() -> Armor:
        """Create dragon armor - FACTORY PATTERN"""
        return Armor("Dragon Scale Armor", defense_bonus=30, hp_bonus=100)
