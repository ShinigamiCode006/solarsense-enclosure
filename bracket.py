"""Camera bracket: riser (bolts to rear wall), top arm, gusset, slotted camera plate."""
from pathlib import Path
from build123d import *
from solarsense_params import *

T = CAM["thickness"]
W_BR = CAM["front_plate"][0]                 # 50 mm bracket width
Y_WALL = BODY["W"] / 2                       # outer face of the rear wall
Z_BOT = H_BASE - MOUNT_ZONE_H                # bottom of the riser
Z_TOP = Z_BOT + CAM["height"]                # top of the arm
SLOT_L, SLOT_W = CAM["slot_size"]


def make_bracket() -> Part:
    x = CAM_X
    with BuildPart() as p:
        # riser against the rear wall (outside)
        with Locations((x, Y_WALL + T / 2, (Z_BOT + Z_TOP) / 2)):
            Box(W_BR, T, CAM["height"])
        # arm reaching over the lid (65 mm from the riser's back face)
        with Locations((x, Y_WALL + T - CAM["reach"] / 2, Z_TOP - T / 2)):
            Box(W_BR, CAM["reach"], T)
        # gusset (triangle in the YZ plane, centered on the bracket)
        g = CAM["gusset_thickness"]
        with BuildSketch(Plane.YZ.offset(x)):
            Polygon((Y_WALL, Z_TOP - T), (Y_WALL - 30, Z_TOP - T), (Y_WALL, Z_TOP - T - 30),
                    align=None)
        extrude(amount=g / 2, both=True)

        # 2 vertical mounting slots through the riser
        zc = Z_BOT + MOUNT_ZONE_H / 2
        with BuildSketch(Plane(origin=(x, Y_WALL - 1, zc), x_dir=(1, 0, 0), z_dir=(0, 1, 0))):
            with Locations((-BRACKET_BOLT_SPACING / 2, 0), (BRACKET_BOLT_SPACING / 2, 0)):
                SlotOverall(SLOT_L, SLOT_W, rotation=90)
        extrude(amount=T + 2, mode=Mode.SUBTRACT)

        # 4 camera slots through the arm (outer 40 mm of the arm = camera plate)
        y_tip = Y_WALL + T - CAM["reach"]
        rows = (y_tip + 10, y_tip + 30)
        with BuildSketch(Plane.XY.offset(Z_TOP - T - 1)):
            with Locations(*[(x + dx, y) for dx in (-14, 14) for y in rows]):
                SlotOverall(SLOT_L, SLOT_W)
        extrude(amount=T + 2, mode=Mode.SUBTRACT)
    return p.part


if __name__ == "__main__":
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    part = make_bracket()
    export_step(part, str(out / "bracket.step"))
    export_stl(part, str(out / "bracket.stl"))
    bb = part.bounding_box()
    print(f"bracket: volume={part.volume:.0f} mm3, size={bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}, valid={part.is_valid}")
