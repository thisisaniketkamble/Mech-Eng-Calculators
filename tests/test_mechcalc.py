import math

import pytest

from mechcalc import beams, bolts, safety, sections, stress


def test_axial_stress():
    assert stress.axial_stress(10_000, 50) == pytest.approx(200.0)


def test_zero_area_rejected():
    with pytest.raises(ValueError):
        stress.axial_stress(100, 0)


def test_von_mises_uniaxial_equals_applied_stress():
    assert stress.von_mises_2d(150, 0, 0) == pytest.approx(150.0)


def test_von_mises_pure_shear():
    # Pure shear: sigma_vm = sqrt(3) * tau
    assert stress.von_mises_2d(0, 0, 100) == pytest.approx(math.sqrt(3) * 100)


def test_von_mises_3d_matches_2d():
    assert stress.von_mises_3d(120, -40, 0, 35) == pytest.approx(
        stress.von_mises_2d(120, -40, 35)
    )


def test_principal_stresses_textbook_case():
    # sx=80, sy=-40, txy=25 -> center 20, radius 65
    s1, s2, tmax, _ = stress.principal_stresses_2d(80, -40, 25)
    assert s1 == pytest.approx(85.0)
    assert s2 == pytest.approx(-45.0)
    assert tmax == pytest.approx(65.0)


def test_tresca_pure_shear():
    assert stress.tresca_2d(0, 0, 50) == pytest.approx(100.0)


def test_round_section():
    sec = sections.solid_round(20)
    assert sec["I"] == pytest.approx(math.pi * 20**4 / 64)
    assert sec["J"] == pytest.approx(2 * sec["I"])


def test_static_fos():
    assert safety.static_fos(250, 125) == pytest.approx(2.0)


def test_goodman_fully_reversed_equals_se_over_sa():
    assert safety.goodman_fos(100, 0, 200, 400) == pytest.approx(2.0)


def test_soderberg_more_conservative_than_goodman():
    g = safety.goodman_fos(80, 100, 200, 450)
    s = safety.soderberg_fos(80, 100, 200, 300)
    assert s < g


def test_gerber_less_conservative_than_goodman():
    g = safety.goodman_fos(80, 100, 200, 450)
    ge = safety.gerber_fos(80, 100, 200, 450)
    assert ge > g


def test_marin_cap():
    assert safety.marin_endurance_limit(1600) == pytest.approx(700.0)
    assert safety.marin_endurance_limit(600, surface_factor=0.8) == pytest.approx(240.0)


def test_cantilever_deflection():
    r = beams.cantilever_end_load(P=1000, L=500, E=200_000, I=1e6)
    assert r["max_deflection"] == pytest.approx(1000 * 500**3 / (3 * 200_000 * 1e6))
    assert r["max_moment"] == pytest.approx(500_000)


def test_simply_supported_uniform():
    r = beams.simply_supported_uniform_load(w=2, L=1000, E=200_000, I=1e6)
    assert r["max_moment"] == pytest.approx(250_000)


def test_m10_stress_area():
    # ISO 898-1 lists 58.0 mm^2 for M10x1.5
    assert bolts.tensile_stress_area_metric(10, 1.5) == pytest.approx(58.0, abs=0.1)


def test_bolt_torque_m10_class_8_8():
    at = bolts.tensile_stress_area_metric(10, 1.5)
    fi = bolts.preload(600, at)  # class 8.8 proof strength 600 MPa
    t = bolts.tightening_torque(fi, 10)
    assert fi == pytest.approx(26_100, rel=0.01)
    assert t == pytest.approx(52.2, rel=0.01)


def test_separation_fos():
    assert bolts.separation_fos(9000, 4000, 0.25) == pytest.approx(3.0)
