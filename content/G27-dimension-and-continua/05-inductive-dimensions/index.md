---
title: The inductive dimensions and where they agree
---

A point on a curve is cut off by two points, and a point of the plane by a circle. The inductive dimensions turn this into a definition: a space has dimension at most $n$ when small neighbourhoods have boundaries of dimension at most $n - 1$ (@fig:indd-opening).

::: figure fig:indd-opening {fig=g27-indd-opening width=0.95}
On the left, a curve and a point $x$ on it. A small open arc around $x$ has two boundary points. On the right, a small open disc around a point of the plane has a circle as its boundary.
:::

This chapter defines the small inductive dimension $\operatorname{ind}$ and the large inductive dimension $\operatorname{Ind}$, studies the zero-dimensional spaces, and proves the sum and decomposition theorems. Its main result says that $\operatorname{ind}$, $\operatorname{Ind}$ and the covering dimension $\dim$ of Chapter 4 agree on separable metric spaces.

## Goals

After this chapter you can:

- compute $\operatorname{ind}$ of simple spaces from boundaries of neighbourhoods, and show that the rationals, the irrationals and the Cantor set are zero-dimensional;
- embed each zero-dimensional separable metric space in the Cantor set, and recognize the Cantor set by Brouwer's theorem;
- prove that Erdős space is totally disconnected and has dimension $1$;
- prove the sum theorem, and write a space of dimension $n$ as a union of $n + 1$ zero-dimensional pieces;
- prove that $\operatorname{ind} = \operatorname{Ind} = \dim$ for separable metric spaces, and say where separability enters.

## Prerequisites

From Chapter 4 you need the covering dimension (@def:covd-order, @def:covd-dim) and its characterization by partitions (@thm:covd-partitions). From Chapter 3 you need [[compactification|compactifications]] (@def:stch-compactification). From G1 you need [[regular-space|regular]] and [[normal-space|normal spaces]] (@def:sax-regular, @def:sax-normal), [[lindelof-space|Lindelöf spaces]] and second countable spaces (@thm:sax-second-countable, @thm:sax-lindelof-normal), the [[cantor-cube|Cantor cube]] (@thm:tych-cantor-cube), the Urysohn metrization theorem (@thm:metz-urysohn) and the [[sorgenfrey-line|Sorgenfrey line]] (@ex:tsp-sorgenfrey, @prop:sax-sorgenfrey-plane). From N3 you need the [[cantor-set|Cantor set]] (@thm:cpt-cantor-set), [[totally-disconnected|totally disconnected]] spaces (@def:mcon-totally-disconnected), the [[completion|completion]] of a metric space (@thm:cmpl-completion-exists), the [[lebesgue-number|Lebesgue number]] (@thm:cpt-lebesgue-number) and the Baire category theorem (@thm:baire-category).
