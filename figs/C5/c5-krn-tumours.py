"""C5, Chapter 11, fig:krn-tumours. Test errors of the Gaussian kernel SVM on the tumours: the 10 mean measurements of
the 569 tumours, split by seed 20261111 into 400 training and 169 test tumours (59 malignant) and standardized by the
training means and standard deviations. A row is a width sigma and a column a penalty C; each cell prints the number
of the 169 test tumours that SMO (to 10^-6) misclassifies, with darker cells for fewer errors. The least is 5, at
sigma = 2 and C = 1; with sigma = 0.5 and C = 0.1 every test tumour is called benign, 59 errors. The program checks
the whole table."""

from _krn import TUMOUR_PENALTIES, TUMOUR_WIDTHS, tumour_grid
from mhb.figlib import FULL, figure, tint

E = tumour_grid()
assert E.tolist() == [[59, 19, 19, 19, 19], [9, 9, 11, 11, 11], [11, 5, 7, 8, 10], [11, 8, 7, 6, 7],
                      [13, 8, 9, 8, 6]]

ALT = ("A five by five table of shaded cells. Rows are the widths 0.5, 1, 2, 4 and 8, columns the penalties 0.1, 1, "
       "10, 100 and 1000. The numbers are 59, 19, 19, 19, 19 in the first row; 9, 9, 11, 11, 11; 11, 5, 7, 8, 10; "
       "11, 8, 7, 6, 7; and 13, 8, 9, 8, 6. The darkest cell is the 5 at width 2 and penalty 1.")


@figure("c5-krn-tumours", size=(FULL, 2.4), aspect="equal", alt=ALT)
def grid(c):
    n = len(TUMOUR_WIDTHS)
    for i, s in enumerate(TUMOUR_WIDTHS):
        c.text((-0.65, -i), f"{s:g}", pos="left", size="footnotesize")
        for j, C in enumerate(TUMOUR_PENALTIES):
            e = E[i, j]
            k = min(1.0, (e - 5) / 15)
            c.path([(j - 0.5, -i - 0.5), (j + 0.5, -i - 0.5), (j + 0.5, -i + 0.5), (j - 0.5, -i + 0.5)],
                   color="white", width=0.6, closed=True, fill=tint("series1", 0.15 + 0.8 * k), layer=1)
            c.text((j, -i), str(e), size="footnotesize", color="white" if k < 0.4 else "ink")
    for j, C in enumerate(TUMOUR_PENALTIES):
        c.text((j, 0.85), f"{C:g}", size="footnotesize")
    c.label((-0.9, 0.85), r"\sigma", size="footnotesize")
    c.label((2, 1.45), "C", size="footnotesize")
    c.view(-1.6, n - 0.4, -n + 0.4, 1.8)
