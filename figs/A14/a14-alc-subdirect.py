"""A14, Chapter 6, fig:alc-subdirect. The ring Z inside the product of the Z/p over the primes p, drawn for p = 2, 3,
5, 7. Each column lists the residues modulo one prime, and the integers 4 and 9 are threads through the columns.
Checked: 4 and 9 have different residues modulo 2, 3 and 7 and the same residue modulo 5."""

from mhb.figlib import figure

PRIMES = [2, 3, 5, 7]
THREADS = {4: "series1", 9: "series2"}
assert [4 % p == 9 % p for p in PRIMES] == [False, False, True, False]

DX, DY = 1.0, 0.3

ALT = ("Four columns of dots, headed Z/2, Z/3, Z/5 and Z/7, with the residues 0 up to p - 1 from the bottom. A "
       "scale at the left gives the numbers 0 to 6, and dots follow the last column. A line of one color joins the "
       "residues of 4: 0, 1, 4, 4. A line of a second color joins the residues of 9: 1, 0, 4, 2. The two lines "
       "share a dot only in the column of 5.")


@figure("a14-alc-subdirect", size=(3.6, 1.7), alt=ALT)
def subdirect(c):
    for k, p in enumerate(PRIMES):
        for r in range(p):
            c.point((k * DX, r * DY), r=1.3, color="muted")
        c.label((k * DX, 6.4 * DY), rf"\mathbb{{Z}}/{p}", pos="above", size="scriptsize")
    for r in range(7):
        c.label((-0.55, r * DY), str(r), pos="center", size="tiny", color="muted")
    c.label((4 * DX, 1.5 * DY), r"\cdots", pos="center")
    for n, col in THREADS.items():
        pts = [(k * DX, (n % p) * DY) for k, p in enumerate(PRIMES)]
        c.polyline(pts, color=col, width=1.0)
        for q in pts:
            c.point(q, r=1.8, color=col)
        c.label((3 * DX + 0.15, (n % 7) * DY), str(n), pos="right", color=col, size="scriptsize")
