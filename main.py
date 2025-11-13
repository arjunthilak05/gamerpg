"""
Main entry point for Dungeon Crawler RPG
OOP Concepts: Object instantiation, Composition
"""

from game.game_manager import GameManager

def main():
    """
    Main game loop
    Demonstrates: Object instantiation and method invocation
    """
    # Create game manager instance (Singleton pattern)
    game = GameManager()

    # Start the game
    game.start_game()

if __name__ == "__main__":
    main()
