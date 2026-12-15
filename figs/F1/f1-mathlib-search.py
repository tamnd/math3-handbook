"""F1, Chapter 12, fig:mathlib-search. The path from a statement to a Mathlib lemma.

The statement at the top is the example of the text: a divisor a of a positive number b is at most b. Three ways to
find the lemma are tried from left to right: guess the name from the naming rules, ask exact? in the proof, and
search the documentation, Loogle or LeanSearch. Each way either finds a name, which goes down to the box "test with
#check, then use it", or fails and passes to the next way. The method: the program builds the guessed name from the
table of words of the text (le for <=, of, dvd for |) and checks that it is the name Nat.le_of_dvd.
"""

from mhb.figlib import FULL, figure, tint

WORDS = {"≤": "le", "∣": "dvd"}
guess = "Nat." + WORDS["≤"] + "_of_" + WORDS["∣"]
assert guess == "Nat.le_of_dvd"

STEPS = [r"guess the name\\from the rules", r"ask \texttt{exact?}\\or \texttt{apply?}",
         r"search the docs,\\Loogle, LeanSearch"]

ALT = ("A flow chart. At the top a box with the statement: a divides b and 0 < b give a at most b. An arrow leads to "
       "a row of three boxes, joined by arrows marked 'fails': guess the name from the rules; ask exact? or "
       "apply?; search the docs, Loogle, LeanSearch. From each of the three boxes an arrow marked 'a name' leads "
       "down to one box: test with #check, then use it. Beside the first box is the guess Nat.le_of_dvd.")

W, H = 1.7, 0.6


def box(c, x, y, w, h, text, color="ink", fill="white"):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=color, width=0.6, fill=fill)
    c.text((x, y), r"\shortstack{" + text + "}", size="footnotesize", color=color)


@figure("f1-mathlib-search", size=(FULL, 2.6), alt=ALT)
def search(c):
    xs = [0.0, 2.4, 4.8]
    box(c, 2.4, 1.3, 3.6, 0.45, r"need: $a \mid b$ and $0 < b$ give $a \leq b$", color="accent")
    c.arrow((0.9, 1.3 - 0.23), (xs[0], H / 2 + 0.02), color="muted", width=0.6)
    for k, (x, t) in enumerate(zip(xs, STEPS)):
        box(c, x, 0.0, W, H, t, fill=tint("muted", 0.93))
        if k < 2:
            c.arrow((x + W / 2, 0.0), (xs[k + 1] - W / 2, 0.0), color="muted", width=0.6)
            c.text(((x + xs[k + 1]) / 2, 0.0), "fails", pos="above", size="scriptsize", color="muted")
        c.arrow((x, -H / 2), (x, -1.0 + 0.22), color="accent", width=0.6)
        c.text((x, -0.62), "a name", pos="right", size="scriptsize", color="accent", gap=3)
    box(c, 2.4, -1.0, 6.5, 0.44, r"test with \texttt{\#check}, then use it", color="accent")
    c.text((0.0, 0.62), r"\texttt{Nat.le\_of\_dvd}?", pos="left", size="scriptsize", color="muted")
