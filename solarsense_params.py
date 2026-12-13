"""
SolarSense enclosure: parameter block (v2, decisions A-D locked)
Tags: [P] poster  [D] derived  [C] agreed design default  [TODO] measure/decide
All units in mm.
"""

# ---------------- LAYOUT DECISIONS ----------------
LAYOUT = dict(
    front="16x2 LCD",                 # 180 mm wall
    rear="camera bracket + cable hole",  # 180 mm wall  (A: changed from poster, which shows right wall)
    left="USB-C 5V power input",      # 130 mm wall  (C)
    right="ventilation slots",        # 130 mm wall
    top="solar panel frame on lid",
)

# ---------------- BODY ----------------
BODY = dict(
    L=180, W=130, H=65,       # [P]  TODO: confirm H includes lid + feet or not
    wall=3,                   # [P]
    base_thickness=3,         # [C]
    corner_r=5,               # [C] outer vertical corners
    edge_r=1,                 # [C] top/bottom edges
    inner_corner_r=2,         # [D] = corner_r - wall
)
BODY["inner_L"] = BODY["L"] - 2 * BODY["wall"]   # [D] 174
BODY["inner_W"] = BODY["W"] - 2 * BODY["wall"]   # [D] 124

# ---------------- LID ----------------
LID = dict(
    L=180, W=130, thickness=3,  # [P]
    lip_depth=2,                # [C]
    lip_thickness=2,            # [C]
    lip_clearance=0.3,          # [C] per side, verify with a test print
    screw_hole_d=3.2,           # [C] M3 clearance
    corner_notches=True,        # lip must be notched where posts sit
)

# ---------------- SCREW POSTS (4 corners) ----------------
POSTS = dict(
    count=4,
    outer_d=8,                  # [C]
    center_inset=7,             # [D] wall 3 + radius 4, post touches both walls
    insert_hole_d=None,         # [TODO] from YOUR heat-set insert datasheet (~4.0-4.6)
    height=None,                # [TODO] ends just below lid underside / lip
)

# ---------------- SOLAR PANEL + FRAME ----------------
SOLAR = dict(
    panel=(80, 60, 3),          # [P]
    frame_outer=(90, 70, 5),    # [P] decided: 70 mm, not the 120 label
    frame_opening=(80.5, 60.5), # [C]
    recess_depth=1.5,           # [C] TODO: clarify vs 3 mm panel / 5 mm frame
    retaining_clips=4,          # [C]
    wire_hole_d=6,              # [C]
    center_xy=None,             # [TODO] position on lid
)

# ---------------- LCD (front wall) ----------------
LCD = dict(
    opening=(66, 18),           # [P] provisional until real module measured
    bezel_recess=1.5,           # [C] leaves 1.5 mm of 3 mm wall, thin for FDM
    screw_holes=4,
    screw_hole_d=None,          # [TODO] M2.5 or M3, from module
    screw_spacing=None,         # [TODO] from module (typical 1602 ~75 x 31, verify)
    center_xz=None,             # [TODO]
)

# ---------------- PCB ----------------
PCB = dict(
    size=(100, 80),             # [P] reserved
    mount_holes=4,
    standoff_h=8,               # [C]
    hole_d=3.2,                 # [C]
    hole_spacing=None,          # [TODO] from your real PCB
    position_xy=None,           # [TODO]
)

# ---------------- CAMERA BRACKET (detachable, rear wall) ----------------
CAM = dict(
    wall="rear",                # [A]
    detachable=True,            # [D] 2x M3 screws, print the arm lying flat
    attach_screws=2,
    thickness=4,                # [P]
    height=90, reach=65,        # [P]
    top_plate=(50, 40),         # [P]
    front_plate=(50, 25),       # [P] note: 25 is plate height, not bracket width
    slot_size=(12, 3.2),        # [C] length x width
    gusset_thickness=4,         # [C]
    wall_reinforcement=None,    # [TODO] thicker pad or insert posts behind the bolts
    x_offset=None,              # [TODO] so lens lands over panel center
    cable_hole=None,            # [TODO] near bracket on rear wall
    # TODO: ESP32-CAM ribbon is short. Use long-flex OV2640 or mount the board on the bracket.
)

