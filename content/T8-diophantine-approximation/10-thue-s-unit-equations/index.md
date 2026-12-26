---
title: Thue equations and S-unit equations
---

A hyperbola such as $x^2 - 2y^2 = 1$ can hold infinitely many lattice points. A cubic curve such as $x^3 + x^2y - 2xy^2 - y^3 = 1$ holds only nine (@fig:dsun-pell).

::: figure fig:dsun-pell {fig=t8-dsun-pell width=0.9}
Left: the hyperbola $x^2 - 2y^2 = 1$ with its lattice points for $\lvert x\rvert \leq 17$. Right: the cubic curve on the same scale, with its nine lattice points.
:::

Thue's theorem on approximation gives finiteness. Linear forms in logarithms give a bound for the solutions, and a reduction finds them all. The equation $x + y = 1$ in $S$-units stands behind many such results, and the subspace theorem extends it.

## Goals

After this chapter you can:

- prove that a Thue equation has finitely many solutions, and say when a form takes a value infinitely often;
- turn a large solution into a small linear form in logarithms, and solve one cubic equation completely;
- use Padé approximants for an explicit bound for $\lvert\sqrt[3]2 - p/q\rvert$;
- prove the finiteness of the solutions of $x + y = 1$ in $S$-units;
- apply this to recurrences and integral points, and say what the abc conjecture would give.

## Prerequisites

You need the unit theorem of T2 (@thm:unth-dirichlet, @thm:unth-s-units), and the bounds for linear forms and the reduction from Chapter 6 (@thm:dbak-matveev, @lem:dbak-reduction). You need Thue's theorem from Chapter 7 (@thm:dsie-thue) and the subspace theorem with several places from Chapter 9 (@thm:dsub-p-adic).
