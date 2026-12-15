"""The data of S13 Chapter 4: spread. Imported only by the figures of the chapter."""

LINE_A = [5, 5, 6, 6, 6, 6, 6, 7, 7]
LINE_B = [1, 2, 4, 5, 6, 8, 8, 10, 10]
ODD11 = [3, 5, 6, 8, 9, 10, 12, 13, 15, 18, 20]
EVEN10 = [2, 4, 5, 7, 8, 10, 11, 13, 14, 17]
HOMEWORK = [20, 22, 25, 27, 28, 30, 31, 33, 35, 37, 40, 44]
HOMEWORK_BIG = HOMEWORK[:-1] + [80]
MAD_A = [4, 5, 6, 7, 8]
MAD_B = [2, 3, 6, 9, 10]


def bracket(c, x0, x1, y, words, size="scriptsize", color="ink", below=False):
    """A horizontal span from x0 to x1 at height y, with end ticks and the words above (or below) its middle."""
    c.path([(x0, y), (x1, y)], color=color, width=0.8, arrow="<->")
    c.text(((x0 + x1) / 2, y), words, pos="below" if below else "above", size=size, gap=1.5)
