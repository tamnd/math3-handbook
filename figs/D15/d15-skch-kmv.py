"""D15, Chapter 6, fig:skch-kmv. The hash values of the items 1, ..., 40 under the function SplitMix of the chapter
code with the key 6, mapped into (0, 1), as in ex:skch-kmv.

The program computes the same 64-bit hash as the Go code, checks the ten smallest values to three digits,
V_(8) = 0.1988 and the estimate 7/V_(8) = 35.21.
"""

from mhb.figlib import figure, style

M64 = (1 << 64) - 1


def splitmix(key, x):
    z = key ^ ((x * 0x9E3779B97F4A7C15) & M64)
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return z ^ (z >> 31)


def unit(h):
    return ((h >> 11) + 0.5) / 2.0 ** 53


VALS = sorted(unit(splitmix(6, x)) for x in range(1, 41))
assert [f"{v:.3f}" for v in VALS[:10]] == ["0.012", "0.034", "0.056", "0.121", "0.122", "0.143", "0.153",
                                         "0.199", "0.203", "0.205"]
V8 = VALS[7]
assert f"{V8:.4f}" == "0.1988" and f"{7 / V8:.2f}" == "35.21"
assert 0 < VALS[0] and VALS[-1] < 1

ALT = ("A horizontal segment from 0 to 1 with ticks at 0, 0.25, 0.5, 0.75 and 1. Forty dots lie on it, spread over "
       "the whole segment. The eight dots nearest to 0 are filled and the other 32 are hollow. A vertical line "
       "at 0.1988 is labeled V sub 8 = 0.1988; the eighth filled dot sits on it.")


@figure("d15-skch-kmv", size=(4.5, 1.1), aspect="auto", alt=ALT)
def draw(c):
    c.segment((0, 0), (1, 0), color="ink", width=style.AXIS)
    for t in (0, 0.25, 0.5, 0.75, 1):
        c.tick((t, 0), (0, 1))
        c.label((t, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6)
    c.segment((V8, -0.6), (V8, 1.0), color="series2", width=style.VECTOR, dash="dashed")
    c.label((V8, 1.0), r"V_{(8)} = 0.1988", pos="above right", size="footnotesize", gap=1)
    for j in list(range(8, len(VALS))) + list(range(8)):
        v = VALS[j]
        c.point((v, 0), color="series1", hollow=j >= 8, r=1.8)
