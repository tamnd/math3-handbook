---
title: A root that hides an integer
---

Chapter XI of Cardano's Ars Magna is about the cube and things equal to a number, in modern terms $x^3 + px = q$ with $p, q > 0$. Its rule comes with an example. On fol. 30r of the edition of 1545 we read "Exemplum, cubus & 6 positiones, aequantur 20", that is, a cube and six unknowns are equal to 20 [@cardano1545, fol. 30r]. In our letters this is
$$ x^3 + 6x = 20 . $$ {#eq:rena-six-twenty}
A *positio* or *res*, a thing, is the unknown $x$. The answer stands at the end of the example in Cardano's signs: "R v: cub: R 108 p: 10 m: R v: cubica R 108 m: 10" [@cardano1545, fol. 30r]. Here R is a root, "R v: cub:" is the cube root of all that follows, p: is plus and m: is minus. So the print gives
$$ x = \sqrt[3]{\sqrt{108} + 10} - \sqrt[3]{\sqrt{108} - 10} . $$ {#eq:rena-six-twenty-root}

## The numbers

Take a calculator. The square root of 108 is $10.3923048454$, so the two cube roots are taken from $20.3923048454$ and from $0.3923048454$. They are
$$ \sqrt[3]{20.3923048454} = 2.7320508076, \qquad \sqrt[3]{0.3923048454} = 0.7320508076 . $$
Their difference is $2.0000000000$ to ten places. And $2$ is a root: $8 + 12 = 20$.

So a rule for a cubic gives a whole number in a form that hides it. The front matter of this volume promised a reason. Here it is in one line. The number $1 + \sqrt 3$ has the cube
$$ (1 + \sqrt 3)^3 = 1 + 3\sqrt 3 + 9 + 3\sqrt 3 = 10 + 6\sqrt 3 = 10 + \sqrt{108}, $$
and in the same way $(\sqrt 3 - 1)^3 = 6\sqrt 3 - 10 = \sqrt{108} - 10$. So the two cube roots are $\sqrt 3 + 1$ and $\sqrt 3 - 1$, and their difference is exactly 2.

The rule cannot know this. It works with the two numbers $\sqrt{108} \pm 10$, and it never asks whether their cube roots are simple. A cubic with an integer root can still need cube roots of irrational numbers in the rule. Division shows that 2 is the only real root of @eq:rena-six-twenty:
$$ x^3 + 6x - 20 = (x - 2)(x^2 + 2x + 10), $$
and $x^2 + 2x + 10 = (x + 1)^2 + 9$ is never 0 for real $x$.

## The questions of the chapter

Why does the rule have this form, and who found it? A rule of this kind is a set of steps with square and cube roots, as the quadratic rule of Chapter 6 is a set of steps with one square root. Long before Cardano, Fibonacci tested a cubic against the irrational lines of Euclid (@sec:rena-fibonacci). Del Ferro, Tartaglia and Cardano found the rule and argued about it (@sec:rena-priority). Its proof is the cut of a cube (@sec:rena-cardano). When the cubic has three real roots, the rule takes the square root of a negative number (@sec:rena-imaginary), and Bombelli made such numbers work (@sec:rena-bombelli). Ferrari turned the equation of degree four into a cubic (@sec:rena-ferrari). Viète wrote the magnitudes with letters, and the method of angles that carries his name finds three real roots (@sec:rena-viete). The last section compares the signs of these books (@sec:rena-notation).

::: check chk:rena-opening

1. Compute $(\sqrt 3 - 1)^3$ by hand and check that it is $\sqrt{108} - 10$.
2. Divide $x^3 + 6x - 20$ by $x - 2$, and show that the quotient has no real root.
3. Write "R v: cub: R 108 p: 10" in our signs.
:::
