"""Base: rounded hollow shell, corner posts, LCD window, vents, USB-C, bracket holes, feet."""
from pathlib import Path
from build123d import *
from solarsense_params import *

L, W, WALL, FLOOR = BODY["L"], BODY["W"], BODY["wall"], BODY["base_thickness"]
IL, IW = BODY["inner_L"], BODY["inner_W"]
PX, PY = POST_XY
POST_CENTERS = [(sx * PX, sy * PY) for sx in (-1, 1) for sy in (-1, 1)]


def make_base() -> Part:
    with BuildPart() as p:
        # outer body, then 1 mm fillets on bottom and top outer edges
        with BuildSketch():
            RectangleRounded(L, W, BODY["corner_r"])
        extrude(amount=H_BASE)
        fillet(p.edges().group_by(Axis.Z)[0] + p.edges().group_by(Axis.Z)[-1], BODY["edge_r"])

        # hollow: 3 mm walls, 3 mm floor, open top
        with BuildSketch(Plane.XY.offset(FLOOR)):
            RectangleRounded(IL, IW, BODY["inner_corner_r"])
        extrude(amount=H_BASE, mode=Mode.SUBTRACT)

        # corner screw posts (flush with rim) + insert bores
        for x, y in POST_CENTERS:
            with Locations((x, y, FLOOR)):
                Cylinder(POSTS["outer_d"] / 2, POST_TOP - FLOOR,
                         align=(Align.CENTER, Align.CENTER, Align.MIN))
            with Locations((x, y, POST_TOP - INSERT_DEPTH)):
                Cylinder(INSERT_HOLE_D / 2, INSERT_DEPTH,
                         align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)

        # front wall (-Y): LCD window + shallow bezel pocket on the outside face
        lx, lz = LCD_CENTER_XZ
        ow, oh = LCD["opening"]
        with Locations((lx, -W / 2 + WALL / 2, lz)):
            Box(ow, WALL + 2, oh, mode=Mode.SUBTRACT)
        with Locations((lx, -W / 2 + LCD["bezel_recess"] / 2 - 0.5, lz)):
            Box(ow + 2 * LCD_BEZEL_MARGIN, LCD["bezel_recess"] + 1,
                oh + 2 * LCD_BEZEL_MARGIN, mode=Mode.SUBTRACT)

        # right wall (+X): vent slots (horizontal, stacked)
        sl, sh = VENTS["slot_size"]
        pitch = sh + VENTS["gap"]
        for i in range(VENTS["count"]):
            z = VENT_Z_CENTER + (i - (VENTS["count"] - 1) / 2) * pitch
            with Locations((L / 2 - WALL / 2, 0, z)):
                Box(WALL + 2, sl, sh, mode=Mode.SUBTRACT)

        # left wall (-X): USB-C opening
        uw, uh = USB_C_OPENING
        with Locations((-L / 2 + WALL / 2, 0, USB_C_Z)):
            Box(WALL + 2, uw, uh, mode=Mode.SUBTRACT)

        # rear wall (+Y): 2 bracket bolt holes + camera cable hole
        zb = H_BASE - MOUNT_ZONE_H / 2
        for dx in (-BRACKET_BOLT_SPACING / 2, BRACKET_BOLT_SPACING / 2):
            with Locations((CAM_X + dx, W / 2 - WALL / 2, zb)):
                Cylinder(LID["screw_hole_d"] / 2, WALL + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)
        with Locations((CAM_X, W / 2 - WALL / 2, CABLE_HOLE_Z)):
            Cylinder(CABLE_HOLE_D / 2, WALL + 2, rotation=(90, 0, 0), mode=Mode.SUBTRACT)

        # feet (below z=0)
        for sx in (-1, 1):
            for sy in (-1, 1):
                with Locations((sx * (L / 2 - FOOT_INSET), sy * (W / 2 - FOOT_INSET), -FEET["height"])):
                    Cylinder(FEET["diameter"] / 2, FEET["height"],
                             align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p.part


if __name__ == "__main__":
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    part = make_base()
    export_step(part, str(out / "base.step"))
    export_stl(part, str(out / "base.stl"))
    bb = part.bounding_box()
    print(f"base: volume={part.volume:.0f} mm3, size={bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}, valid={part.is_valid}")
