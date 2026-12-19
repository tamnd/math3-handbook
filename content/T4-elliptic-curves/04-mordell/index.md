---
title: Heights and Mordell's theorem
---

On the curve $y^2 + y = x^3 - x$ of conductor 37, the point $P = (0, 0)$ has the multiples $2P = (1, 0)$, $3P = (-1, -1)$ and $4P = (2, -3)$ (@ex:glaw-37a-multiples). They go on without end: $5P = (\tfrac14, -\tfrac58)$, $6P = (6, 14)$, $7P = (-\tfrac59, \tfrac{8}{27})$. The points jump between the two real pieces of the curve (@fig:mord-opening).

::: figure fig:mord-opening {fig=t4-mord-opening width=0.95}
The multiples $nP$ of $P = (0, 0)$ on $y^2 + y = x^3 - x$ for $n \le 12$, numbered on the real curve. Left: the points near the origin, on the oval and on the branch. Right: a wider view, which shows $6P = (6, 14)$ and $10P = (\tfrac{161}{16}, -\tfrac{2065}{64})$.
:::

The numerators and denominators of the coordinates grow fast. The numerator of $x(nP)$ has about $n^2/45$ digits, and $x(100P)$ has 222 digits above the fraction bar and 221 below. This growth is not an accident. It is the *height* of a point, and heights are the tool of this chapter.

Henri Poincaré asked in 1901 whether finitely many rational points of a cubic give all the others by chords and tangents. Louis Mordell proved in 1922 that they do. In the language of Chapter 2, the group $E(\mathbb{Q})$ is finitely generated.

The proof has two halves. The first is a descent with heights: a point minus a fixed point, halved, has a much smaller height. The second is the finiteness of $E(\mathbb{Q})/2E(\mathbb{Q})$, the weak Mordell theorem. This chapter proves both halves for curves with a rational point of order 2, by an explicit map to the square classes of $\mathbb{Q}$. For the other curves it reduces the weak theorem to a number field and cites one step from algebraic number theory.

The last section turns the naive height into the canonical height, a quadratic form on $E(\mathbb{Q})$. For $P = (0, 0)$ on the curve of conductor 37 it is about $0.0511$.

## Goals

After this chapter you can:

- state Mordell's theorem and read off the rank and the torsion subgroup;
- compute the height of a rational number and the naive height of a point;
- prove the descent theorem from the three height properties and the finiteness of $E(\mathbb{Q})/2E(\mathbb{Q})$;
- prove the two height lemmas, the second by a resultant;
- set up the 2-isogeny of $y^2 = x^3 + ax^2 + bx$ and the map $\alpha$, and bound the rank by it;
- explain how the general weak theorem goes through the field of the 2-torsion;
- compute the canonical height as the limit of $h(2^nP)/4^n$.

## Prerequisites

From Chapter 2 you need the group law (@thm:glaw-group-law), the addition formulas (@prop:glaw-formulas), the fact that three points on a line sum to $O$ (@exr:glaw-collinear-sum), and admissible changes of variables (@def:glaw-change). Chapter 3 gives the points of finite order, and this chapter uses its Nagell-Lutz theorem once. From A3 you need finitely generated abelian groups (@thm:fab-structure). From A5 you need the resultant of two polynomials (@def:splf-resultant) and pure equations (@thm:kumm-pure). From T1 you need the principle of descent (@prop:dio-descent).
