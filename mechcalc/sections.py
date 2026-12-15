"""Section properties for common cross-sections.

Each function returns a dict with area, I (second moment about the
bending axis), c (extreme fiber distance) and, for round sections, J.
"""
import math


def rectangle(width, height):
    """Solid rectangle, bending about the axis parallel to the width."""
    return {
        "area": width * height,
        "I": width * height**3 / 12,
        "c": height / 2,
    }


def solid_round(diameter):
    """Solid circular section."""
    i = math.pi * diameter**4 / 64
    return {
        "area": math.pi * diameter**2 / 4,
        "I": i,
        "J": 2 * i,
        "c": diameter / 2,
    }


def hollow_round(outer_diameter, inner_diameter):
    """Tube section."""
    if inner_diameter >= outer_diameter:
        raise ValueError("inner diameter must be smaller than outer diameter")
    i = math.pi * (outer_diameter**4 - inner_diameter**4) / 64
    return {
        "area": math.pi * (outer_diameter**2 - inner_diameter**2) / 4,
        "I": i,
        "J": 2 * i,
        "c": outer_diameter / 2,
    }
