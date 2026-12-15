# Mechanical engineering calculators

Python tools for the hand calculations I run during mechanical design reviews: stress, factor of safety, fatigue, beam deflection and bolted joints. Each formula is unit tested against textbook values, so the numbers can be trusted as a quick check before (or after) an FEA run.

No third-party dependencies. Python 3.9 or newer.

## What's included

| Module | Calculations |
|---|---|
| `stress` | Axial, bending (Mc/I), torsion (Tr/J), direct shear, 2D principal stresses, von Mises (2D and 3D), Tresca |
| `sections` | Area, I, J and c for rectangle, solid round and tube sections |
| `safety` | Static factor of safety, mean/alternating stress, Goodman, Soderberg and Gerber fatigue criteria, Marin-corrected endurance limit |
| `beams` | Max moment and deflection for cantilever and simply supported beams under point and uniform loads |
| `bolts` | ISO metric tensile stress area, preload, tightening torque, joint stiffness constant, yield load factor, separation factor |

## Quick start

```bash
git clone https://github.com/thisisaniketkamble/Mech-Eng-Calculators.git
cd mech-eng-calculators
python -m mechcalc.cli --help
```

## Examples

Units below are N, mm and MPa. Any consistent unit set works.

Shaft under combined bending and torsion (25 mm shaft, 150 N·m bending, 200 N·m torque, yield strength 350 MPa):

```
$ python -m mechcalc.cli shaft --d 25 --moment 150000 --torque 200000 --sy 350
Bending stress = 97.78, torsional shear = 65.19
Von Mises = 149.37
Factor of safety (yield) = 2.34
```

Fatigue check for a stress cycle between 20 and 180 MPa:

```
$ python -m mechcalc.cli goodman --smax 180 --smin 20 --se 200 --sut 450 --sy 300
Mean stress = 100.00, alternating stress = 80.00
Goodman n = 1.61
Gerber n  = 2.00
Soderberg n = 1.36
```

M10 x 1.5 class 8.8 bolt carrying an 8 kN external load:

```
$ python -m mechcalc.cli bolt --d 10 --pitch 1.5 --sp 600 --load 8000
Stress area = 57.99 mm^2
Preload = 26095 N, tightening torque = 52.2 N*m
Load factor (yield) = 4.35
Separation factor = 4.35
```

As a library:

```python
from mechcalc import sections, stress, safety

sec = sections.solid_round(25)
sigma_b = stress.bending_stress(150_000, sec["c"], sec["I"])
tau = stress.torsional_shear_stress(200_000, sec["c"], sec["J"])
n = safety.static_fos(350, stress.von_mises_2d(sigma_b, 0, tau))
```

## Tests

```bash
pip install pytest
python -m pytest
```

Test cases include the M10 stress area against the ISO 898-1 table value (58.0 mm²), pure-shear von Mises (√3·τ), and Goodman reducing to Se/σa for fully reversed loading.

## Roadmap

- Spring design (helical compression: rate, stress, buckling)
- Press and shrink fits (interference pressure, hoop stress)
- Thin- and thick-walled pressure vessels
- Weld throat stress for fillet welds
- Tolerance stack-up (worst case and RSS)
- Thermal expansion stress
- Small web front end

## References

- Budynas and Nisbett, *Shigley's Mechanical Engineering Design*
- Hibbeler, *Mechanics of Materials*
- ISO 898-1, mechanical properties of fasteners

## Disclaimer

These are hand-calculation aids for preliminary sizing. Verify results against your company's design standards before using them for released designs.

## License

MIT
