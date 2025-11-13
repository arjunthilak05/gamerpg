"""
Character classes demonstrating OOP concepts:
- INHERITANCE: All character classes inherit from Character base class
- POLYMORPHISM: Each character overrides attack() and special_ability()
- ENCAPSULATION: Private attributes with getters/setters
- ABSTRACTION: Abstract methods that must be implemented by subclasses
"""

from abc import ABC, abstractmethod
from typing import Optional
import random


class Character(ABC):
    """
    Abstract Base Class for all characters
    OOP Concepts: ABSTRACTION, ENCAPSULATION, INHERITANCE
    """

    def __init__(self, name: str, max_hp: int, attack_power: int, defense: int):
        """
        Constructor demonstrating ENCAPSULATION with private attributes
        """
        self._name = name  # Private attribute (Encapsulation)
        self._max_hp = max_hp
        self._current_hp = max_hp
        self._attack_power = attack_power
        self._defense = defense
        self._level = 1
        self._experience = 0
        self._is_alive = True

    # ENCAPSULATION: Getters and setters for controlled access
    @property
    def name(self) -> str:
        """Getter for name - ENCAPSULATION"""
        return self._name

    @property
    def current_hp(self) -> int:
        """Getter for current HP - ENCAPSULATION"""
        return self._current_hp

    @property
    def max_hp(self) -> int:
        """Getter for max HP - ENCAPSULATION"""
        return self._max_hp

    @property
    def is_alive(self) -> bool:
        """Getter for alive status - ENCAPSULATION"""
        return self._is_alive

    @property
    def level(self) -> int:
        """Getter for level - ENCAPSULATION"""
        return self._level

    @property
    def attack_power(self) -> int:
        """Getter for attack power - ENCAPSULATION"""
        return self._attack_power

    @property
    def defense(self) -> int:
        """Getter for defense - ENCAPSULATION"""
        return self._defense

    def take_damage(self, damage: int) -> int:
        """
        Method to handle damage with defense calculation
        OOP Concept: ENCAPSULATION - Internal state management
        """
        actual_damage = max(0, damage - self._defense)
        self._current_hp -= actual_damage

        if self._current_hp <= 0:
            self._current_hp = 0
            self._is_alive = False

        return actual_damage

    def heal(self, amount: int):
        """
        Heal the character
        OOP Concept: ENCAPSULATION - Controlled state modification
        """
        self._current_hp = min(self._current_hp + amount, self._max_hp)
        if self._current_hp > 0:
            self._is_alive = True

    def gain_experience(self, exp: int):
        """
        Add experience and level up if needed
        OOP Concept: ENCAPSULATION - Internal logic management
        """
        self._experience += exp
        exp_needed = self._level * 100

        if self._experience >= exp_needed:
            self._level_up()

    def _level_up(self):
        """
        Private method for leveling up
        OOP Concept: ENCAPSULATION - Private helper method
        """
        self._level += 1
        self._max_hp += 20
        self._current_hp = self._max_hp
        self._attack_power += 5
        self._defense += 2
        print(f"\n🎉 {self._name} leveled up to level {self._level}!")

    @abstractmethod
    def attack(self, target: 'Character') -> int:
        """
        Abstract method - must be implemented by subclasses
        OOP Concept: ABSTRACTION, POLYMORPHISM
        """
        pass

    @abstractmethod
    def special_ability(self, target: Optional['Character'] = None) -> str:
        """
        Abstract method for special ability
        OOP Concept: ABSTRACTION, POLYMORPHISM
        """
        pass

    def get_stats(self) -> str:
        """
        Get character statistics
        OOP Concept: ENCAPSULATION - Controlled data access
        """
        return (f"{self._name} (Lv.{self._level}) | "
                f"HP: {self._current_hp}/{self._max_hp} | "
                f"ATK: {self._attack_power} | DEF: {self._defense}")

    def __str__(self) -> str:
        """
        String representation
        OOP Concept: OPERATOR OVERLOADING
        """
        return self.get_stats()


class Warrior(Character):
    """
    Warrior class - tank with high HP and defense
    OOP Concepts: INHERITANCE, POLYMORPHISM, METHOD OVERRIDING
    """

    def __init__(self, name: str):
        """
        Constructor demonstrating INHERITANCE - calling parent constructor
        """
        super().__init__(name, max_hp=150, attack_power=20, defense=10)
        self._rage = 0  # Warrior-specific attribute (ENCAPSULATION)

    def attack(self, target: Character) -> int:
        """
        Override attack method - POLYMORPHISM
        Warrior's basic attack builds rage
        """
        damage = self._attack_power + random.randint(0, 5)
        actual_damage = target.take_damage(damage)
        self._rage = min(100, self._rage + 10)

        print(f"⚔️  {self._name} slashes {target.name} for {actual_damage} damage! (Rage: {self._rage})")
        return actual_damage

    def special_ability(self, target: Optional[Character] = None) -> str:
        """
        Override special ability - POLYMORPHISM
        Warrior's Berserk: Powerful attack consuming rage
        """
        if self._rage >= 50 and target:
            damage = int(self._attack_power * 2.5)
            actual_damage = target.take_damage(damage)
            self._rage = 0
            return f"💥 {self._name} goes BERSERK! Deals {actual_damage} massive damage to {target.name}!"
        return f"❌ {self._name} needs 50 rage for Berserk! (Current: {self._rage})"


