"""
Enemy classes demonstrating OOP concepts:
- INHERITANCE: All enemies inherit from Enemy base class
- POLYMORPHISM: Each enemy has unique behavior
- STRATEGY PATTERN: Different AI behaviors
- FACTORY PATTERN: Enemy creation
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
import random

if TYPE_CHECKING:
    from game.character import Character


class AIStrategy(ABC):
    """
    Abstract Strategy for Enemy AI
    OOP Concept: STRATEGY PATTERN - Different algorithms for enemy behavior
    """

    @abstractmethod
    def choose_action(self, enemy: 'Enemy', target: 'Character') -> str:
        """
        Choose an action for the enemy
        OOP Concept: ABSTRACTION
        """
        pass


class AggressiveAI(AIStrategy):
    """
    Aggressive AI - always attacks
    OOP Concept: STRATEGY PATTERN implementation
    """

    def choose_action(self, enemy: 'Enemy', target: 'Character') -> str:
        """
        Implementation of aggressive strategy
        OOP Concept: POLYMORPHISM - Method override
        """
        return "attack"


class DefensiveAI(AIStrategy):
    """
    Defensive AI - heals when low on health
    OOP Concept: STRATEGY PATTERN implementation
    """

    def choose_action(self, enemy: 'Enemy', target: 'Character') -> str:
        """
        Implementation of defensive strategy
        OOP Concept: POLYMORPHISM - Method override
        """
        if enemy.current_hp < enemy.max_hp * 0.3:
            return "heal"
        return "attack"


class TacticalAI(AIStrategy):
    """
    Tactical AI - uses special abilities strategically
    OOP Concept: STRATEGY PATTERN implementation
    """

    def choose_action(self, enemy: 'Enemy', target: 'Character') -> str:
        """
        Implementation of tactical strategy
        OOP Concept: POLYMORPHISM - Method override
        """
        if target.current_hp < target.max_hp * 0.4 and random.random() < 0.7:
            return "special"
        elif enemy.current_hp < enemy.max_hp * 0.5:
            return "heal"
        return "attack"


class Enemy(ABC):
    """
    Base Enemy class
    OOP Concepts: ABSTRACTION, INHERITANCE, ENCAPSULATION, COMPOSITION
    """

    def __init__(self, name: str, max_hp: int, attack_power: int, defense: int, ai_strategy: AIStrategy):
        """
        Constructor demonstrating ENCAPSULATION and COMPOSITION
        """
        self._name = name
        self._max_hp = max_hp
        self._current_hp = max_hp
        self._attack_power = attack_power
        self._defense = defense
        self._ai_strategy = ai_strategy  # COMPOSITION: Enemy HAS-A AIStrategy
        self._is_alive = True
        self._exp_reward = max_hp // 2

    # ENCAPSULATION: Property decorators for controlled access
    @property
    def name(self) -> str:
        return self._name

    @property
    def current_hp(self) -> int:
        return self._current_hp

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @property
    def attack_power(self) -> int:
        return self._attack_power

    @property
    def defense(self) -> int:
        return self._defense

    @property
    def is_alive(self) -> bool:
        return self._is_alive

    @property
    def exp_reward(self) -> int:
        return self._exp_reward

    def take_damage(self, damage: int) -> int:
        """
        Handle damage calculation
        OOP Concept: ENCAPSULATION
        """
        actual_damage = max(0, damage - self._defense)
        self._current_hp -= actual_damage

        if self._current_hp <= 0:
            self._current_hp = 0
            self._is_alive = False

        return actual_damage

    def heal(self, amount: int):
        """
        Heal the enemy
        OOP Concept: ENCAPSULATION
        """
        healed = min(amount, self._max_hp - self._current_hp)
        self._current_hp = min(self._current_hp + amount, self._max_hp)
        print(f"🩹 {self._name} heals for {healed} HP!")

    def decide_action(self, target: 'Character') -> str:
        """
        Use AI strategy to decide action
        OOP Concept: STRATEGY PATTERN - delegates decision to strategy object
        """
        return self._ai_strategy.choose_action(self, target)

    @abstractmethod
    def attack(self, target: 'Character') -> int:
        """
        Abstract attack method
        OOP Concept: ABSTRACTION, POLYMORPHISM
        """
        pass

    @abstractmethod
    def special_ability(self, target: 'Character') -> str:
        """
        Abstract special ability method
        OOP Concept: ABSTRACTION, POLYMORPHISM
        """
        pass

    def get_stats(self) -> str:
        """
        Get enemy statistics
        OOP Concept: ENCAPSULATION
        """
        return f"{self._name} | HP: {self._current_hp}/{self._max_hp} | ATK: {self._attack_power} | DEF: {self._defense}"

    def __str__(self) -> str:
        """
        String representation
        OOP Concept: OPERATOR OVERLOADING
        """
        return self.get_stats()


class Goblin(Enemy):
    """
    Goblin enemy - weak but quick
    OOP Concept: INHERITANCE, POLYMORPHISM
    """

    def __init__(self):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__("Goblin", max_hp=50, attack_power=12, defense=2, ai_strategy=AggressiveAI())

    def attack(self, target: 'Character') -> int:
        """
        Override attack method - POLYMORPHISM
        """
        damage = self._attack_power + random.randint(0, 5)
        actual_damage = target.take_damage(damage)
        print(f"👹 {self._name} strikes {target.name} for {actual_damage} damage!")
        return actual_damage

    def special_ability(self, target: 'Character') -> str:
        """
        Override special ability - POLYMORPHISM
        """
        damage = int(self._attack_power * 1.5)
        actual_damage = target.take_damage(damage)
        return f"👹 {self._name} does a quick double-strike on {target.name} for {actual_damage} damage!"


class Orc(Enemy):
    """
    Orc enemy - strong and defensive
    OOP Concept: INHERITANCE, POLYMORPHISM
    """

    def __init__(self):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__("Orc Warrior", max_hp=100, attack_power=18, defense=8, ai_strategy=DefensiveAI())

    def attack(self, target: 'Character') -> int:
        """
        Override attack method - POLYMORPHISM
        """
        damage = self._attack_power + random.randint(0, 8)
        actual_damage = target.take_damage(damage)
        print(f"👺 {self._name} smashes {target.name} for {actual_damage} damage!")
        return actual_damage

    def special_ability(self, target: 'Character') -> str:
        """
        Override special ability - POLYMORPHISM
        """
        damage = int(self._attack_power * 2)
        actual_damage = target.take_damage(damage)
        return f"👺 {self._name} uses CRUSHING BLOW on {target.name} for {actual_damage} damage!"


class DarkMage(Enemy):
    """
    Dark Mage enemy - uses magic attacks
    OOP Concept: INHERITANCE, POLYMORPHISM
    """

    def __init__(self):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__("Dark Mage", max_hp=70, attack_power=25, defense=4, ai_strategy=TacticalAI())

    def attack(self, target: 'Character') -> int:
        """
        Override attack method - POLYMORPHISM
        """
        damage = self._attack_power + random.randint(5, 12)
        actual_damage = target.take_damage(damage)
        print(f"🧙 {self._name} casts dark bolt at {target.name} for {actual_damage} damage!")
        return actual_damage

    def special_ability(self, target: 'Character') -> str:
        """
        Override special ability - POLYMORPHISM
        """
        damage = int(self._attack_power * 1.8)
        actual_damage = target.take_damage(damage)
        return f"🧙 {self._name} casts SHADOW CURSE on {target.name} for {actual_damage} damage!"


class Dragon(Enemy):
    """
    Dragon boss - powerful enemy
    OOP Concept: INHERITANCE, POLYMORPHISM
    """

    def __init__(self):
        """
        Constructor demonstrating INHERITANCE
        """
        super().__init__("Dragon", max_hp=200, attack_power=35, defense=15, ai_strategy=TacticalAI())
        self._exp_reward = 500  # Override exp reward for boss

    def attack(self, target: 'Character') -> int:
        """
        Override attack method - POLYMORPHISM
        """
        damage = self._attack_power + random.randint(5, 15)
        actual_damage = target.take_damage(damage)
        print(f"🐉 {self._name} claws {target.name} for {actual_damage} damage!")
        return actual_damage

    def special_ability(self, target: 'Character') -> str:
        """
        Override special ability - POLYMORPHISM
        """
        damage = int(self._attack_power * 2.5)
        actual_damage = target.take_damage(damage)
        return f"🐉 {self._name} breathes FIRE at {target.name} for {actual_damage} massive damage!"


class EnemyFactory:
    """
    Factory class for creating enemies
    OOP Concept: FACTORY PATTERN - Creational design pattern
    """

    @staticmethod
    def create_enemy(enemy_type: str) -> Enemy:
        """
        Create enemy based on type
        OOP Concept: FACTORY PATTERN - Centralizes object creation
        """
        enemies = {
            "goblin": Goblin,
            "orc": Orc,
            "dark_mage": DarkMage,
            "dragon": Dragon
        }

        enemy_class = enemies.get(enemy_type.lower())
        if enemy_class:
            return enemy_class()
        else:
            return Goblin()  # Default to goblin

    @staticmethod
    def create_random_enemy(difficulty: int = 1) -> Enemy:
        """
        Create random enemy based on difficulty
        OOP Concept: FACTORY PATTERN
        """
        if difficulty <= 2:
            return random.choice([Goblin(), Goblin(), Orc()])
        elif difficulty <= 4:
            return random.choice([Goblin(), Orc(), DarkMage()])
        else:
            return random.choice([Orc(), DarkMage(), DarkMage()])

    @staticmethod
    def create_boss() -> Enemy:
        """
        Create a boss enemy
        OOP Concept: FACTORY PATTERN
        """
        return Dragon()
