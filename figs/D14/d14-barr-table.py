"""D14, Chapter 9, fig:barr-table. Five statements and the three tests."""

from mhb.figlib import figure, tint

ROWS = [(r"\mathrm{P} \neq \mathrm{EXP}", ("yes", "yes", "-")),
        (r"\oplus \notin \mathrm{AC}^0", ("no", "-", "yes")),
        (r"\mathrm{PSPACE} \subseteq \mathrm{IP}", ("no", "yes", "-")),
        (r"\mathrm{NEXP} \not\subseteq \mathrm{ACC}^0", ("no", "no", "see text")),
        (r"\mathrm{P} \neq \mathrm{NP}", ("no", "no", "cannot"))]
HEAD = ("every oracle", "algebrizes", "natural proof")

ALT = ("A table with five rows and the three columns every oracle, algebrizes, natural proof. P is not EXP: yes, yes, dash. The parity is not in AC 0: no, dash, yes. "
       "PSPACE is in IP: no, yes, dash. NEXP is not in ACC 0: no, no, see text. P is not NP: no, no, cannot. The cells with the word yes are shaded.")


@figure("d14-barr-table", size=(5.0, 2.05), alt=ALT)
def draw(c):
    for j, h in enumerate(HEAD):
        c.text((4.6 + 2.6 * j, 5.5), h, size="small")
    c.segment((0, 5.05), (11.1, 5.05), width=0.9)
    for i, (name, cells) in enumerate(ROWS):
        y = 4.5 - i
        c.label((1.6, y), name, pos="center", size="small")
        for j, w in enumerate(cells):
            x = 4.6 + 2.6 * j
            c.rounded_rect(x - 1.2, y - 0.4, x + 1.2, y + 0.4, 0.08, color="muted", width=0.6, fill=tint("accent", 0.75) if w == "yes" else "white")
            if w == "-":
                c.segment((x - 0.15, y), (x + 0.15, y), width=0.8, color="muted")
            else:
                c.text((x, y), w, size="small")
    c.view(-0.1, 11.2, -0.05, 5.95)
