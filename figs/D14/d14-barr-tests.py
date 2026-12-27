"""D14, Chapter 9, fig:barr-tests. The three tests as a path."""

from mhb.figlib import figure, tint

BOXES = [("oracle", "test"), ("polynomial", "test"), ("table", "test")]
OUT = [("an error", ""), ("an error", ""), ("an error, or no", "such family")]

ALT = ("A path from left to right. It starts at the word proof and goes through three shaded boxes with the names oracle test, polynomial test and table test, and ends at the words read it. "
       "From each box an arrow with the word fails goes down. Under the first two boxes stand the words an error, and under the third one an error, or no such family.")


@figure("d14-barr-tests", size=(5.0, 1.75), alt=ALT)
def draw(c):
    c.text((0.0, 2.6), "proof", size="small")
    last = 0.6
    for i, (a, b) in enumerate(BOXES):
        x = 2.6 + 3.1 * i
        c.arrow((last, 2.6), (x - 1.1, 2.6), width=0.9)
        c.rounded_rect(x - 1.1, 2.0, x + 1.1, 3.2, 0.12, color="accent", width=0.9, fill=tint("accent", 0.8))
        c.text((x, 2.83), a, size="small")
        c.text((x, 2.35), b, size="small")
        c.arrow((x, 2.0), (x, 0.95), width=0.9, color="muted")
        c.text((x + 0.55, 1.5), "fails", size="footnotesize")
        c.text((x, 0.65), OUT[i][0], size="small")
        if OUT[i][1]:
            c.text((x, 0.2), OUT[i][1], size="small")
        last = x + 1.1
    c.arrow((last, 2.6), (last + 0.8, 2.6), width=0.9)
    c.text((last + 1.45, 2.6), "read it", size="small")
    c.view(-0.6, 12.2, -0.1, 3.4)
