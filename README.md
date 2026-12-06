# Adventure Recreated

A game inspired by the Atari 2600's _Adventure_, built in Python with pygame.

Layout and rooms are generated procedurally allowing infinite replayability and exploration.

![Walking through open rooms and a maze region](demo.gif)

## Features

- **Procedural world generation.** Infinite replayability.
- **Separate Regions.** Rooms are grouped into regions with their own color and style.
- **Two room styles.** Open rooms with randomly placed obstacles, and mazes generated with a recursive backtracker.
- **Room transitions.** Walk through a door on any side of a room to enter the room next to it.

## Playing

Requires [uv](https://docs.astral.sh/uv/) which will manage Python and dependencies.

```sh
uv run adventure
```

The seed is printed when the game starts. To play a specific world again:

```sh
uv run adventure --seed 42
```

## Controls

Just WASD for movement.
