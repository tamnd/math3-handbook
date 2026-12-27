---
title: Deligne's theorem on tensor categories in characteristic zero
---

Chapter 11 starts from a category and a functor to vector spaces, and finds a group. What can we say if nobody gives us the functor? Is there a test on the category that tells us if it comes from a group?

::: figure fig:dlgn-cycles {fig=f14-dlgn-cycles width=0.95}
Two permutations of four copies of an object $X$. When we close the strands, the first one gives two closed loops and the second one gives three. Each loop has the value $t = \dim X$. So the traces are $t^2$ and $t^3$.
:::

The symmetric groups give the test. In a symmetric category $S_n$ acts on $X^{\otimes n}$, and its characters cut this power into pieces. The dimension of each piece is a polynomial in $t = \dim X$. We prove this formula with one count: the loops in @fig:dlgn-cycles are the cycles of the permutation.

Then we ask how fast the powers $X^{\otimes n}$ grow. Deligne's theorem says that in characteristic 0 slow growth is the only condition, if we allow super vector spaces. We prove the parts of the way that need only this volume and A8, and we state the rest with its source.

There are categories that fail the test. In one of them an object behaves like a permutation representation with $\frac{1}{2}$ points. We build it from pictures. In characteristic $p$ the test is not enough, and a new category with an equation $X^2 = 1 + X$ shows why. As far as we know, the general question for characteristic $p$ is open at the end of 2026. The last section says what is known.

## Goals

After this chapter you can:

- compute the trace of a permutation of a tensor power, and the dimension of each Schur functor;
- show that fast growth follows if no Schur functor kills an object;
- state Deligne's theorem with its hypotheses, and say what a super group is;
- compose partition diagrams, and compare them with the representations of $S_n$;
- find the negligible morphisms of a category, and prove that the quotient by them is semisimple.

## Prerequisites

From this volume you need the action of $S_n$ on tensor powers (@cor:brcr-symmetric-coherence), traces in spherical categories (@def:rgpv-spherical, @prop:rgpv-trace-rules), the Karoubi envelope (@prop:cody-linear) and the main theorem of Chapter 11 (@thm:tnag-deligne-milne). From A8 you need the Specht modules, the branching rule and the hook length formula (@thm:ytab-irreducible, @thm:ytab-branching, @thm:ytab-hook-length).
