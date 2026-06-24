"""Tests for the greetings library."""

from greetings import greet


def test_greet_with_name():
    assert greet("Natsuki") == "Hello, Natsuki!"


def test_greet_without_name():
    assert greet() == "Hello, there!"


def test_greet_strips_whitespace():
    assert greet("  Natsuki  ") == "Hello, Natsuki!"
