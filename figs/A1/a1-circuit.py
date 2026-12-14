"""A1, Chapter 2, fig:circuit.

A circuit with two batteries and three resistors. The currents I1, I2, I3 are the unknowns;
the arrows show the directions that we guess. Kirchhoff's laws give I1 - I2 + I3 = 0 at the junction
A, 2 I1 + 4 I2 = 14 round the left loop and 4 I2 + 2 I3 = 6 round the right loop. The solution is
I1 = 3, I2 = 2, I3 = -1: the current in the right branch flows against the arrow."""

from fractions import Fraction

E1, E2 = 14, 6          # volts
R1, R2, R3 = 2, 4, 2    # ohms
XS = (0.0, 3.2, 6.4)    # the three branches
TOP, BOT = 3.6, 0.0


def currents():
    # Eliminate by hand, exactly as the text does: I1 = (E1 - R2 I2)/R1, I3 = (E2 - R2 I2)/R3.
    i2 = Fraction(E1, R1) + Fraction(E2, R3)
    i2 /= 1 + Fraction(R2, R1) + Fraction(R2, R3)
    i1 = (E1 - R2 * i2) / R1
    i3 = (E2 - R2 * i2) / R3
    assert i1 - i2 + i3 == 0
    return i1, i2, i3


def resistor(x, y0, y1, label):
    """A zigzag from y0 up to y1 on the wire x."""
    n, w = 6, 0.18
    pts = [(x, y0)]
    for k in range(n):
        pts.append((x + (w if k % 2 == 0 else -w), y0 + (k + 0.5) * (y1 - y0) / n))
    pts.append((x, y1))
    path = " -- ".join(f"({a:.2f},{b:.2f})" for a, b in pts)
    return [f"\\draw[ink, line width=0.8pt] {path};",
            f"\\node[ink, font=\\small, anchor=west] at ({x + 0.3:.2f},{(y0 + y1) / 2:.2f}) {{${label}\\,\\Omega$}};"]


def battery(x, y, label):
    """A battery whose plus side (the long plate) is on top."""
    return [f"\\fill[white] ({x - 0.4:.2f},{y - 0.12:.2f}) rectangle ({x + 0.4:.2f},{y + 0.12:.2f});",
            f"\\draw[ink, line width=0.8pt] ({x - 0.38:.2f},{y + 0.1:.2f}) -- ({x + 0.38:.2f},{y + 0.1:.2f});",
            f"\\draw[ink, line width=2.2pt] ({x - 0.2:.2f},{y - 0.1:.2f}) -- ({x + 0.2:.2f},{y - 0.1:.2f});",
            f"\\node[ink, font=\\scriptsize] at ({x - 0.55:.2f},{y + 0.25:.2f}) {{$+$}};",
            f"\\node[ink, font=\\small, anchor=west] at ({x + 0.45:.2f},{y:.2f}) {{${label}\\,\\mathrm{{V}}$}};"]


def current(x, y, up, label):
    a, b = (y - 0.3, y + 0.3) if up else (y + 0.3, y - 0.3)
    return [f"\\draw[accent, line width=0.8pt, -{{Stealth[length=5pt]}}] ({x - 0.5:.2f},{a:.2f}) -- ({x - 0.5:.2f},{b:.2f});",
            f"\\node[accent, font=\\small, anchor=east] at ({x - 0.6:.2f},{y:.2f}) {{${label}$}};"]


def tikz() -> str:
    i1, i2, i3 = currents()
    out = [f"\\draw[ink, line width=0.8pt] ({XS[0]},{BOT}) rectangle ({XS[2]},{TOP});",
           f"\\draw[ink, line width=0.8pt] ({XS[1]},{BOT}) -- ({XS[1]},{TOP});"]
    # cut gaps for the parts: white boxes over the wire, then the parts
    for x, y0, y1 in [(XS[0], 2.2, 3.1), (XS[1], 1.3, 2.3), (XS[2], 2.2, 3.1)]:
        out.append(f"\\fill[white] ({x - 0.25:.2f},{y0:.2f}) rectangle ({x + 0.25:.2f},{y1:.2f});")
    out += resistor(XS[0], 2.2, 3.1, R1)
    out += resistor(XS[1], 1.3, 2.3, R2)
    out += resistor(XS[2], 2.2, 3.1, R3)
    out += battery(XS[0], 1.1, E1)
    out += battery(XS[2], 1.1, E2)
    out += current(XS[0], 1.8, True, "I_1")
    out += current(XS[1], 0.8, False, "I_2")
    out += current(XS[2], 1.8, True, "I_3")
    for y, lab, anc in [(TOP, "A", "south"), (BOT, "B", "north")]:
        out.append(f"\\fill[ink] ({XS[1]},{y}) circle (2.2pt) node[anchor={anc}, font=\\small] {{${lab}$}};")
    assert (i1, i2, i3) == (3, 2, -1)   # the values that the text finds
    return "\n".join(out)
