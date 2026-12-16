---
title: Well-orders and ordinals
---

Count the elements of a finite set, and you put them in a row: a first, a second, and so on up to the last. The number you reach does not depend on the order in which you counted. For infinite sets the order matters. You can put the natural numbers in a row in the usual way, or you can keep 0 back and put it after all the others, and the two rows have different shapes. The first row has no last element, and the second has one. @fig:wo-opening shows four rows of this kind.

::: figure fig:wo-opening {fig=f3-wo-opening width=0.95}
Four well-orders, drawn as rows of points in $[0, 1]$. The row $\omega$ is the natural numbers, crowding toward the right end. The row $\omega + 1$ has one more point after all of them. The row $\omega \cdot 2$ has two copies of $\omega$, one after the other. The row $\omega^2$ has a copy of $\omega$ for each natural number, and the copies crowd toward the right end.
:::

The rows in the figure are well-orders: each nonempty part of a row has a first element. This chapter shows that well-orders can be compared like numbers. Of two well-orders, one is the same shape as the other, or as a part of the other that stops early. Then it gives each shape a set, the ordinal of that shape, in the way that the natural number $n$ is the set $\{0, 1, \dots, n - 1\}$. The ordinals continue the natural numbers past $\omega$, and they form a line with no end. That line is too long to be a set, which is the Burali-Forti paradox. The last sections place many countable ordinals as sets of rational numbers, and show them in Lean.

## Goals

After this chapter you can:

- decide whether a linear order is a well-order, by hand and with @alg:wo-check;
- prove that an increasing map of a well-order into itself never goes down, and draw the consequences;
- prove that of two well-orders, one is isomorphic to the other or to an initial segment of it;
- define the von Neumann ordinals, and prove that they are linearly ordered by $\in$;
- find the order type of a well-order, and tell successor ordinals from limit ordinals;
- explain why there is no set of all ordinals;
- place a countable ordinal such as $\omega^2$ in $\mathbb{Q}$;
- read the Mathlib statements `IsWellOrder`, `Ordinal.type`, `Ordinal.typein` and `not_small_ordinal`.

## Prerequisites

You need the orders of F1, Chapter 6 (@def:partial-order, @def:total-order), the least element and the well-ordering principle of F1, Chapter 7 (@def:least-element, @thm:well-ordering), and countable sets from F1, Chapter 10. From this book you need the axioms of separation, union and replacement of Chapter 1, and the natural numbers as sets of Chapter 2: $0 = \varnothing$, $n + 1 = n \cup \{n\}$ and the set $\omega$. Section 3.8 uses the Lean of F1, Chapter 12.
