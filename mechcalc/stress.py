"""Basic stress calculations for common load cases.

Units: any consistent set. Examples use N, mm and MPa (N/mm^2).
"""
import math


def _positive(name, value):
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero, got {value}")


def axial_stress(force, area):
    """Normal stress from an axial load: sigma = F / A."""
    _positive("area", area)
    return force / area


def bending_stress(moment, distance_from_neutral_axis, second_moment_of_area):
    """Bending stress: sigma = M * c / I."""
    _positive("second_moment_of_area", second_moment_of_area)
    return moment * distance_from_neutral_axis / second_moment_of_area


def torsional_shear_stress(torque, radius, polar_moment_of_area):
    """Shear stress in a round shaft: tau = T * r / J."""
    _positive("polar_moment_of_area", polar_moment_of_area)
    return torque * radius / polar_moment_of_area


def direct_shear_stress(force, area):
    """Average direct shear stress: tau = V / A."""
    _positive("area", area)
    return force / area


def principal_stresses_2d(sigma_x, sigma_y, tau_xy):
    """Principal stresses and max in-plane shear for a 2D stress state.

    Returns (sigma_1, sigma_2, tau_max, angle_deg), where angle_deg is the
    rotation from the x axis to the sigma_1 direction.
    """
    center = (sigma_x + sigma_y) / 2
    radius = math.hypot((sigma_x - sigma_y) / 2, tau_xy)
    angle = 0.5 * math.degrees(math.atan2(2 * tau_xy, sigma_x - sigma_y))
    return center + radius, center - radius, radius, angle


def von_mises_2d(sigma_x, sigma_y, tau_xy):
    """Von Mises equivalent stress for plane stress."""
    return math.sqrt(sigma_x**2 - sigma_x * sigma_y + sigma_y**2 + 3 * tau_xy**2)


def von_mises_3d(sx, sy, sz, txy=0.0, tyz=0.0, tzx=0.0):
    """Von Mises equivalent stress for a general 3D stress state."""
    return math.sqrt(
        0.5 * ((sx - sy) ** 2 + (sy - sz) ** 2 + (sz - sx) ** 2)
        + 3 * (txy**2 + tyz**2 + tzx**2)
    )


def tresca_2d(sigma_x, sigma_y, tau_xy):
    """Tresca equivalent stress (sigma_max - sigma_min) for plane stress,
    including the out-of-plane principal stress of zero."""
    s1, s2, _, _ = principal_stresses_2d(sigma_x, sigma_y, tau_xy)
    return max(s1, s2, 0.0) - min(s1, s2, 0.0)
