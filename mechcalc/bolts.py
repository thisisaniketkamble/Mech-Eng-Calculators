"""Bolted joint basics: preload, tightening torque and bolt stress.

Metric threads. Units: N, mm, MPa; torque returned in N*m.
"""
import math


def tensile_stress_area_metric(nominal_diameter, pitch):
    """Tensile stress area for an ISO metric thread:
    At = pi/4 * (d - 0.9382 * p)^2."""
    return math.pi / 4 * (nominal_diameter - 0.9382 * pitch) ** 2


def preload(proof_strength, stress_area, fraction=0.75):
    """Recommended preload Fi = fraction * Sp * At.

    0.75 is typical for reusable joints, 0.90 for permanent joints.
    """
    return fraction * proof_strength * stress_area


def tightening_torque(preload_force, nominal_diameter, nut_factor=0.2):
    """Short-form torque equation T = K * Fi * d, returned in N*m.

    K is about 0.2 for dry steel, 0.15 to 0.18 for lubricated threads.
    """
    return nut_factor * preload_force * nominal_diameter / 1000


def joint_stiffness_constant(bolt_stiffness, member_stiffness):
    """C = kb / (kb + km): share of external load carried by the bolt."""
    return bolt_stiffness / (bolt_stiffness + member_stiffness)


def bolt_load_fos(proof_strength, stress_area, preload_force, external_load, C):
    """Load factor (yield) for a tension joint:
    n = (Sp*At - Fi) / (C*P)."""
    if external_load <= 0:
        raise ValueError("external load must be greater than zero")
    return (proof_strength * stress_area - preload_force) / (C * external_load)


def separation_fos(preload_force, external_load, C):
    """Factor against joint separation: n0 = Fi / (P * (1 - C))."""
    if external_load <= 0:
        raise ValueError("external load must be greater than zero")
    return preload_force / (external_load * (1 - C))
