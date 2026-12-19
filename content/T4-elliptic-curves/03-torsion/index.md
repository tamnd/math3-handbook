---
title: Torsion points and the Nagell-Lutz theorem
---

On $y^2 = x^3 + 1$ the point $P = (2, 3)$ comes back to $O$ after six steps: $6P = O$ (@prop:glaw-e1-z6). On $y^2 = x^3 - 2$ the point $P = (3, 5)$ never comes back. Its multiples $2P = (129/100, -383/1000)$ and $3P = (164323/29241, -66234835/5000211)$ have longer and longer coordinates (@fig:tors-opening).

::: figure fig:tors-opening {fig=t4-tors-opening width=0.95}
Two kinds of rational points. Left: on $y^2 = x^3 + 1$ the multiples of $P = (2, 3)$ run through five points and return to $O$ at $6P$. Right: on $y^2 = x^3 - 2$ the multiples of $P = (3, 5)$ wander off, and their denominators grow at each step.
:::

This chapter studies the points of finite order of an elliptic curve over $\mathbb{Q}$. The first tools are algebraic. The points of order 2 are the roots of the cubic, the points of order 3 are the flexes, and the division polynomials $\psi_n$ find the points of order $n$.

The main result is the theorem of Nagell and Lutz. A point of finite order on $y^2 = x^3 + ax + b$ with integer $a$ and $b$ has integer coordinates, and its $y$ is 0 or a number whose square divides $4a^3 + 27b^2$. This leaves a finite list of candidates, and the group law tests each one. The proof uses the $p$-adic valuation of T1 to follow the denominators of the coordinates.

A second method reduces the curve modulo a prime. The torsion embeds in the group of the reduced curve, so its order divides each $\#\tilde{E}(\mathbb{F}_p)$. The chapter ends with two theorems that it states without proof: Siegel's theorem that a curve has finitely many integer points, and Mazur's theorem that only fifteen groups occur as torsion over $\mathbb{Q}$.

## Goals

After this chapter you can:

- find the points of order 2 and 3 of a curve, and compute the division polynomials $\psi_n$;
- state the Nagell-Lutz theorem with its hypotheses, and use it to find the torsion of a curve;
- prove the theorem through the subgroups $E(p^k)$ of points with $p$ in the denominator;
- reduce a curve modulo a prime of good reduction, and bound the torsion by counting points;
- state the theorems of Siegel and Mazur, and write down a curve with each of the fifteen torsion groups.

## Prerequisites

From Chapter 2 you need the group law (@def:glaw-group, @thm:glaw-group-law), its formulas (@eq:glaw-short-add, @prop:glaw-formulas), the discriminant (@def:glaw-discriminant, @thm:glaw-nonsingular-delta) and admissible changes of variables (@def:glaw-change). From Chapter 1 you need flexes (@def:cubc-flex) and intersection multiplicity (@def:cubc-multiplicity). From A3 you need the [[torsion-subgroup|torsion subgroup]] of an abelian group (@def:fab-torsion). From T1 you need the [[p-adic-valuation|$p$-adic valuation]] (@def:cheb-valuation). From N5 you need the [[complex-torus|complex torus]] and its curve (@prop:ell-torus-curve).
