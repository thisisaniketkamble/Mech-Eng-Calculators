"""Factor of safety for static and fatigue loading."""


def _positive(name, value):
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero, got {value}")


def static_fos(strength, applied_stress):
    """Static factor of safety: n = strength / stress.

    Pass yield strength for ductile parts (with von Mises stress) or
    ultimate strength for brittle parts.
    """
    _positive("applied_stress", abs(applied_stress))
    return strength / abs(applied_stress)


def mean_and_alternating(sigma_max, sigma_min):
    """Mean and alternating stress from a load cycle."""
    return (sigma_max + sigma_min) / 2, (sigma_max - sigma_min) / 2


def goodman_fos(sigma_a, sigma_m, endurance_limit, ultimate_strength):
    """Modified Goodman: 1/n = sa/Se + sm/Sut."""
    _positive("endurance_limit", endurance_limit)
    _positive("ultimate_strength", ultimate_strength)
    return 1 / (sigma_a / endurance_limit + sigma_m / ultimate_strength)


def soderberg_fos(sigma_a, sigma_m, endurance_limit, yield_strength):
    """Soderberg: 1/n = sa/Se + sm/Sy. More conservative than Goodman."""
    _positive("endurance_limit", endurance_limit)
    _positive("yield_strength", yield_strength)
    return 1 / (sigma_a / endurance_limit + sigma_m / yield_strength)


def gerber_fos(sigma_a, sigma_m, endurance_limit, ultimate_strength):
    """Gerber parabola, solved for n (for sigma_m >= 0)."""
    _positive("endurance_limit", endurance_limit)
    _positive("ultimate_strength", ultimate_strength)
    if sigma_m == 0:
        return endurance_limit / sigma_a
    a = (sigma_m / ultimate_strength) ** 2
    b = sigma_a / endurance_limit
    # a*n^2 + b*n - 1 = 0
    return (-b + (b**2 + 4 * a) ** 0.5) / (2 * a)


def marin_endurance_limit(
    ultimate_strength,
    surface_factor=1.0,
    size_factor=1.0,
    load_factor=1.0,
    temperature_factor=1.0,
    reliability_factor=1.0,
):
    """Corrected endurance limit for steel using Marin factors.

    Uses Se' = 0.5 * Sut (capped at 700 MPa for Sut above 1400 MPa).
    """
    se_prime = 0.5 * ultimate_strength if ultimate_strength <= 1400 else 700.0
    return (
        surface_factor
        * size_factor
        * load_factor
        * temperature_factor
        * reliability_factor
        * se_prime
    )
