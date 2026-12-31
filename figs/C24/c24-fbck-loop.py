"""C24, Chapter 1, fig:fbck-loop. The block diagram of a closed loop.

The controller and the plant are two boxes. The control u goes from the controller to the plant, the disturbance d
comes into the plant from above, and the state x leaves the plant. A measurement takes x back along the bottom to the
controller. The program computes the corners of the paths from the boxes and checks that no path crosses a box.
"""

from mhb.figlib import figure

H = 0.8                                  # the height of a box
CTRL = (0.0, 0.0, 1.9, H)                # x0, y0, x1, y1
PLANT = (3.0, 0.0, 4.9, H)
MID = H / 2
TAP = 5.6                                # where the measurement leaves the output line
BOTTOM = -0.65
LEFT = -0.6

U_PATH = [(CTRL[2], MID), (PLANT[0], MID)]
D_PATH = [((PLANT[0] + PLANT[2]) / 2, H + 0.75), ((PLANT[0] + PLANT[2]) / 2, H)]
X_PATH = [(PLANT[2], MID), (6.5, MID)]
BACK = [(TAP, MID), (TAP, BOTTOM), (LEFT, BOTTOM), (LEFT, MID), (CTRL[0], MID)]


def inside(p, box):
    return box[0] < p[0] < box[2] and box[1] < p[1] < box[3]


for path in (U_PATH, D_PATH, X_PATH, BACK):
    for (p, q) in zip(path, path[1:]):
        for k in range(1, 20):
            m = (p[0] + k / 20 * (q[0] - p[0]), p[1] + k / 20 * (q[1] - p[1]))
            assert not inside(m, CTRL) and not inside(m, PLANT)
assert X_PATH[0][0] < TAP < X_PATH[1][0]

ALT = ("A block diagram. A box marked controller on the left sends an arrow marked u to a box marked plant on the "
       "right. An arrow marked d comes down into the plant from above. An arrow marked x leaves the plant to the "
       "right. From it a line goes down, back to the left along the bottom, marked measurement, and up into the "
       "controller.")


@figure("c24-fbck-loop", size=(4.25, 1.5), aspect="equal", alt=ALT)
def loop(a):
    a.view(-1.0, 7.0, -1.05, 1.75)
    for box, name in ((CTRL, "controller"), (PLANT, "plant")):
        a.rounded_rect(*box, 0.12, color="ink")
        a.text(((box[0] + box[2]) / 2, MID), name)
    a.arrow(*U_PATH, label="u", pos="above", at=0.5)
    a.arrow(*D_PATH, label="d", pos="right", at=0.0)
    a.arrow(*X_PATH, label="x", pos="above")
    a.path(BACK[:-1], color="ink")
    a.arrow(BACK[-2], BACK[-1])
    a.point((TAP, MID), r=1.4)
    a.text(((TAP + LEFT) / 2, BOTTOM), "measurement", pos="below", color="muted")
