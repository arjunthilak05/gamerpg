"""
Dungeon generation system demonstrating OOP concepts:
- FACTORY PATTERN: Creating rooms and dungeons
- SINGLETON PATTERN: Dungeon generator instance
- COMPOSITION: Dungeon HAS-A collection of Rooms
- ENCAPSULATION: Room and dungeon state management
"""

from typing import List, Optional
import random
from game.enemy import Enemy, EnemyFactory
from game.items import Item, ItemFactory


class RoomType:
    """
    Class representing different room types
    OOP Concept: CLASS as a namespace for constants
    """
    EMPTY = "empty"
    ENEMY = "enemy"
    TREASURE = "treasure"
    BOSS = "boss"
    REST = "rest"


class Room:
    """
    Represents a single room in the dungeon
    OOP Concepts: ENCAPSULATION, COMPOSITION
    """

    def __init__(self, room_id: int, room_type: str, description: str):
        """
        Constructor demonstrating ENCAPSULATION
        """
        self._id = room_id
        self._room_type = room_type
        self._description = description
        self._enemy: Optional[Enemy] = None  # COMPOSITION: Room HAS-A Enemy
        self._treasure: List[Item] = []  # COMPOSITION: Room HAS-A list of Items
        self._visited = False
        self._cleared = False

    @property
    def id(self) -> int:
        """Getter - ENCAPSULATION"""
        return self._id

    @property
    def room_type(self) -> str:
        """Getter - ENCAPSULATION"""
        return self._room_type

    @property
    def description(self) -> str:
        """Getter - ENCAPSULATION"""
        return self._description

    @property
    def enemy(self) -> Optional[Enemy]:
        """Getter - ENCAPSULATION"""
        return self._enemy

    @property
    def treasure(self) -> List[Item]:
        """Getter - ENCAPSULATION"""
        return self._treasure.copy()

    @property
    def visited(self) -> bool:
        """Getter - ENCAPSULATION"""
        return self._visited

    @property
    def cleared(self) -> bool:
        """Getter - ENCAPSULATION"""
        return self._cleared

    def set_enemy(self, enemy: Enemy):
        """
        Set enemy for this room
        OOP Concept: ENCAPSULATION - Controlled modification
        """
        self._enemy = enemy

    def add_treasure(self, item: Item):
        """
        Add treasure to room
        OOP Concept: ENCAPSULATION - Controlled modification
        """
        self._treasure.append(item)

    def mark_visited(self):
        """
        Mark room as visited
        OOP Concept: ENCAPSULATION
        """
        self._visited = True

    def mark_cleared(self):
        """
        Mark room as cleared
        OOP Concept: ENCAPSULATION
        """
        self._cleared = True

    def collect_treasure(self) -> List[Item]:
        """
        Collect all treasure from room
        OOP Concept: ENCAPSULATION - Returns and clears treasure
        """
        items = self._treasure.copy()
        self._treasure.clear()
        return items

    def __str__(self) -> str:
        """
        String representation
        OOP Concept: OPERATOR OVERLOADING
        """
        status = "✓" if self._cleared else "○" if self._visited else "?"
        return f"[{status}] Room {self._id}: {self._description}"


class RoomFactory:
    """
    Factory for creating different types of rooms
    OOP Concept: FACTORY PATTERN - Centralizes room creation
    """

    _room_counter = 0  # CLASS VARIABLE - shared across all instances

    @classmethod
    def _get_next_id(cls) -> int:
        """
        Get next room ID
        OOP Concept: CLASS METHOD - operates on class variable
        """
        cls._room_counter += 1
        return cls._room_counter

    @staticmethod
    def create_empty_room() -> Room:
        """
        Create an empty room
        OOP Concept: FACTORY PATTERN
        """
        room_id = RoomFactory._get_next_id()
        descriptions = [
            "A quiet, dusty corridor",
            "An abandoned chamber",
            "A dark, empty hallway",
            "A silent room with stone walls"
        ]
        return Room(room_id, RoomType.EMPTY, random.choice(descriptions))

    @staticmethod
    def create_enemy_room(difficulty: int) -> Room:
        """
        Create a room with an enemy
        OOP Concept: FACTORY PATTERN
        """
        room_id = RoomFactory._get_next_id()
        descriptions = [
            "You hear growling ahead...",
            "Something moves in the shadows...",
            "An enemy blocks your path!",
            "Danger lurks in this room..."
        ]
        room = Room(room_id, RoomType.ENEMY, random.choice(descriptions))
        # Use EnemyFactory to create enemy (FACTORY calling another FACTORY)
        room.set_enemy(EnemyFactory.create_random_enemy(difficulty))
        return room

    @staticmethod
    def create_treasure_room() -> Room:
        """
        Create a room with treasure
        OOP Concept: FACTORY PATTERN
        """
        room_id = RoomFactory._get_next_id()
        descriptions = [
            "A chest glimmers in the corner!",
            "You found a treasure room!",
            "Riches await you here!",
            "A hidden cache of items!"
        ]
        room = Room(room_id, RoomType.TREASURE, random.choice(descriptions))

        # Add random treasures
        num_items = random.randint(1, 3)
        for _ in range(num_items):
            item = random.choice([
                ItemFactory.create_health_potion(),
                ItemFactory.create_super_potion(),
                ItemFactory.create_iron_sword(),
                ItemFactory.create_leather_armor()
            ])
            room.add_treasure(item)

        return room

    @staticmethod
    def create_boss_room() -> Room:
        """
        Create a boss room
        OOP Concept: FACTORY PATTERN
        """
        room_id = RoomFactory._get_next_id()
        room = Room(room_id, RoomType.BOSS, "🐉 A massive dragon guards the exit!")
        room.set_enemy(EnemyFactory.create_boss())
        return room

    @staticmethod
    def create_rest_room() -> Room:
        """
        Create a rest room where player can heal
        OOP Concept: FACTORY PATTERN
        """
        room_id = RoomFactory._get_next_id()
        descriptions = [
            "A peaceful sanctuary. You can rest here.",
            "A safe room with a healing fountain.",
            "A campfire crackles warmly. Rest and recover."
        ]
        return Room(room_id, RoomType.REST, random.choice(descriptions))


