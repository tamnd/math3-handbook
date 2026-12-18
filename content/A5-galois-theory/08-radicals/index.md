---
title: Kummer extensions and solvability by radicals
---

The quadratic formula writes the roots of $x^2 + bx + c$ with field operations and one square root. In the sixteenth century the cubic and the quartic got formulas of the same kind, with cube roots and square roots nested inside each other. The quintic resisted for three hundred years. Galois explained why: an equation can be solved by radicals exactly when its Galois group is solvable. A3 stated this theorem and promised the proof. This chapter keeps the promise.

The first surprise comes from the cubic $x^3 - 15x - 4$. Its three roots $4$ and $-2 \pm \sqrt 3$ are real. Yet Cardano's formula gives the root 4 as
$$ 4 = \sqrt[3]{2 + 11i} + \sqrt[3]{2 - 11i} , $$
a sum of two complex numbers $2 + i$ and $2 - i$ whose imaginary parts cancel (@fig:kumm-opening). Bombelli found this in 1572, and it forced mathematicians to take complex numbers seriously.

::: figure fig:kumm-opening {fig=a5-kumm-opening width=0.95}
Cardano's formula for $x^3 - 15x - 4$. Left: the graph crosses the axis at $-2 - \sqrt 3$, $-2 + \sqrt 3$ and $4$. Right: the three cube roots $u$, $\omega u$, $\omega^2 u$ of $2 + 11i$ and the three cube roots of $2 - 11i$ in the complex plane, with $u = 2 + i$. Each root of the cubic is a sum of a pair of conjugate cube roots.
:::

The chapter turns the formulas into field theory. Taking an $n$-th root is a field extension $K(\alpha)/K$ with $\alpha^n \in K$. When $K$ contains the $n$-th roots of unity, such an extension has a cyclic Galois group, and conversely every cyclic extension arises this way. These are the Kummer extensions. A formula by radicals is then a tower of Kummer extensions, and the Galois correspondence turns the tower into a chain of subgroups with cyclic quotients. That is a solvable group.

Two tools make the converse work. Lagrange resolvents build an $n$-th root out of a cyclic extension, and Hilbert's Theorem 90 describes the elements of norm 1. The chapter ends by reading the formulas of Cardano and Ferrari as walks down the chains $S_3 \supset A_3 \supset 1$ and $S_4 \supset A_4 \supset V_4 \supset \mathbb{Z}/2 \supset 1$, where $V_4$ is the Klein four-group (A3, @def:grp-klein-four).

Throughout the chapter fields have characteristic 0, except in @sec:kumm-hilbert90. There the norm formula, Hilbert's Theorem 90 and the Artin-Schreier extensions hold in any characteristic, and @exr:kumm-norm-f9 and @exr:kumm-artin-schreier-fp use characteristic $p$. The letter $\omega$ always means a primitive cube root of unity, $\omega = (-1 + i\sqrt 3)/2$ in $\mathbb{C}$.

## Goals

After this chapter you can:

- solve a cubic by Cardano's formula and a quartic by Ferrari's method, choosing the right roots;
- decide whether an extension is radical, and whether a polynomial is solvable by radicals;
- compute the Galois group of $x^n - a$, over a field with the $n$-th roots of unity and over $\mathbb{Q}$;
- write a cyclic extension as $K(\sqrt[n]{a})$ with a Lagrange resolvent;
- use Hilbert's Theorem 90 to find the elements of norm 1, such as the rational points of the unit circle;
- prove Galois's criterion in both directions;
- match each step of the formulas for the cubic and the quartic with a step in a chain of subgroups.

## Prerequisites

From Chapter 6 you need the [[galois-group|Galois group]], Galois extensions and their characterizations (@thm:ftgt-galois-equiv), Dedekind's theorem on the [[independence-of-characters|independence of characters]] (@thm:ftgt-dedekind) and the fundamental theorem (@thm:ftgt-fundamental). From Chapter 1 you need the [[field-norm|field norm]] and the [[field-trace|field trace]] (@def:fext-norm-trace). From Chapters 2 and 4 you need [[splitting-field|splitting fields]], the [[normal-closure-field|normal closure of an extension]] and the fact that every extension in characteristic 0 is separable (@thm:sepn-char-zero). From A3 you need [[solvable-group|solvable groups]] and their closure properties (@thm:solv-closure), the [[derived-series|derived series]] and the fact that $S_n$ is solvable exactly when $n \leq 4$ (@thm:solv-sn).
