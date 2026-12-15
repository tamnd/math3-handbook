"""S9, Chapter 8, fig:sint-compound. 10,000 at 10 % a year for 3 years, simple and compound side by side. Simple
interest adds 1000 each year. Compound interest also pays 10 % on the interest of the years before: 100 in year 2,
and 210 in year 3, so the columns reach 11,000, 12,100 and 13,310. The grey principal is cut short."""

from mhb.figlib import FULL, figure
from s9kit_sint import INTEREST, ON_INTEREST, PRINCIPAL, stack

U = 0.0009   # height of 1 of money for the interest


@figure("s9-sint-compound", size=(FULL, 2.6), alt="Pairs of columns for years 0 to 3. In each pair the simple column has the principal and one block of 1000 for each year; the compound column has the same blocks and a small dark block of interest on interest, 100 in year 2 and 310 in year 3.")
def compound(c):
    simple, comp = [10_000], [10_000]
    for _ in range(3):
        simple.append(simple[-1] + 1000)
        comp.append(comp[-1] * 11 // 10)
    assert comp == [10_000, 11_000, 12_100, 13_310]
    for t in range(4):
        x = 2.6 * t
        base = [(1.4, PRINCIPAL, r"10{,}000")] + [(1000 * U, INTEREST, "1000")] * t
        stack(c, x, base, w=0.95, top=f"{simple[t]:,}".replace(",", "{,}"), cut=True)
        extra = comp[t] - simple[t]
        parts = base + ([(extra * U, ON_INTEREST, "")] if extra else [])
        stack(c, x + 1.05, parts, w=0.95, top=f"{comp[t]:,}".replace(",", "{,}"), cut=True)
        c.text((x + 1.0, -0.3), f"year {t}", pos="center", size="small")
        c.text((x + 0.475, -0.7), "S", pos="center", size="footnotesize")
        c.text((x + 1.525, -0.7), "C", pos="center", size="footnotesize")
    c.text((10.5, 3.6), "S: simple", pos="right", size="small")
    c.text((10.5, 3.2), "C: compound", pos="right", size="small")
    c.polygon([(10.55, 2.55), (10.85, 2.55), (10.85, 2.85), (10.55, 2.85)], color="ink", width=0.6, fill=ON_INTEREST)
    c.text((10.95, 2.7), "interest on", pos="right", size="small")
    c.text((10.95, 2.32), "interest", pos="right", size="small")
