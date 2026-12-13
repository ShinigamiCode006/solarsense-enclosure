"""Assembly: places base, lid and bracket (each already modeled in assembly position) and checks for collisions."""
from itertools import combinations
from pathlib import Path
from build123d import *
from base import make_base
from lid import make_lid
from bracket import make_bracket


def overlap_volume(a: Part, b: Part) -> float:
    r = a.intersect(b)
    return 0.0 if r is None else r.volume


if __name__ == "__main__":
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)

    parts = {"base": make_base(), "lid": make_lid(), "bracket": make_bracket()}
    for n, prt in parts.items():
        prt.label = n

    print("Pairwise overlap volumes (mm3), should all be ~0:")
    ok = True
    for (na, a), (nb, b) in combinations(parts.items(), 2):
        v = overlap_volume(a, b)
        ok &= v < 1e-3
        print(f"  {na:8s} x {nb:8s}: {v:.4f}")

    asm = Compound(children=list(parts.values()), label="SolarSense")
    export_step(asm, str(out / "assembly.step"))
    bb = asm.bounding_box()
    print(f"assembly bbox: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm")
    print("RESULT:", "no collisions" if ok else "COLLISION, check dimensions")