class Mage(Character):
    """
    Mage class - high damage, low HP, uses mana
    OOP Concepts: INHERITANCE, POLYMORPHISM, METHOD OVERRIDING
    """

    def __init__(self, name: str):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__(name, max_hp=80, attack_power=30, defense=3)
        self._max_mana = 100
        self._current_mana = 100  # Mage-specific attribute (ENCAPSULATION)

    @property
    def current_mana(self) -> int:
        """Getter for mana - ENCAPSULATION"""
        return self._current_mana

    def attack(self, target: Character) -> int:
        """
        Override attack method - POLYMORPHISM
        Mage's magic missile attack
        """
        if self._current_mana >= 10:
            damage = self._attack_power + random.randint(5, 15)
            actual_damage = target.take_damage(damage)
            self._current_mana -= 10

            print(f"✨ {self._name} casts Magic Missile at {target.name} for {actual_damage} damage! (Mana: {self._current_mana})")
            return actual_damage
        else:
            # Basic staff attack when out of mana
            damage = 5
            actual_damage = target.take_damage(damage)
            print(f"🔮 {self._name} whacks {target.name} with staff for {actual_damage} damage! (Out of mana)")
            return actual_damage

    def special_ability(self, target: Optional[Character] = None) -> str:
        """
        Override special ability - POLYMORPHISM
        Mage's Fireball: Area damage spell
        """
        if self._current_mana >= 40 and target:
            damage = int(self._attack_power * 2)
            actual_damage = target.take_damage(damage)
            self._current_mana -= 40
            return f"🔥 {self._name} casts FIREBALL! Deals {actual_damage} burning damage to {target.name}!"
        return f"❌ {self._name} needs 40 mana for Fireball! (Current: {self._current_mana})"

    def regenerate_mana(self):
        """
        Mage-specific method to regenerate mana
        OOP Concept: CLASS-SPECIFIC BEHAVIOR
        """
        self._current_mana = min(self._max_mana, self._current_mana + 20)


class Rogue(Character):
    """
    Rogue class - high crit chance, evasion, stealth
    OOP Concepts: INHERITANCE, POLYMORPHISM, METHOD OVERRIDING
    """

    def __init__(self, name: str):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__(name, max_hp=100, attack_power=25, defense=5)
        self._stealth = False  # Rogue-specific attribute (ENCAPSULATION)
        self._combo_points = 0

    def attack(self, target: Character) -> int:
        """
        Override attack method - POLYMORPHISM
        Rogue's attack with critical hit chance
        """
        # High crit chance
        is_crit = random.random() < 0.35

        if is_crit:
            damage = int(self._attack_power * 2) + random.randint(0, 10)
            print(f"💀 CRITICAL HIT! ", end="")
        else:
            damage = self._attack_power + random.randint(0, 8)

        # Bonus damage from stealth
        if self._stealth:
            damage = int(damage * 1.5)
            print(f"🌑 STEALTH ATTACK! ", end="")
            self._stealth = False

        actual_damage = target.take_damage(damage)
        self._combo_points = min(5, self._combo_points + 1)

        print(f"🗡️  {self._name} backstabs {target.name} for {actual_damage} damage! (Combo: {self._combo_points})")
        return actual_damage

    def special_ability(self, target: Optional[Character] = None) -> str:
        """
        Override special ability - POLYMORPHISM
        Rogue's Eviscerate: Finisher move using combo points
        """
        if self._combo_points >= 3 and target:
            damage = self._attack_power * self._combo_points
            actual_damage = target.take_damage(damage)
            points_used = self._combo_points
            self._combo_points = 0
            return f"⚡ {self._name} EVISCERATES {target.name} with {points_used} combo points! Deals {actual_damage} damage!"
        return f"❌ {self._name} needs 3+ combo points for Eviscerate! (Current: {self._combo_points})"

    def enter_stealth(self):
        """
        Rogue-specific method to enter stealth
        OOP Concept: CLASS-SPECIFIC BEHAVIOR
        """
        self._stealth = True
        print(f"🌑 {self._name} enters stealth...")
