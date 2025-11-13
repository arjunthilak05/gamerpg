"""
Combat system demonstrating OOP concepts:
- OBSERVER PATTERN: Combat events notify observers
- POLYMORPHISM: Different combat behaviors
- ENCAPSULATION: Combat state management
"""

from abc import ABC, abstractmethod
from typing import List, TYPE_CHECKING
import time

if TYPE_CHECKING:
    from game.character import Character
    from game.enemy import Enemy


class CombatObserver(ABC):
    """
    Abstract Observer for combat events
    OOP Concept: OBSERVER PATTERN - defines observer interface
    """

    @abstractmethod
    def on_combat_start(self, player: 'Character', enemy: 'Enemy'):
        """
        Called when combat starts
        OOP Concept: ABSTRACTION
        """
        pass

    @abstractmethod
    def on_combat_end(self, winner: str, loser: str):
        """
        Called when combat ends
        OOP Concept: ABSTRACTION
        """
        pass

    @abstractmethod
    def on_player_turn(self, player: 'Character'):
        """
        Called on player turn
        OOP Concept: ABSTRACTION
        """
        pass

    @abstractmethod
    def on_enemy_turn(self, enemy: 'Enemy'):
        """
        Called on enemy turn
        OOP Concept: ABSTRACTION
        """
        pass


class CombatLogger(CombatObserver):
    """
    Concrete Observer that logs combat events
    OOP Concept: OBSERVER PATTERN implementation
    """

    def on_combat_start(self, player: 'Character', enemy: 'Enemy'):
        """
        Implementation of observer method - POLYMORPHISM
        """
        print("\n" + "=" * 50)
        print(f"⚔️  COMBAT START! {player.name} vs {enemy.name}")
        print("=" * 50)

    def on_combat_end(self, winner: str, loser: str):
        """
        Implementation of observer method - POLYMORPHISM
        """
        print("\n" + "=" * 50)
        print(f"🏆 {winner} defeated {loser}!")
        print("=" * 50 + "\n")

    def on_player_turn(self, player: 'Character'):
        """
        Implementation of observer method - POLYMORPHISM
        """
        print(f"\n--- {player.name}'s Turn ---")
        print(player.get_stats())

    def on_enemy_turn(self, enemy: 'Enemy'):
        """
        Implementation of observer method - POLYMORPHISM
        """
        print(f"\n--- {enemy.name}'s Turn ---")


