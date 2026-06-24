"""A tiny library for building friendly greeting messages."""


def greet(name: str = "there") -> str:
    """Return a friendly greeting for the given name.

    Args:
        name: The person to greet. Defaults to "there".

    Returns:
        A greeting string such as "Hello, Natsuki!".
    """
    cleaned = name.strip() if name else "there"
    if not cleaned:
        cleaned = "there"
    return f"Hello, {cleaned}!"


if __name__ == "__main__":
    print(greet("Natsuki"))
    print(greet())
