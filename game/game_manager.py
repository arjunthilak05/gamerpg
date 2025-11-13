"""
Game Manager demonstrating OOP concepts:
- SINGLETON PATTERN: Only one game manager exists
- STATE PATTERN: Different game states
- COMPOSITION: Game HAS-A dungeon, combat system, players
- ENCAPSULATION: Game state management
"""

from abc import ABC, abstractmethod
from typing import Optional, List
from game.character import Character, Warrior, Mage, Rogue
from game.dungeon import Dungeon, DungeonGenerator, RoomType
from game.combat import CombatSystem, CombatLogger
from game.items import Inventory, ItemFactory


class GameState(ABC):
    """
    Abstract base class for game states
    OOP Concept: STATE PATTERN - Different states have different behaviors
    """

    @abstractmethod
    def handle(self, game_manager: 'GameManager'):
        """
        Handle this state
        OOP Concept: ABSTRACTION
        """
        pass


class MenuState(GameState):
    """
    Menu state - initial game state
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Handle menu state
        OOP Concept: POLYMORPHISM - Override abstract method
        """
        print("\n" + "=" * 50)
        print("🎮 DUNGEON CRAWLER RPG 🎮")
        print("=" * 50)
        print("\nOOP Concepts Demonstrated:")
        print("✓ Inheritance & Polymorphism")
        print("✓ Encapsulation & Abstraction")
        print("✓ Strategy Pattern (Enemy AI)")
        print("✓ Factory Pattern (Objects Creation)")
        print("✓ Singleton Pattern (Game Manager)")
        print("✓ Observer Pattern (Combat Events)")
        print("✓ State Pattern (Game States)")
        print("✓ Composition (HAS-A relationships)")
        print("\n" + "=" * 50)
        print("\n1. Single Player")
        print("2. Co-op (2 Players)")
        print("3. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            game_manager.set_state(CharacterSelectionState(coop=False))
        elif choice == "2":
            game_manager.set_state(CharacterSelectionState(coop=True))
        elif choice == "3":
            game_manager.set_state(ExitState())
        else:
            print("Invalid choice!")


class CharacterSelectionState(GameState):
    """
    Character selection state
    OOP Concept: STATE PATTERN implementation
    """

    def __init__(self, coop: bool = False):
        """
        Constructor
        OOP Concept: ENCAPSULATION
        """
        self._coop = coop

    def handle(self, game_manager: 'GameManager'):
        """
        Handle character selection
        OOP Concept: POLYMORPHISM
        """
        print("\n" + "=" * 50)
        print("Choose your character:")
        print("=" * 50)
        print("\n1. Warrior - High HP and Defense (Tank)")
        print("   • Special: Berserk (2.5x damage)")
        print("\n2. Mage - High Magic Damage (Glass Cannon)")
        print("   • Special: Fireball (2x damage AOE)")
        print("\n3. Rogue - High Critical Hits (DPS)")
        print("   • Special: Eviscerate (Combo finisher)")

        # Player 1 selection
        choice = input(f"\nPlayer 1 - Enter choice (1-3): ").strip()
        name = input("Enter character name: ").strip()

        player1 = self._create_character(choice, name)
        if not player1:
            print("Invalid choice! Defaulting to Warrior.")
            player1 = Warrior(name)

        # Add starting inventory
        inventory1 = Inventory()
        inventory1.add_item(ItemFactory.create_health_potion())
        inventory1.add_item(ItemFactory.create_health_potion())

        game_manager._player1 = player1
        game_manager._inventory1 = inventory1

        # Player 2 selection if coop
        if self._coop:
            print("\n" + "=" * 50)
            choice2 = input(f"\nPlayer 2 - Enter choice (1-3): ").strip()
            name2 = input("Enter character name: ").strip()

            player2 = self._create_character(choice2, name2)
            if not player2:
                print("Invalid choice! Defaulting to Warrior.")
                player2 = Warrior(name2)

            inventory2 = Inventory()
            inventory2.add_item(ItemFactory.create_health_potion())
            inventory2.add_item(ItemFactory.create_health_potion())

            game_manager._player2 = player2
            game_manager._inventory2 = inventory2
            game_manager._coop_mode = True

        print(f"\n✨ {player1.name} is ready for adventure!")
        if self._coop and game_manager._player2:
            print(f"✨ {game_manager._player2.name} joins the party!")

        # Move to dungeon setup
        game_manager.set_state(DungeonSetupState())

    def _create_character(self, choice: str, name: str) -> Optional[Character]:
        """
        Create character based on choice
        OOP Concept: FACTORY METHOD pattern
        """
        if choice == "1":
            return Warrior(name)
        elif choice == "2":
            return Mage(name)
        elif choice == "3":
            return Rogue(name)
        return None


class DungeonSetupState(GameState):
    """
    Dungeon setup state
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Setup dungeon
        OOP Concept: POLYMORPHISM
        """
        print("\n" + "=" * 50)
        print("Select difficulty:")
        print("1. Easy (Difficulty 1)")
        print("2. Normal (Difficulty 2)")
        print("3. Hard (Difficulty 3)")
        print("=" * 50)

        choice = input("\nEnter choice (1-3): ").strip()
        difficulty = {"1": 1, "2": 2, "3": 3}.get(choice, 1)

        # Use Singleton DungeonGenerator
        generator = DungeonGenerator()
        generator.reset_room_counter()
        game_manager._dungeon = generator.generate_dungeon(difficulty)

        print(f"\n🏰 Dungeon generated! Difficulty: {difficulty}")
        print(f"📍 {game_manager._dungeon.total_rooms} rooms await you...\n")

        # Move to exploration state
        game_manager.set_state(ExplorationState())


class ExplorationState(GameState):
    """
    Exploration state - navigating dungeon
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Handle exploration
        OOP Concept: POLYMORPHISM
        """
        dungeon = game_manager._dungeon
        current_room = dungeon.current_room

        # Mark room as visited
        current_room.mark_visited()

        print("\n" + "=" * 50)
        print(f"📍 {dungeon.get_progress()}")
        print("=" * 50)
        print(f"\n{current_room.description}")

        # Handle room based on type
        if current_room.room_type == RoomType.ENEMY and not current_room.cleared:
            game_manager.set_state(CombatState())
        elif current_room.room_type == RoomType.BOSS and not current_room.cleared:
            game_manager.set_state(CombatState())
        elif current_room.room_type == RoomType.TREASURE and not current_room.cleared:
            self._handle_treasure(game_manager, current_room)
            current_room.mark_cleared()
            self._prompt_next_action(game_manager)
        elif current_room.room_type == RoomType.REST and not current_room.cleared:
            self._handle_rest(game_manager, current_room)
            current_room.mark_cleared()
            self._prompt_next_action(game_manager)
        else:
            # Empty or already cleared room
            if current_room.cleared:
                print("This room has been cleared.")
            self._prompt_next_action(game_manager)

    def _handle_treasure(self, game_manager: 'GameManager', room):
        """
        Handle treasure room
        OOP Concept: ENCAPSULATION - Private helper method
        """
        print("\n💰 Treasure found!")
        treasures = room.collect_treasure()

        for item in treasures:
            game_manager._inventory1.add_item(item)

    def _handle_rest(self, game_manager: 'GameManager', room):
        """
        Handle rest room
        OOP Concept: ENCAPSULATION - Private helper method
        """
        print("\n🏕️  You rest and recover...")
        game_manager._player1.heal(9999)  # Full heal
        print(f"{game_manager._player1.name} fully healed!")

        if game_manager._coop_mode and game_manager._player2:
            game_manager._player2.heal(9999)
            print(f"{game_manager._player2.name} fully healed!")

    def _prompt_next_action(self, game_manager: 'GameManager'):
        """
        Prompt for next action
        OOP Concept: ENCAPSULATION
        """
        print("\n1. Continue to next room")
        print("2. Check inventory")
        print("3. View stats")
        print("4. Quit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            if game_manager._dungeon.advance_room():
                # Continue exploring
                pass
            else:
                print("You've reached the end of the dungeon!")
        elif choice == "2":
            game_manager._inventory1.display_inventory()
            self._use_item(game_manager)
            self._prompt_next_action(game_manager)
        elif choice == "3":
            print(f"\n{game_manager._player1}")
            if game_manager._coop_mode and game_manager._player2:
                print(f"{game_manager._player2}")
            self._prompt_next_action(game_manager)
        elif choice == "4":
            game_manager.set_state(ExitState())

    def _use_item(self, game_manager: 'GameManager'):
        """
        Use item from inventory
        OOP Concept: ENCAPSULATION
        """
        if len(game_manager._inventory1) == 0:
            return

        choice = input("\nUse an item? (y/n): ").strip().lower()
        if choice == "y":
            try:
                idx = int(input("Enter item number: ")) - 1
                item = game_manager._inventory1.remove_item_by_index(idx)
                if item:
                    result = item.use(game_manager._player1)
                    print(result)
            except (ValueError, IndexError):
                print("Invalid item number!")


class CombatState(GameState):
    """
    Combat state
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Handle combat
        OOP Concept: POLYMORPHISM
        """
        current_room = game_manager._dungeon.current_room
        enemy = current_room.enemy

        if not enemy:
            return

        # Use combat system with observer
        combat_system = game_manager._combat_system

        if game_manager._coop_mode and game_manager._player2:
            # Co-op combat
            result = combat_system.start_coop_combat(
                game_manager._player1,
                game_manager._player2,
                enemy
            )
        else:
            # Single player combat
            result = combat_system.start_combat(game_manager._player1, enemy)

        if result:
            # Victory
            current_room.mark_cleared()

            # Check if boss room (dungeon complete)
            if current_room.room_type == RoomType.BOSS:
                game_manager.set_state(VictoryState())
                return

            # Continue exploration
            game_manager.set_state(ExplorationState())
        else:
            # Defeat
            game_manager.set_state(GameOverState())


class VictoryState(GameState):
    """
    Victory state - player won
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Handle victory
        OOP Concept: POLYMORPHISM
        """
        print("\n" + "=" * 50)
        print("🎉🎉🎉 VICTORY! 🎉🎉🎉")
        print("=" * 50)
        print("\nYou have conquered the dungeon!")
        print(f"\nFinal Stats:")
        print(game_manager._player1)

        if game_manager._coop_mode and game_manager._player2:
            print(game_manager._player2)

        print("\n" + "=" * 50)

        game_manager.set_state(ExitState())


class GameOverState(GameState):
    """
    Game over state - player lost
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Handle game over
        OOP Concept: POLYMORPHISM
        """
        print("\n" + "=" * 50)
        print("💀 GAME OVER 💀")
        print("=" * 50)
        print("\nYou have been defeated...")
        print("Better luck next time!")
        print("\n" + "=" * 50)

        game_manager.set_state(ExitState())


class ExitState(GameState):
    """
    Exit state - quit game
    OOP Concept: STATE PATTERN implementation
    """

    def handle(self, game_manager: 'GameManager'):
        """
        Handle exit
        OOP Concept: POLYMORPHISM
        """
        print("\nThanks for playing! 🎮")
        game_manager._running = False


class GameManager:
    """
    Main game manager - Singleton pattern
    OOP Concepts: SINGLETON PATTERN, COMPOSITION, STATE PATTERN
    """

    _instance = None  # CLASS VARIABLE for singleton

    def __new__(cls):
        """
        Implement SINGLETON PATTERN
        OOP Concept: SINGLETON - Only one instance
        """
        if cls._instance is None:
            cls._instance = super(GameManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """
        Initialize game manager
        OOP Concept: COMPOSITION - Game HAS-A many objects
        """
        if self._initialized:
            return

        # COMPOSITION: GameManager HAS-A these objects
        self._player1: Optional[Character] = None
        self._player2: Optional[Character] = None
        self._inventory1: Optional[Inventory] = None
        self._inventory2: Optional[Inventory] = None
        self._dungeon: Optional[Dungeon] = None
        self._combat_system = CombatSystem()
        self._combat_system.attach_observer(CombatLogger())  # OBSERVER PATTERN

        # STATE PATTERN
        self._current_state: GameState = MenuState()
        self._running = False
        self._coop_mode = False

        self._initialized = True

    def set_state(self, state: GameState):
        """
        Change game state
        OOP Concept: STATE PATTERN - State transitions
        """
        self._current_state = state

    def start_game(self):
        """
        Main game loop
        OOP Concept: ENCAPSULATION - Main control flow
        """
        self._running = True

        while self._running:
            # Delegate to current state (STATE PATTERN)
            self._current_state.handle(self)

        print("\nGame ended.")


# Demonstrate SINGLETON pattern
def demonstrate_singleton():
    """
    Function to demonstrate that GameManager is a singleton
    OOP Concept: SINGLETON PATTERN verification
    """
    gm1 = GameManager()
    gm2 = GameManager()
    print(f"GameManager is Singleton: {gm1 is gm2}")  # Should print True
