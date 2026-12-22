"""Table fork: a curved strip (side profile) cut to a fork outline (top view).

X runs from the handle end (0) to the tine tips, Y is the width, Z is up.
"""

import math

import build123d as bd
from cad import model

LENGTH = 195.0
HEAD_WIDTH = 25.0
TINES = 4
SLOT_ROOT_X = 146.0  # where the slots between the tines begin
SLOT_ROOT_WIDTH = 2.8
SLOT_TIP_WIDTH = 4.2
EDGE_RADIUS = 0.5

# Side view centreline: x, z, thickness. It overruns both ends of the outline, which trims it.
SIDE = [
    (-5, 2.4, 2.6),
    (35, 7.5, 2.6),
    (75, 12.0, 2.8),
    (108, 13.0, 3.2),
    (130, 7.0, 2.6),
    (150, 2.5, 2.2),
    (172, 4.5, 2.0),
    (LENGTH, 13.0, 1.6),
    (LENGTH + 5, 15.3, 1.5),
]

# Top view half outline: x, half width.
OUTLINE = [
    (9.5, 9.5),  # the handle ends in a half circle of this radius
    (60, 6.6),
    (105, 3.6),
    (120, 5.0),
    (134, 11.0),
    (146, HEAD_WIDTH / 2),
    (170, HEAD_WIDTH / 2 - 0.35),
    (LENGTH, HEAD_WIDTH / 2 - 0.7),
]


def side_strip():
    """The curved strip, wider than the fork."""
    upper, lower = [], []
    for i, (x, z, thickness) in enumerate(SIDE):
        x0, z0, _ = SIDE[max(i - 1, 0)]
        x1, z1, _ = SIDE[min(i + 1, len(SIDE) - 1)]
        run = math.hypot(x1 - x0, z1 - z0)
        nx, nz = -(z1 - z0) / run, (x1 - x0) / run
        upper.append((x + nx * thickness / 2, 0, z + nz * thickness / 2))
        lower.append((x - nx * thickness / 2, 0, z - nz * thickness / 2))
    face = bd.make_face(
        [
            bd.Spline(*upper),
            bd.Line(upper[-1], lower[-1]),
            bd.Spline(*lower),
            bd.Line(lower[0], upper[0]),
        ]
    )
    # One extrusion, not both ways from the middle: a seam there makes the edge fillet fail.
    return bd.extrude(bd.Pos(0, -30, 0) * face, amount=60, dir=(0, 1, 0))


def slot(y):
    """One gap between two tines: round at the root, wider at the tips."""
    r, tip, end = SLOT_ROOT_WIDTH / 2, SLOT_TIP_WIDTH / 2, LENGTH + 5
    wedge = bd.make_face(
        bd.Polyline(
            (SLOT_ROOT_X, y - r), (end, y - tip), (end, y + tip), (SLOT_ROOT_X, y + r), close=True
        )
    )
    return wedge + bd.Pos(SLOT_ROOT_X, y) * bd.Circle(r)


def top_outline():
    right = [(x, w) for x, w in OUTLINE]
    left = [(x, -w) for x, w in OUTLINE]
    face = bd.make_face(
        [
            bd.Spline(*right, tangents=[(1, 0), (1, -0.014)]),
            bd.Line(right[-1], left[-1]),
            bd.Spline(*left, tangents=[(1, 0), (1, 0.014)]),
            bd.ThreePointArc(left[0], (0, 0), right[0]),
        ]
    )
    # Equal tines: one tine plus one slot between slot centres.
    pitch = (HEAD_WIDTH + SLOT_ROOT_WIDTH) / TINES
    for i in range(TINES - 1):
        face -= slot((i - (TINES - 2) / 2) * pitch)
    # Round each tine tip.
    tips = [v for v in face.vertices() if v.X > LENGTH - 1]
    assert len(tips) == 2 * TINES
    return bd.fillet(tips, 1.1)


def fork_body():
    body = side_strip() & bd.extrude(top_outline(), amount=60, both=True)
    body = body.solids()[0]
    rim = [e for e in body.edges() if not is_upright(e)]
    body = bd.fillet(rim, EDGE_RADIUS)
    body = body.solids()[0]
    assert body.is_valid
    assert abs(body.bounding_box().size.X - LENGTH) < 0.1
    body.label = "fourchette"
    body.color = "#c4c8cc"
    return body


def is_upright(edge):
    """An edge through the thickness, not on the upper or lower rim."""
    a, b = edge.position_at(0), edge.position_at(1)
    return edge.length < 4 and abs(a.Y - b.Y) < 1e-3 and abs(a.Z - b.Z) > 1


@model
def fourchette():
    return fork_body()


if __name__ == "__main__":
    fourchette()
