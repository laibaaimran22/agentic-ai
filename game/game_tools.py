# game_tools.py
from agents import function_tool
import random

@function_tool
def roll_dice():
    return f"🎲 You rolled a {random.randint(1, 6)}!"

@function_tool
def generate_event():
    events = [
        "A dragon suddenly appears!",
        "You stumble upon a hidden treasure.",
        "Oh no! You fell into a trap.",
        "A mysterious wizard approaches you."
    ]
    return random.choice(events)
