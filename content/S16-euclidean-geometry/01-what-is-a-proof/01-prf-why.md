---
title: Why prove?
---

The opening of the chapter gave a pattern: 1, 2, 4, 8, 16. Each number is twice the one before, and a guess of 32 regions for 6 points looks safe. @fig:prf-six-points shows two drawings with 6 points.

::: figure fig:prf-six-points {fig=s16-prf-six-points width=0.68}
Six points on a circle. (a) Points in general position give 31 regions. (b) At the corners of a regular hexagon, three lines meet at the centre, and there are only 30 regions.
:::

In panel (a) no three lines pass through one point inside the circle, and there are 31 regions. In panel (b) the three long lines pass through the centre, and one small region in the middle has gone: 30 regions. Neither drawing gives 32. With 7 points in general position there are 57 regions, far from 64. @exr:prf-regions-formula finds the true rule.

This example teaches two things. First, a pattern that holds for five cases can fail in the sixth. Second, a drawing can show a special case without our knowing it. The hexagon of panel (b) looks like a nice choice, but it is a special one: three of its lines meet in one point inside the circle, and this changes the answer.

::: example ex:prf-euler-primes (A pattern of 40 cases that fails)
Compute $n^2 + n + 41$ for $n = 0, 1, 2, 3, \dots$ The values are 41, 43, 47, 53, 61, 71, and so on. Each of them is a prime number, and this goes on up to $n = 39$, where the value is 1601, again a prime. Forty cases in a row agree. But for $n = 40$,
$$ 40^2 + 40 + 41 = 40 \cdot 40 + 40 + 41 = 40 \cdot 41 + 41 = 41 \cdot 41, $$
which is not a prime. One case is enough to make the statement "$n^2 + n + 41$ is always prime" false. As in S11, Chapter 4, such a case is a counterexample.
:::

## Measuring is not proving

In S7 you measured the angles of paper triangles and found that they add up to about $180^\circ$. A protractor reads to about half a degree, so a sum of $179^\circ$ or $181^\circ$ is within the error. The measurement cannot tell $180^\circ$ from $180.01^\circ$. And it says nothing about the triangles that we did not draw: triangles of a kilometre, triangles with one angle of $0.001^\circ$. There are infinitely many triangles, and we can measure only a few.

In the other direction, a measurement can suggest a fact that is false. In @exr:prf-pattern-fails a well-known guess is checked for four cases and then fails. In geometry the same thing happens: a drawing made with care suggests that some points lie on one line, and a better drawing shows that they nearly do.

## What a proof is

A *proof* of a statement in this book is a list of statements. The last one is the statement that we want. Each statement of the list has a reason, and a reason is one of the following:

- the data of the problem, which the statement assumes;
- an axiom: a statement that we accept without proof;
- a definition;
- a theorem that we have already proved;
- earlier statements of the list, with a rule of logic or of algebra.

A *theorem* is a statement with a proof. Some theorems have other names. A lemma is a theorem that we prove mainly to use it in the proof of another one. A corollary is a theorem that follows in a few lines from the theorem before it.

The axioms are the start of every chain of reasons. Without them we must prove each statement from earlier statements, and those from still earlier ones, with no end. So we choose a few statements, call them axioms, and accept them. This was the idea of Euclid, about 2300 years ago, in his book the *Elements* [@heath1908]. This book uses eight axioms. The first four come in this chapter, and the others in Chapters 2, 3, 10 and 11.

A proof does not depend on a figure. We draw a figure to find the proof and to follow it. But each step must come from the list of reasons above, and "you can see it in the figure" is not on the list. The proof is then true for every figure that fits the data: for a long thin triangle as well as for the one on the page.

::: remark rem:prf-why-bother (Why prove what everyone believes?)
Some theorems of this book, such as the angle sum of a triangle, you already believe. The proofs still matter, for three reasons. A proof tells you that the statement is true for all figures, not only for the ones you drew. A proof shows why the statement is true, and the same idea often proves other statements. And a proof shows which axioms the statement needs. In Chapter 3 we find that the angle sum needs exactly one axiom about parallel lines, and that there are geometries without it, where the angle sum is less than $180^\circ$.
:::

::: check chk:prf-why
1. Draw 5 points on a circle, with no three of the lines through one point inside the circle, and count the regions. Do you get 16?
2. Compute $n^2 + n + 41$ for $n = 41$. Is it a prime?
3. Is "I measured it" a reason in a proof? Is "it is the definition of a midpoint"?
:::
