# PyGame Arkanoid

This repository extends the workshop Arkanoid project with three additional
power-ups. Bricks can drop them alongside the original bonuses, each one has a
distinct icon and color, and the effect is applied when the paddle catches it.

![All Arkanoid power-ups displayed in the game](docs/powerups.png)

## New power-ups

| Power-up | Icon | Color | Effect |
| --- | --- | --- | --- |
| Paddle Shrink | `S` | Red | Reduces the paddle width, down to a safe minimum. |
| Ball Speed Up | `+` | Orange | Increases the velocity of every active ball. |
| Ball Speed Down | `-` | Blue | Decreases the velocity of every active ball without allowing it to stop. |

The original power-ups are still available:

| Power-up | Icon | Effect |
| --- | --- | --- |
| Extend | `E` | Makes the paddle wider. |
| Multiball | `M` | Adds another ball. |
| Laser | `L` | Enables laser shots with `Space`. |
| Extra life | `1` | Adds one life. |

## Run the game

Python 3.11 or newer is recommended.

```powershell
git clone https://github.com/RaveMyName/arkanoid_pygame.git
cd arkanoid_pygame
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Use the left and right arrow keys to move the paddle. Press `Space` after
collecting the laser power-up.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

The tests verify that all three new bonuses can spawn, have unique visual
definitions, and apply their effects correctly. They also check the minimum
paddle width and ball-speed limits.

## Attribution

Based on the workshop project
[uptothetop/arkanoid_pygame](https://github.com/uptothetop/arkanoid_pygame).
The original license is included in this repository.
