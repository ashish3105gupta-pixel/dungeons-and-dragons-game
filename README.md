# Dungeon Command 🐉⚔️

## Overview

Dungeon Command is a standalone 2D dungeon adventure game built with Python and Pygame. Fight dragons, collect sigils, unlock portals, and conquer dangerous chambers.

---
## Concepts of dsa used
# Dungeon Command 🐉⚔️

## Project Description

Dungeon Command is a 2D dungeon action game developed using Python and Pygame. The player controls a hero who explores chambers, fights dragons, avoids fireballs, collects magical sigils, and unlocks portals to progress deeper into the dungeon. The game includes animations, enemy AI, health systems, particle effects, level transitions, and game state management.

This project demonstrates practical use of **Data Structures & Algorithms (DSA)** concepts along with Object-Oriented Programming and real-time game logic.

---

# DSA Topics Used in the Project

## 1. Arrays / Lists

Used for storing and managing game objects such as:

* Dragons list
* Fireballs list
* Particles list
* Walls list
* Messages list
* Torches list

Example:

```python id="3mnj8v"
self.dragons = []
self.fireballs = []
self.particles = []
```

---

## 2. Queues / Limited Buffers

Used for recent on-screen messages / notifications.

Example:

* Damage messages
* Portal unlocked messages
* Victory messages

---

## 3. Collision Detection Algorithms

Rectangle collision checks are used between:

* Hero vs Dragon
* Sword attack vs Dragon
* Fireball vs Hero
* Hero vs Walls

Common method:

```python id="t3h8tx"
rect.colliderect()
```

---

## 4. State Machine

Game states handled using conditional logic:

* Menu
* Playing
* Transition
* Victory
* Game Over

This is an example of **Finite State Machine (FSM)**.

---

## 5. Searching

Used for checking:

* Remaining dragons alive
* Sigil collected or not
* Portal unlocked or not
* Enemy nearby hero

---

## 6. Deletion / Dynamic Updates

Objects are removed dynamically:

* Dead dragons
* Expired particles
* Fireballs after collision

This demonstrates list traversal + deletion.

---

## 7. Timers / Simulation Loops

Uses frame-based update logic:

* Delta Time (dt)
* Animation timing
* Cooldowns
* Transition timers

---

## 8. Coordinate Geometry

Used for:

* Player movement
* Enemy chasing
* Fireball direction
* Camera movement
* Distance calculations

---

## 9. Greedy AI Movement

Dragons move toward nearest player position directly using shortest direction.

---

## 10. Sorting / Priority Style Rendering

Objects are drawn in proper order:

* Background
* Walls
* Items
* Enemies
* Hero
* Particles
* HUD

---

# Core Programming Concepts Used

## Object-Oriented Programming (OOP)

Classes likely used:

* Hero
* Dragon
* Fireball
* Particle
* DungeonGame

Concepts:

* Encapsulation
* Methods
* Constructors
* Reusability

---

# Files in the Project

## 1. main.py

Main and complete source file of the game.

Contains:

### Game Engine

* Main loop
* Event handling
* Keyboard input
* Rendering
* Updates

### Classes

* Hero class
* Dragon class
* Fireball class
* DungeonGame class

### Gameplay Systems

* Health system
* Combat system
* Particle effects
* Level progression
* Portal unlocking

### UI / HUD

* HP bar
* Dragons left
* Timer
* Messages
* Menu screen

### Utility Logic

* Collision handling
* Camera movement
* Restart system

---

## 2. README.md

Documentation file containing:

* Project details
* Installation steps
* Run commands
* Controls
* Features

---

## If More Files Exist (When Uploaded)

Possible additional files may include:

### assets/

Contains:

* Images
* Sounds
* Fonts
* Sprites

### levels.py

Map data / level generation

### enemy.py

Enemy logic only

### player.py

Hero logic only

---

# Algorithms Used Internally

## Movement Algorithm

Uses velocity + direction update.

## Combat Algorithm

If attack range intersects enemy hitbox → reduce HP.

## Spawn Algorithm

Enemies generated at positions.

## Camera Follow Algorithm

Camera centers around hero.

## Win Condition Algorithm

If all dragons dead and portal unlocked.

---

# Educational Value of Project

This project is excellent for learning:

* Python OOP
* Game Development
* Pygame
* Real-time systems
* DSA implementation in games
* Event driven programming

---

# Resume Description

Developed a 2D dungeon combat game using Python and Pygame implementing OOP principles, collision detection, finite state machine, dynamic data structures, enemy AI movement, rendering pipeline, and gameplay systems such as combat, health, particles, and level transitions.

---

# Suggested GitHub Tags

```bash id="1glwta"
python pygame game-development dsa oop dungeon-game collision-detection ai
```

## Features

* Animated hero character
* Dragon enemies with combat AI
* Fireballs, particles, and visual effects
* Multiple dungeon chambers
* Unlockable portals
* Health bar system
* Victory and Game Over screens
* Smooth keyboard controls

---

## Requirements

* Python 3.9 or higher
* Pygame

Install dependencies:

```bash
pip install pygame
```

---

## How to Run

Run the game:

```bash
python main.py
```

---

## Controls

| Key     | Action          |
| ------- | --------------- |
| W A S D | Move            |
| SPACE   | Attack          |
| ENTER   | Start / Restart |
| ESC     | Menu / Quit     |

---

## Smoke Test Mode

Run a quick automated rendering test:

```bash
python main.py --smoke-test
```

---

## Objective

* Defeat dragons
* Collect sigils
* Unlock the portal
* Clear dungeon chambers
* Reach victory

---

## Project Structure

```bash
main.py      # Main game file
README.md    # Project documentation
```

## Future Improvements

* Sound effects
* More enemy types
* Save progress system
* Multiplayer mode
* Better animations


## Built With

* Python
* Pygame


## License

Free to use for learning and personal projects.
