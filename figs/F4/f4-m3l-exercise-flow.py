"""F4, Chapter 11, fig:m3l-exercise-flow. One exercise in the book, in Exercises, in Solutions and in book.json.

The exercise is exr:eig-commuting of A1, Chapter 8. The file names, lines, kinds and statuses come from lean/book.json of
the handbook, the copy of book.json of math3-lean at the commit 58fce46 (tag v0.2.8). The statement in Exercises is a
def of type Prop on lines 22 to 34, and the stub that follows it carries no label. The solution is on lines 28 to 83 and
its field proves names the statement.
"""

from mhb.figlib import FULL, figure, style, tint


def tt(s):
    return r"\texttt{" + s.replace("_", r"\_").replace("{", r"\{").replace("}", r"\}") + "}"


ALT = ("Four boxes. At the left, the book: the exercise exr:eig-commuting in the file exercises.md of A1, "
       "Chapter 8, with the mark lean=true. In the middle, two boxes of math3-lean. The upper one is the file "
       "Math3/Exercises/A1/Ch08Eigenvalues.lean with the statement EigCommuting of type Prop, labelled "
       "exr:eig-commuting, and a stub eigCommuting proved by sorry, without a label. The lower one is "
       "Math3/Solutions/A1/Ch08Eigenvalues.lean with the theorem eigCommuting of type EigCommuting, labelled "
       "exr:eig-commuting. An arrow goes from the solution to the statement: it imports it. At the right, "
       "book.json with two entries with the label: EigCommuting, kind exercise, status stated, lines 22 to 34; "
       "and eigCommuting, kind solution, status proved, lines 28 to 83, proves EigCommuting.")


def box(c, x0, y0, x1, y1, col, title, lines):
    c.rounded_rect(x0, y0, x1, y1, 0.06, color=col, width=style.CTRL, fill=tint(col, 0.88))
    c.text((x0 + 0.1, y1 + 0.17), title, pos="right", size="tiny", color=col)
    for k, (s, colr) in enumerate(lines):
        c.text((x0 + 0.12, y1 - 0.22 - 0.27 * k), s, pos="right", size="tiny", color=colr)


@figure("f4-m3l-exercise-flow", size=(FULL, 2.4), aspect="auto", alt=ALT)
def flow(c):
    box(c, 0.0, 1.55, 2.7, 3.3, "series1", "the book (Markdown)", [
        (tt("A1, Chapter 8,"), "ink"), (tt("exercises.md"), "ink"),
        (tt("::: exercise"), "ink"), (tt("exr:eig-commuting"), "ink"), (tt("{level=3 lean=true}"), "ink"),
        ("the exercise in words", "muted")])
    box(c, 3.3, 2.75, 7.2, 4.2, "series3", tt("Math3/Exercises/A1/Ch08Eigenvalues.lean"), [
        (tt('@[book "exr:eig-commuting"]'), "ink"), (tt("def EigCommuting : Prop := ..."), "ink"),
        (tt("theorem eigCommuting :"), "muted"), (tt("  EigCommuting := by sorry"), "muted"),
        ("the stub has no label", "muted")])
    box(c, 3.3, 0.55, 7.2, 1.85, "series3", tt("Math3/Solutions/A1/Ch08Eigenvalues.lean"), [
        (tt('@[book "exr:eig-commuting"]'), "ink"), (tt("theorem eigCommuting :"), "ink"),
        (tt("  EigCommuting := by"), "ink"), ("  the proof, lines 28 to 83", "muted")])
    c.arrow((5.25, 2.08), (5.25, 2.72), color="ink", width=style.CTRL)
    c.text((5.35, 2.4), "imports", pos="right", size="tiny", color="muted")
    box(c, 7.5, 0.4, 10.6, 3.6, "muted", tt("book.json"), [
        (tt('"label": "exr:eig-commuting"'), "ink"), (tt('"name": "...EigCommuting"'), "ink"),
        (tt('"kind": "exercise"'), "ink"), (tt('"status": "stated"'), "ink"), (tt('"lines": [22, 34]'), "ink"),
        (tt('"label": "exr:eig-commuting"'), "ink"), (tt('"name": "...eigCommuting"'), "ink"), (tt('"kind": "solution"'), "ink"),
        (tt('"status": "proved"'), "ink"), (tt('"proves": "...EigCommuting"'), "ink"),
        (tt('"lines": [28, 83]'), "ink")])
    c.segment((7.6, 3.6 - 0.22 - 0.27 * 4.5), (10.5, 3.6 - 0.22 - 0.27 * 4.5), color="muted", width=style.GRID)
    c.arrow((2.75, 2.7), (3.25, 3.3), color="series1", width=style.CTRL)
    c.arrow((2.75, 2.1), (3.25, 1.5), color="series1", width=style.CTRL)
    c.arrow((7.25, 3.4), (7.45, 3.0), color="muted", width=style.CTRL)
    c.arrow((7.25, 1.2), (7.45, 1.3), color="muted", width=style.CTRL)
