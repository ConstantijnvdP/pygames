# Real Python tutorial
This is a package for code used in [Real Python's Pygame tutorial](https://realpython.com/pygame-a-primer/).

## Setup
If you just want to download and install the project's packages:
```sh
uv sync
```

The repository uses ruff for linting.
Install the pre-commit hooks using:
```sh
uv run pre-commit install
```

## Usage
The environment is handled via `uv`:
```sh
uv run <path to desired file>
```
