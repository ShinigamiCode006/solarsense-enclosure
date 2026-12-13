"""Lid: 3 mm plate, notched locating lip, screw holes, solar frame + panel pocket + wire hole."""
from pathlib import Path
from build123d import *
from solarsense_params import *

L, W = LID["L"], LID["W"]
T = LID["thickness"]
Z0 = H_BASE                                  # underside of the plate sits on the base rim
PX, PY = POST_XY
POST_CENTERS = [(sx * PX, sy * PY) for sx in (-1, 1) for sy in (-1, 1)]


def make_lid() -> Part:
    c = LID["lip_clearance"]
    lip_outer = (BODY["inner_L"] - 2 * c, BODY["inner_W"] - 2 * c)
    lip_inner = (lip_outer[0] - 2 * LID["lip_thickness"], lip_outer[1] - 2 * LID["lip_thickness"])
    px, py = PANEL_CENTER
    fw, fh, ft = SOLAR["frame_outer"]
    ow, oh = SOLAR["frame_opening"]

    with BuildPart() as p:
        # plate
        with BuildSketch(Plane.XY.offset(Z0)):
            RectangleRounded(L, W, BODY["corner_r"])
        extrude(amount=T)
        fillet(p.edges().group_by(Axis.Z)[-1], BODY["edge_r"])

        # locating lip below the plate, notched around the 4 posts
        with BuildSketch(Plane.XY.offset(Z0 - LID["lip_depth"])):
            RectangleRounded(*lip_outer, BODY["inner_corner_r"] - c)
            RectangleRounded(*lip_inner, 0.5, mode=Mode.SUBTRACT)
            with Locations(*POST_CENTERS):
                Circle(POSTS["outer_d"] / 2 + c, mode=Mode.SUBTRACT)
        extrude(amount=LID["lip_depth"])

        # M3 clearance holes over the posts
        for x, y in POST_CENTERS:
            with Locations((x, y, Z0 + T / 2)):
                Cylinder(LID["screw_hole_d"] / 2, T + 2, mode=Mode.SUBTRACT)

        # panel pocket in the lid top, then the raised frame around it
        with BuildSketch(Plane.XY.offset(Z0 + T - SOLAR["recess_depth"])):
            with Locations((px, py)):
                Rectangle(ow, oh)
        extrude(amount=SOLAR["recess_depth"], mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XY.offset(Z0 + T)):
            with Locations((px, py)):
                RectangleRounded(fw, fh, 2)
                Rectangle(ow, oh, mode=Mode.SUBTRACT)
        extrude(amount=ft)

        # wire hole inside the opening
        with Locations((px + ow / 2 - SOLAR["wire_hole_d"], py, Z0 + T / 2)):
            Cylinder(SOLAR["wire_hole_d"] / 2, T + 2, mode=Mode.SUBTRACT)
    return p.part


if __name__ == "__main__":
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    part = make_lid()
    export_step(part, str(out / "lid.step"))
    export_stl(part, str(out / "lid.stl"))
    bb = part.bounding_box()
    print(f"lid: volume={part.volume:.0f} mm3, size={bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}, valid={part.is_valid}")
