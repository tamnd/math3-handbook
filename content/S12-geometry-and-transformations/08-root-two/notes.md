---
title: Notes
---

## History

The scribes of Babylon knew a good value of $\sqrt{2}$ almost 4000 years ago. The tablet YBC 7289 gives it to about six digits [@oconnor2000py]. But nothing on the tablets asks whether the value can be exact.

The Greeks asked this question. The followers of Pythagoras believed that the ratio of two lengths is always a ratio of two whole numbers. Some time in the 400s BC, one of them found that the diagonal and the side of a square have no such ratio. The Greeks said that the two lengths are "incommensurable": no small length, however small, fits a whole number of times into both of them. Later writers tell a story that a Pythagorean called Hippasus was drowned at sea because he made this fact public. The story may not be true. Aristotle describes the proof by odd and even numbers that you read in @sec:irr-proof [@heath1921v1].

The doubled square of @sec:irr-doubled-square comes from Plato's dialogue *Meno*. In a second dialogue, *Theaetetus*, Plato says that his teacher Theodorus of Cyrene proved that $\sqrt{3}$, $\sqrt{5}$ and the other roots up to $\sqrt{17}$ are irrational, one case at a time. Theodorus had no general result. His young student Theaetetus then looked for a rule that covers all the cases at once [@oconnor1999th]. @thm:irr-whole-root is such a rule.

::: note {for=history}
Did you know? The proof that $\pi$ is irrational is much harder than the proof for $\sqrt{2}$. Johann Heinrich Lambert gave the first proof in a paper of 1768 [@oconnor2004l]. Ivan Niven found a short proof in 1947, on one page, but it uses the calculus of later books [@niven1947].
:::

Simon Stevin proposed decimal fractions in 1585. Decimals gave a name to each point of the number line, also to the irrational points. But a clear definition of the real numbers came only in the 1800s. Richard Dedekind found his definition in 1858 and published it in 1872 [@oconnor2005a; @dedekind1872]. He started from the gaps between the fractions, as in @fig:irr-closer.

## Where this leads

Chapter 9 proves the theorem of Pythagoras. It gives the diagonal of every rectangle, and many of these lengths are irrational. Chapter 10 finds distances between points in the coordinate plane, and these are often roots such as $\sqrt{13}$. In S15, the same proof shows that many roots are surds, and the rules for surds use @prop:irr-sum. A later book on algebra proves a general test for rational roots of equations. Books on analysis build the real numbers from the rational numbers, and they prove that the number line has no gaps.

In the Lean library Mathlib, a real number $x$ is `Irrational x` when it is not the image of a rational number. The theorem `irrational_sqrt_two` is @thm:irr-root-two, and `irrational_sqrt_natCast_iff` says that $\sqrt{n}$ is irrational exactly when $n$ is not a square, as in @thm:irr-whole-root [@mathlib2026].

## Other books

Kodaira [@kodaira1992b] introduces irrational numbers in the Japanese grade 9 together with square roots. Hardy and Wright [@hardy2008] give several proofs that $\sqrt{2}$ is irrational, and the general theorem for roots, for readers who want to go much further.
