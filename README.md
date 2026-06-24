# greetings

A tiny Python library that builds friendly greeting messages.
This is a practice project for learning the GitHub pull request workflow.

## Features

- Greet a single person by name
- Fall back to a polite default when no name is given

## Installation

```bash
git clone https://github.com/natsuki-ochiai-png/greetings.git
cd greetings
```

No external dependencies are requiered.

## Usage

```python
from greetings import greet

print(greet("Natsuki"))   # -> "Hello, Natsuki!"
print(greet())            # -> "Hello, there!"
```

## Running the tests

```bash
python -m pytest
```

## License

MIT