class CombatSystem:
    """
    Combat system managing battles
    OOP Concepts: COMPOSITION, ENCAPSULATION, OBSERVER PATTERN (Subject)
    """

    def __init__(self):
        """
        Constructor demonstrating COMPOSITION and OBSERVER PATTERN
        """
        self._observers: List[CombatObserver] = []  # COMPOSITION: HAS-A list of observers
        self._combat_active = False

    def attach_observer(self, observer: CombatObserver):
        """
        Attach an observer
        OOP Concept: OBSERVER PATTERN - Subject maintains list of observers
        """
        self._observers.append(observer)

    def detach_observer(self, observer: CombatObserver):
        """
        Detach an observer
        OOP Concept: OBSERVER PATTERN
        """
        if observer in self._observers:
            self._observers.remove(observer)

    def _notify_combat_start(self, player: 'Character', enemy: 'Enemy'):
        """
        Notify observers of combat start
        OOP Concept: OBSERVER PATTERN - Notifying observers
        """
        for observer in self._observers:
            observer.on_combat_start(player, enemy)

    def _notify_combat_end(self, winner: str, loser: str):
        """
        Notify observers of combat end
        OOP Concept: OBSERVER PATTERN - Notifying observers
        """
        for observer in self._observers:
            observer.on_combat_end(winner, loser)

    def _notify_player_turn(self, player: 'Character'):
        """
        Notify observers of player turn
        OOP Concept: OBSERVER PATTERN - Notifying observers
        """
        for observer in self._observers:
            observer.on_player_turn(player)

    def _notify_enemy_turn(self, enemy: 'Enemy'):
        """
        Notify observers of enemy turn
        OOP Concept: OBSERVER PATTERN - Notifying observers
        """
        for observer in self._observers:
            observer.on_enemy_turn(enemy)

    def start_combat(self, player: 'Character', enemy: 'Enemy') -> bool:
        """
        Start combat between player and enemy
        OOP Concept: ENCAPSULATION - Controls combat flow
        Returns: True if player wins, False if player loses
        """
        self._combat_active = True
        self._notify_combat_start(player, enemy)

        # Combat loop
        while player.is_alive and enemy.is_alive:
            # Player turn
            self._notify_player_turn(player)
            if not self._player_turn(player, enemy):
                break

            if not enemy.is_alive:
                break

            # Enemy turn
            self._notify_enemy_turn(enemy)
            self._enemy_turn(enemy, player)

            time.sleep(0.5)  # Slight delay for readability

        # Determine winner
        if player.is_alive:
            self._notify_combat_end(player.name, enemy.name)
            player.gain_experience(enemy.exp_reward)
            self._combat_active = False
            return True
        else:
            self._notify_combat_end(enemy.name, player.name)
            self._combat_active = False
            return False

    def _player_turn(self, player: 'Character', enemy: 'Enemy') -> bool:
        """
        Handle player turn
        OOP Concept: ENCAPSULATION - Private helper method
        """
        print("\nChoose action:")
        print("1. Attack")
        print("2. Special Ability")
        print("3. Skip Turn")

        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            player.attack(enemy)
        elif choice == "2":
            result = player.special_ability(enemy)
            print(result)
        elif choice == "3":
            print(f"{player.name} skips turn.")
        else:
            print("Invalid choice! Turn skipped.")

        return True

    def _enemy_turn(self, enemy: 'Enemy', player: 'Character'):
        """
        Handle enemy turn using AI
        OOP Concept: ENCAPSULATION, demonstrates STRATEGY PATTERN usage
        """
        # Enemy uses AI strategy to decide action
        action = enemy.decide_action(player)

        if action == "attack":
            enemy.attack(player)
        elif action == "special":
            result = enemy.special_ability(player)
            print(result)
        elif action == "heal":
            enemy.heal(30)

    def start_coop_combat(self, player1: 'Character', player2: 'Character', enemy: 'Enemy') -> bool:
        """
        Cooperative combat with two players
        OOP Concept: POLYMORPHISM - Extended combat behavior
        """
        self._combat_active = True
        print("\n" + "=" * 50)
        print(f"⚔️  CO-OP COMBAT! {player1.name} & {player2.name} vs {enemy.name}")
        print("=" * 50)

        players = [player1, player2]
        current_player_idx = 0

        while (player1.is_alive or player2.is_alive) and enemy.is_alive:
            # Get current player
            current_player = players[current_player_idx]

            # Skip if current player is dead
            if not current_player.is_alive:
                current_player_idx = (current_player_idx + 1) % 2
                continue

            # Player turn
            self._notify_player_turn(current_player)
            if not self._player_turn(current_player, enemy):
                break

            if not enemy.is_alive:
                break

            # Enemy turn (attacks random alive player)
            self._notify_enemy_turn(enemy)
            alive_players = [p for p in players if p.is_alive]
            if alive_players:
                import random
                target = random.choice(alive_players)
                print(f"{enemy.name} targets {target.name}!")
                self._enemy_turn(enemy, target)

            # Switch to next player
            current_player_idx = (current_player_idx + 1) % 2

            time.sleep(0.5)

        # Determine outcome
        if enemy.is_alive:
            print("\n" + "=" * 50)
            print(f"💀 Both heroes have fallen to {enemy.name}...")
            print("=" * 50 + "\n")
            self._combat_active = False
            return False
        else:
            print("\n" + "=" * 50)
            print(f"🏆 {player1.name} and {player2.name} defeated {enemy.name}!")
            print("=" * 50 + "\n")
            # Both alive players get exp
            exp = enemy.exp_reward
            if player1.is_alive:
                player1.gain_experience(exp)
            if player2.is_alive:
                player2.gain_experience(exp)
            self._combat_active = False
            return True
