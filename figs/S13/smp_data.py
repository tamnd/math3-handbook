"""The data of S13 Chapter 6: samples. Imported only by the figures of the chapter. The random choices come from
a small fixed generator, so that every drawing gives the same pictures."""

from fractions import Fraction

SCHOOL = 600

# the minutes of reading last week of the 60 pupils of grade 7 at Mai's school
READ = [0, 0, 5, 10, 10, 15, 15, 20, 20, 20, 25, 25, 30, 30, 30, 30, 35, 35, 40, 40,
        40, 45, 45, 45, 50, 50, 50, 55, 55, 60, 60, 60, 60, 65, 65, 70, 70, 75, 75, 80,
        80, 85, 90, 90, 95, 100, 100, 105, 110, 115, 120, 120, 130, 140, 150, 160, 170, 180, 210, 240]
# the 10 pupils Leo meets in the library
LIBRARY = [45, 60, 90, 100, 120, 140, 160, 180, 210, 240]

# a table of random three-digit numbers, to choose 10 of the 600 pupils
DIGITS = [["482", "917", "056", "733", "482", "260", "615", "391"],
          ["004", "858", "127", "940", "573", "699", "238", "000"],
          ["341", "776", "519", "602", "088", "965", "447", "150"]]

# a small population of 10 values for the narrowing of the sample means
SMALL = [2, 3, 5, 6, 8, 9, 11, 12, 15, 19]


def chosen(rows, top=SCHOOL, size=10):
    """The cells (row, column) of the numbers taken from the table: from 1 to top, each once, until size."""
    seen, cells = [], []
    for i, row in enumerate(rows):
        for j, s in enumerate(row):
            v = int(s)
            if len(seen) < size and 1 <= v <= top and v not in seen:
                seen.append(v)
                cells.append((i, j))
    return seen, cells


def lcg(seed):
    """A fixed stream of whole numbers from 0 to 2^31 - 1."""
    x = seed
    while True:
        x = (1103515245 * x + 12345) % 2 ** 31
        yield x


def pick(n, k, seed, g=None):
    """k different places from 0 to n - 1, chosen by the fixed stream (or by the stream g)."""
    g = lcg(seed) if g is None else g
    out = []
    while len(out) < k:
        v = (next(g) >> 16) % n
        if v not in out:
            out.append(v)
    return out


def sample_means(pop, size, count, seed):
    """The means of `count` samples of `size` different members of pop."""
    g = lcg(seed)
    return [sum(Fraction(pop[i]) for i in pick(len(pop), size, 0, g)) / size for _ in range(count)]


def narrow(pop):
    """For each n from 1 to len(pop): the mean of the n smallest and the mean of the n largest values."""
    s = sorted(Fraction(v) for v in pop)
    return [(sum(s[:n]) / n, sum(s[-n:]) / n) for n in range(1, len(s) + 1)]
