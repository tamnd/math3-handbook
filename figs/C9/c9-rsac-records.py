"""C9, Chapter 5, fig:rsac-records. The bit lengths of factored RSA challenge numbers against the year.

The program reads the table below, where each row names its source in refs/. A filled point has a refereed paper,
an open point is a report on a web page. The dashed line is the smallest modulus of FIPS 186-5 (fips1865), 2048 bits.
The years are given to the month as in the text: RSA-129 April 1994, RSA-768 December 2009, RSA-240 November
2019, RSA-250 February 2020, RSA-260 and RSA-896 September 2026.
"""

from mhb.figlib import figure, style

# name, year with month/12, bits, source key, refereed
TABLE = [
    ("RSA-129", 1994 + 3 / 12, 426, "atkins1995", True),
    ("RSA-768", 2009 + 11 / 12, 768, "kleinjung2010", True),
    ("RSA-240", 2019 + 10 / 12, 795, "boudot2020", True),
    ("RSA-250", 2020 + 1 / 12, 829, "boudot2020", True),
    ("RSA-260", 2026 + 8 / 12, 862, "lu2026rsa", False),
    ("RSA-896", 2026 + 8 / 12, 896, "weis2026rsa", False),
]
FLOOR = 2048
assert all(row[3] for row in TABLE)
assert [r[0] for r in TABLE if not r[4]] == ["RSA-260", "RSA-896"]
assert max(r[2] for r in TABLE) < FLOOR

ALT = ("Six points of bit length against year, from 1990 to 2030, with a dashed line at 2048 bits. Filled points: "
       "RSA-129 with 426 bits in 1994, RSA-768 with 768 bits in 2009, RSA-240 with 795 bits in 2019 and RSA-250 with "
       "829 bits in 2020. Open points: RSA-260 with 862 bits and RSA-896 with 896 bits, both in 2026. All points lie "
       "far below the dashed line.")

WHERE = {"RSA-129": "above", "RSA-768": "above left", "RSA-240": "below right", "RSA-250": "above left",
         "RSA-260": "below", "RSA-896": "above"}


@figure("c9-rsac-records", size=(4.6, 2.5), aspect="auto", alt=ALT)
def records(c):
    c.axes(1990, 2030, 0, 2200, xlabel="year", ylabel="bits", xticks=(1990, 2000, 2010, 2020, 2030),
           yticks=(0, 500, 1000, 1500, 2048), origin=(1990, 0), zero="", over=1.0)
    c.segment((1990, FLOOR), (2030, FLOOR), color="series2", width=style.CTRL, dash="dashed")
    c.text((1991, FLOOR), "FIPS 186-5", pos="below right", size="scriptsize", color="series2")
    for name, year, bits, _key, refereed in TABLE:
        c.point((year, bits), color="series1", hollow=not refereed, r=2.0)
        c.text((year, bits), name, pos=WHERE[name], size="scriptsize", gap=3 if refereed else 6)