class Dungeon:
    """
    Dungeon containing multiple rooms
    OOP Concepts: COMPOSITION (HAS-A rooms), ENCAPSULATION
    """

    def __init__(self, difficulty: int = 1):
        """
        Constructor demonstrating COMPOSITION
        """
        self._difficulty = difficulty
        self._rooms: List[Room] = []  # COMPOSITION: Dungeon HAS-A list of Rooms
        self._current_room_index = 0
        self._generate_dungeon()

    @property
    def current_room(self) -> Room:
        """
        Get current room
        OOP Concept: ENCAPSULATION
        """
        return self._rooms[self._current_room_index]

    @property
    def total_rooms(self) -> int:
        """
        Get total number of rooms
        OOP Concept: ENCAPSULATION
        """
        return len(self._rooms)

    @property
    def current_room_number(self) -> int:
        """
        Get current room number (1-indexed)
        OOP Concept: ENCAPSULATION
        """
        return self._current_room_index + 1

    def _generate_dungeon(self):
        """
        Generate dungeon rooms
        OOP Concept: ENCAPSULATION - Private helper method
        """
        num_rooms = 8 + (self._difficulty * 2)

        # Create rooms using Factory Pattern
        for i in range(num_rooms):
            rand = random.random()

            if i == num_rooms - 1:
                # Last room is always boss
                room = RoomFactory.create_boss_room()
            elif rand < 0.4:
                # 40% chance enemy room
                room = RoomFactory.create_enemy_room(self._difficulty)
            elif rand < 0.6:
                # 20% chance treasure room
                room = RoomFactory.create_treasure_room()
            elif rand < 0.75:
                # 15% chance rest room
                room = RoomFactory.create_rest_room()
            else:
                # 25% chance empty room
                room = RoomFactory.create_empty_room()

            self._rooms.append(room)

    def advance_room(self) -> bool:
        """
        Move to next room
        OOP Concept: ENCAPSULATION - Controlled state change
        Returns: True if can advance, False if at end
        """
        if self._current_room_index < len(self._rooms) - 1:
            self._current_room_index += 1
            return True
        return False

    def is_complete(self) -> bool:
        """
        Check if dungeon is complete
        OOP Concept: ENCAPSULATION
        """
        return self._current_room_index >= len(self._rooms) - 1 and self.current_room.cleared

    def get_progress(self) -> str:
        """
        Get progress through dungeon
        OOP Concept: ENCAPSULATION
        """
        return f"Room {self.current_room_number}/{self.total_rooms}"

    def __str__(self) -> str:
        """
        String representation
        OOP Concept: OPERATOR OVERLOADING
        """
        return f"Dungeon (Difficulty {self._difficulty}) - {self.get_progress()}"


class DungeonGenerator:
    """
    Singleton class for generating dungeons
    OOP Concept: SINGLETON PATTERN - Only one instance exists
    """

    _instance = None  # CLASS VARIABLE to store singleton instance

    def __new__(cls):
        """
        Override __new__ to implement SINGLETON PATTERN
        OOP Concept: SINGLETON PATTERN - Controls instance creation
        """
        if cls._instance is None:
            cls._instance = super(DungeonGenerator, cls).__new__(cls)
        return cls._instance

    def generate_dungeon(self, difficulty: int = 1) -> Dungeon:
        """
        Generate a new dungeon
        OOP Concept: FACTORY METHOD within SINGLETON
        """
        return Dungeon(difficulty)

    @classmethod
    def reset_room_counter(cls):
        """
        Reset room counter for new game
        OOP Concept: CLASS METHOD
        """
        RoomFactory._room_counter = 0