# ---------------- VENTS (right wall) ----------------
VENTS = dict(
    wall="right",
    count=4,
    slot_size=(20, 3),          # [C]
    gap=5,                      # [C] between slots (pitch = 8)
    open_slots_ok=None,         # [TODO] outdoor use? open slots or membrane/none
)

# ---------------- FEET ----------------
FEET = dict(count=4, diameter=10, height=3, inset=None)   # [C], inset [TODO]

# ---------------- PORTS ----------------
PORTS = dict(
    power=dict(type="USB-C 5V", wall="left", size=None, position=None),  # [C], size/pos [TODO]
    # USB-C: use a breakout with 5.1k CC resistors or a plain C-to-C charger won't give 5V
)

# ---------------- PRINT ----------------
PRINT = dict(
    material="PETG",            # [B] ASA later for permanent outdoor use
    nozzle=0.4,                 # [screenshot] not the 0.6 option
    layer_h=0.2,                # [screenshot] 0.2 mm Standard Quality
    infill_pct=20,              # [screenshot]
    min_perimeters=4,           # [C] around posts so inserts hold
    bed_size=None,              # [TODO]
    tolerance=0.3,              # [C] tune after a fit-test print
)


# ---------------- DERIVED + PLACEHOLDERS USED BY THE CAD SCRIPTS ----------------
# [D] = computed from the values above.  [PH] = placeholder, replace after measuring.
H_BASE = BODY["H"] - LID["thickness"]            # [D] 62, assumes H=65 is body incl. lid, feet extra
POST_XY = (BODY["L"] / 2 - POSTS["center_inset"],
           BODY["W"] / 2 - POSTS["center_inset"])  # [D] post centers at (+-X, +-Y)
POST_TOP = H_BASE                                  # [D] posts end flush with the rim; lid lip is notched around them
INSERT_HOLE_D = 4.2                                # [PH] M3 heat-set insert bore, check your insert datasheet
INSERT_DEPTH = 7                                   # [PH]
PANEL_CENTER = (-25, 15)                           # [PH] panel center on lid (x, y)
CAM_X = PANEL_CENTER[0]                            # [PH] bracket x so lens sits over the panel
MOUNT_ZONE_H = 25                                  # [D] part of the riser that bolts to the rear wall
BRACKET_BOLT_SPACING = 36                          # [PH] 2 vertical slots at +-18 from bracket center
LCD_CENTER_XZ = (0, H_BASE / 2)                    # [PH]
LCD_BEZEL_MARGIN = 5                               # [PH] bezel pocket = opening + 2*margin
USB_C_OPENING = (10, 4)                            # [PH] width x height incl. clearance
USB_C_Z = BODY["base_thickness"] + 10              # [PH]
CABLE_HOLE_D = 8                                   # [PH] camera cable hole, rear wall
CABLE_HOLE_Z = 25                                  # [PH]
VENT_Z_CENTER = H_BASE / 2                         # [PH]
FOOT_INSET = 15                                    # [PH]


def report_todos():
    blocks = dict(BODY=BODY, LID=LID, POSTS=POSTS, SOLAR=SOLAR, LCD=LCD, PCB=PCB,
                  CAM=CAM, VENTS=VENTS, FEET=FEET, PRINT=PRINT)
    for name, block in blocks.items():
        missing = [k for k, v in block.items() if v is None]
        if missing:
            print(f"{name:6s} -> {', '.join(missing)}")


if __name__ == "__main__":
    assert BODY["inner_L"] == 174 and BODY["inner_W"] == 124
    assert BODY["inner_corner_r"] == BODY["corner_r"] - BODY["wall"]
    assert POSTS["center_inset"] == BODY["wall"] + POSTS["outer_d"] / 2
    assert PCB["size"][0] < BODY["inner_L"] and PCB["size"][1] < BODY["inner_W"]
    print("Checks passed. Still to fill in:\n")
    report_todos()
