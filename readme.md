# Overview

I built a small 2D “Asteroids”-style game to deepen my skills as a software engineer—specifically around real-time game loops, event-driven input, basic physics (velocity, acceleration, damping), collision detection, and working with graphics/audio assets in Python.

**Game summary & how to play:**  
You pilot a small ship in space. Rotate with the left/right arrows, thrust with up/down, and press space to fire. Asteroids drift across the screen and wrap at the edges. Bullets break large rocks into medium ones, then small ones, until they’re destroyed. The ship also wraps at the edges. If an asteroid collides with the ship, it’s game over. Clear the field to see a congratulations screen. Sound effects play on bullet fire, rock hits, and game over. Each hit increases your score.

**Purpose:**  
Create a complete, playable game loop from scratch, practice organizing code into classes (`Ship`, `Bullet`, `Asteroid` variants, `Game`), and reinforce fundamentals like trigonometry for movement, radius-based collisions, and rendering textured sprites.

**Demo video (4–5 minutes with walkthrough):**  
[Software Demo Video](https://youtu.be/E01vayiAhf8)

# Development Environment

**Tools used**
- Windows 11 (works on macOS/Linux as well)
- Python 3.13
- VS Code (any editor is fine)
- Git (optional)

**Language & libraries**
- **Python** with:
  - **Arcade 3.x** (graphics, input, audio)
  - Standard libs: `math`, `random`, `abc`
- Assets live in `images/` and `sound/` folders (PNG/JPG/WAV files)


# Useful Websites


https://api.arcade.academy/en/latest/

https://arcade.academy/examples/index.html

https://api.arcade.academy/en/latest/get_started_docs/keyboard_and_mouse.html

https://api.arcade.academy/en/latest/api/drawing_functions.html

https://docs.python.org/3/library/math.html

# Future Work

Add level selection and difficulty progression (e.g., Easy/Normal/Hard with different asteroid counts and speeds).

Add save/load for high scores and a simple main menu.

Add a restart key on game-over and a pause screen.

Add particle effects for explosions and a brief invincibility “blink” on respawn.

Improve collision feedback (screen shake, hit flashes).

Refactor into multiple modules (settings.py, ship.py, bullet.py, asteroids.py, game.py) once the demo is locked.