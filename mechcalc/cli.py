"""Command-line entry point.

Examples:
    python -m mechcalc.cli axial --force 10000 --area 50
    python -m mechcalc.cli vonmises --sx 120 --sy -40 --txy 35
    python -m mechcalc.cli fos --strength 250 --stress 120
    python -m mechcalc.cli goodman --smax 180 --smin 20 --se 200 --sut 450
    python -m mechcalc.cli shaft --d 25 --moment 150000 --torque 200000 --sy 350
    python -m mechcalc.cli bolt --d 10 --pitch 1.5 --sp 600 --load 8000 --c 0.25
"""
import argparse

from . import bolts, safety, sections, stress


def main(argv=None):
    p = argparse.ArgumentParser(prog="mechcalc", description="Mechanical design calculators")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("axial", help="axial stress F/A")
    a.add_argument("--force", type=float, required=True)
    a.add_argument("--area", type=float, required=True)

    v = sub.add_parser("vonmises", help="plane-stress von Mises and principal stresses")
    v.add_argument("--sx", type=float, required=True)
    v.add_argument("--sy", type=float, default=0.0)
    v.add_argument("--txy", type=float, default=0.0)

    f = sub.add_parser("fos", help="static factor of safety")
    f.add_argument("--strength", type=float, required=True)
    f.add_argument("--stress", type=float, required=True)

    g = sub.add_parser("goodman", help="fatigue FoS (Goodman, Soderberg, Gerber)")
    g.add_argument("--smax", type=float, required=True)
    g.add_argument("--smin", type=float, required=True)
    g.add_argument("--se", type=float, required=True, help="corrected endurance limit")
    g.add_argument("--sut", type=float, required=True)
    g.add_argument("--sy", type=float, help="yield strength, for Soderberg")

    s = sub.add_parser("shaft", help="solid round shaft under bending + torsion")
    s.add_argument("--d", type=float, required=True, help="diameter")
    s.add_argument("--moment", type=float, default=0.0)
    s.add_argument("--torque", type=float, default=0.0)
    s.add_argument("--sy", type=float, required=True)

    b = sub.add_parser("bolt", help="metric bolt preload, torque and safety factors")
    b.add_argument("--d", type=float, required=True, help="nominal diameter, mm")
    b.add_argument("--pitch", type=float, required=True, help="thread pitch, mm")
    b.add_argument("--sp", type=float, required=True, help="proof strength, MPa")
    b.add_argument("--load", type=float, required=True, help="external tensile load, N")
    b.add_argument("--c", type=float, default=0.25, help="joint stiffness constant")
    b.add_argument("--k", type=float, default=0.2, help="nut factor")

    args = p.parse_args(argv)

    if args.cmd == "axial":
        print(f"Axial stress: {stress.axial_stress(args.force, args.area):.2f}")

    elif args.cmd == "vonmises":
        s1, s2, tmax, ang = stress.principal_stresses_2d(args.sx, args.sy, args.txy)
        vm = stress.von_mises_2d(args.sx, args.sy, args.txy)
        print(f"sigma_1 = {s1:.2f}, sigma_2 = {s2:.2f}, angle = {ang:.1f} deg")
        print(f"Max in-plane shear = {tmax:.2f}")
        print(f"Von Mises = {vm:.2f}")

    elif args.cmd == "fos":
        print(f"Factor of safety: {safety.static_fos(args.strength, args.stress):.2f}")

    elif args.cmd == "goodman":
        sm, sa = safety.mean_and_alternating(args.smax, args.smin)
        print(f"Mean stress = {sm:.2f}, alternating stress = {sa:.2f}")
        print(f"Goodman n = {safety.goodman_fos(sa, sm, args.se, args.sut):.2f}")
        print(f"Gerber n  = {safety.gerber_fos(sa, sm, args.se, args.sut):.2f}")
        if args.sy:
            print(f"Soderberg n = {safety.soderberg_fos(sa, sm, args.se, args.sy):.2f}")

    elif args.cmd == "shaft":
        sec = sections.solid_round(args.d)
        sb = stress.bending_stress(args.moment, sec["c"], sec["I"])
        tau = stress.torsional_shear_stress(args.torque, sec["c"], sec["J"])
        vm = stress.von_mises_2d(sb, 0, tau)
        print(f"Bending stress = {sb:.2f}, torsional shear = {tau:.2f}")
        print(f"Von Mises = {vm:.2f}")
        print(f"Factor of safety (yield) = {safety.static_fos(args.sy, vm):.2f}")

    elif args.cmd == "bolt":
        at = bolts.tensile_stress_area_metric(args.d, args.pitch)
        fi = bolts.preload(args.sp, at)
        t = bolts.tightening_torque(fi, args.d, args.k)
        print(f"Stress area = {at:.2f} mm^2")
        print(f"Preload = {fi:.0f} N, tightening torque = {t:.1f} N*m")
        print(f"Load factor (yield) = {bolts.bolt_load_fos(args.sp, at, fi, args.load, args.c):.2f}")
        print(f"Separation factor = {bolts.separation_fos(fi, args.load, args.c):.2f}")


if __name__ == "__main__":
    main()
