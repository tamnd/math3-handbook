"""A1, Chapter 2, fig:lights-out.

The game Lights Out on a 5 by 5 board. Pressing a square switches it and the squares next to it
(up, down, left, right): on the board on the left, pressing the marked square gives the board on
the right. The question of the exercise is which boards can be turned all dark."""

N = 5
PRESS = (1, 2)          # row, column of the pressed square
START = {(0, 0), (1, 1), (2, 2), (3, 1), (4, 4), (1, 3)}


def neighbours(r, c):
    for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= r + dr < N and 0 <= c + dc < N:
            yield (r + dr, c + dc)


def board(lit, dx, mark=None):
    out = []
    s = 0.55
    for r in range(N):
        for c in range(N):
            x, y = dx + c * s, -r * s
            fill = "accent!70" if (r, c) in lit else "white"
            out.append(f"\\filldraw[fill={fill}, draw=muted, line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + s:.2f},{y - s:.2f});")
            if mark == (r, c):
                out.append(f"\\draw[ink, line width=1.6pt] ({x + 0.04:.2f},{y - 0.04:.2f}) rectangle ({x + s - 0.04:.2f},{y - s + 0.04:.2f});")
    return out


def tikz() -> str:
    after = set(START)
    for q in neighbours(*PRESS):
        after ^= {q}
    out = board(START, 0, PRESS) + board(after, 4.2)
    out.append("\\node[ink, font=\\small, anchor=north] at (1.375,-2.95) {(a) before};")
    out.append("\\node[ink, font=\\small, anchor=north] at (5.575,-2.95) {(b) after};")
    out.append("\\draw[ink, line width=0.9pt, -{Stealth[length=6pt]}] (3.05,-1.37) -- (3.95,-1.37) ;")
    return "\n".join(out)
