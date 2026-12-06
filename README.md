

# Penalty Masters

## COMP120 - Assignment 3

### Group Members
- Rei Xarba
- Jake Ponce

## Game Description

Penalty Masters is an interactive football penalty shooting game developed using Python and Tkinter. The player competes against a computer-controlled goalkeeper across three difficulty levels.

## Objective and Rules

- The player has five penalty attempts per level.
- Score at least three goals to advance.
- The goalkeeper becomes more effective at each level.
- Scoring fewer than three goals results in game over.
- Successfully completing all three levels wins the game.
- Players can restart the game.

## Controls

- Left Arrow: Aim left
- Up Arrow: Aim center
- Right Arrow: Aim right
- Spacebar: Shoot
- Start / Restart Game: Start a new game

## How to Run

1. Install Python 3.
2. Download or clone the repository.
3. Open the project folder in VS Code.
4. Run the following command:

   python main.py

5. Click Start to begin playing.

## Libraries Used

- tkinter: Graphical user interface and animation.
- random: Goalkeeper decision-making.
- abc: Abstract classes and methods.

No third-party libraries are required.

## Project Structure

| File | Responsibility |
|---|---|
| main.py | Launches the application |
| game.py | Manages gameplay and interface |
| game_object.py | Defines the abstract base class |
| player.py | Handles player aiming |
| goalkeeper.py | Handles goalkeeper decisions |
| ball.py | Controls football movement |
| score_manager.py | Manages goals, attempts and levels |

## Object-Oriented Programming Principles

### Encapsulation
The ScoreManager class uses private attributes to protect goals, attempts and level values. Properties and methods provide controlled access.

### Inheritance
The Player, Goalkeeper and Ball classes inherit from the GameObject class.

### Polymorphism
The Player, Goalkeeper and Ball classes implement the draw() method differently. The Game class calls the same method on different objects.

### Abstraction
GameObject is an abstract base class that uses ABC and abstractmethod to define a common interface.

## Testing

The game was manually tested for:

- Keyboard controls
- Football movement
- Goal detection
- Goalkeeper saves
- Score tracking
- Level progression
- Game-over conditions
- Restart functionality

## Individual Contributions

- Rei Xarba: Game architecture, graphical interface,
  player controls, ball animation and GitHub management.

- Jake: Goalkeeper logic, scoring system,
  difficulty progression, game testing and debugging.
## GitHub Repository

https://github.com/Rei-Centennial/comp120_assignment3
