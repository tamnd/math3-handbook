"""S13, Chapter 1, fig:ask-steps. The four steps of a data investigation in a loop: ask, collect, show, answer,
and the answer often leads to a new question."""

from mhb.figlib import figure

STEPS = ["1. Ask a question", "2. Collect data", "3. Show the data", "4. Answer the question"]


@figure("s13-ask-steps", size=(4.6, 1.8), alt="Four boxes in a square with arrows between them: 1. Ask a question, 2. Collect data, 3. Show the data, 4. Answer the question. An arrow goes from the fourth box back to the first, with the words: a new question.")
def steps(c):
    places = [(0.0, 1.0), (2.6, 1.0), (2.6, 0.0), (0.0, 0.0)]
    w, h = 2.0, 0.45
    for (x, y), s in zip(places, STEPS):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color="ink", width=0.7)
        c.text((x, y), s, pos="center", size="footnotesize")
    c.path([(1.0, 1.0), (1.6, 1.0)], color="accent", width=0.9, arrow="->")
    c.path([(2.6, 0.775), (2.6, 0.225)], color="accent", width=0.9, arrow="->")
    c.path([(1.6, 0.0), (1.0, 0.0)], color="accent", width=0.9, arrow="->")
    c.path([(0.0, 0.225), (0.0, 0.775)], color="accent", width=0.9, arrow="->")
    c.text((-0.05, 0.5), "a new question", pos="left", size="scriptsize")
