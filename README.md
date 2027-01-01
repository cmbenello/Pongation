# Pongation

Finding the way out of a maze by filling it with bouncing balls.

<img src="docs/pongation.gif" width="640" alt="A grid of squares is carved into a maze. Thousands of white balls burst out of its top left corner and bounce through it until some drop out of the gap at the bottom right.">

Every run draws a new random maze, then sends out 3,231 Pong balls from the top left corner, in every direction. No ball knows where it's going. They just bounce off the walls until some of them fall out of the exit in the bottom right corner.

## How it works

1. **The maze** starts as a grid with every wall up. A random depth-first search goes from cell to cell and knocks down the walls it passes through, backing up at dead ends until it has been everywhere. That leaves exactly one route from the start to the exit.
2. **The balls** start from 9 points in the first cell. Each point fires one ball per degree, except straight to the right.
3. **The bounce** is the one from Pong. A ball that hits a wall sideways turns back sideways, and the same goes for up and down.
4. **The score** is at the bottom: how many balls have escaped, and the shortest distance any of them travelled to get out.

## Run it

You need Python 3 with tkinter (most installers include it) and pygame:

```bash
pip install pygame
python Pongation.py
```

Close the window to stop it.

## Settings

These are near the top of `Pongation.py`:

| Setting | What it changes | Default |
| --- | --- | --- |
| `size` | The window, in pixels. A bigger window gets a bigger maze. | 1512 × 982 |
| `width` | The size of one cell, in pixels | 75 |
| `ball_speed` | How far a ball moves each step, in pixels. Above 22, balls can jump over walls. | 15 |
| `number_of_balls` | How many directions each starting point fires in | 360 |
| `spawn_points` | Starting points per side, so 3 makes 9 | 3 |

To skip watching the maze being made, change `if not maze_completed:` to `while not maze_completed:`.
