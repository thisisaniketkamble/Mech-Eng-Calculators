"""Maximum moment and deflection for standard beam cases.

E is Young's modulus and I is the second moment of area, in units
consistent with the load and length (e.g. N, mm, MPa, mm^4).
"""


def _check(E, I, L):
    for name, v in (("E", E), ("I", I), ("L", L)):
        if v <= 0:
            raise ValueError(f"{name} must be greater than zero, got {v}")


def cantilever_end_load(P, L, E, I):
    """Cantilever with point load P at the free end."""
    _check(E, I, L)
    return {"max_moment": P * L, "max_deflection": P * L**3 / (3 * E * I)}


def cantilever_uniform_load(w, L, E, I):
    """Cantilever with uniform load w (force per length)."""
    _check(E, I, L)
    return {"max_moment": w * L**2 / 2, "max_deflection": w * L**4 / (8 * E * I)}


def simply_supported_center_load(P, L, E, I):
    """Simply supported beam with point load P at midspan."""
    _check(E, I, L)
    return {"max_moment": P * L / 4, "max_deflection": P * L**3 / (48 * E * I)}


def simply_supported_uniform_load(w, L, E, I):
    """Simply supported beam with uniform load w."""
    _check(E, I, L)
    return {
        "max_moment": w * L**2 / 8,
        "max_deflection": 5 * w * L**4 / (384 * E * I),
    }
