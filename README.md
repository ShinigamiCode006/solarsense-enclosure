# SolarSense enclosure (build123d)

Three separate bodies, one script each, all driven by `solarsense_params.py`.

| File | What it does |
|---|---|
| `solarsense_params.py` | All dimensions. `[P]` poster, `[C]` agreed default, `[D]` derived, `[PH]` placeholder, `[TODO]` unknown. Run it to list what's still open. |
| `base.py` | Rounded hollow shell, 4 corner posts with insert bores, LCD window + bezel pocket (front, -Y), vents (right, +X), USB-C opening (left, -X), bracket holes + cable hole (rear, +Y), 4 feet |
| `lid.py` | 3 mm plate, notched 2 mm locating lip, M3 holes, solar frame + panel pocket + wire hole |
| `bracket.py` | Riser, 65 mm arm, gusset, 2 vertical mount slots, 4 camera slots |
| `assembly.py` | Builds all three, prints pairwise overlap volumes, exports `assembly.step` |
| `output/` | STEP + STL for each part and the assembly |

## Run
```
py -3.11 -m venv venv && venv\Scripts\activate
pip install build123d
python base.py && python lid.py && python bracket.py && python assembly.py
```

## Assumptions (change in params, then re-run)
- H = 65 mm is body + lid; the 3 mm feet are extra (total height 68 mm).
- Posts end flush with the rim; the lid lip is notched around them.
- Bracket height 90 mm includes the 25 mm zone that bolts to the rear wall.
- Front wall = -Y, rear = +Y, left = -X, right = +X.

## Placeholders to replace (all marked `[PH]` in params)
Insert bore (4.2), panel center, LCD position and bezel size, USB-C opening and height, cable hole, vent height, foot inset, bracket bolt spacing.

## Not modeled yet
PCB standoffs (need real hole spacing), LCD screw holes, solar retaining clips, camera lens opening, wall reinforcement behind bracket bolts.

## Print orientation (set in your slicer)
Base: open side up. Lid: flip so the outer face is down. Bracket: lay it on its side so layers run along the arm.

![SolarSense preview](docs/solarsense_preview.png)

[Download the MDF mock-up blueprint (PDF)](docs/SolarSense_Mockup_Blueprint.pdf?raw=true)
