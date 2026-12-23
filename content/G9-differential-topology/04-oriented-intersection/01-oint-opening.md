---
title: Signs that cancel
---

A parity forgets most of a number. The number of crossings of @fig:oint-opening is $2$ on the left and $3$ on the right, and Chapter 3 keeps only "even" and "odd". This section shows on small examples what a sign adds.

## A line and a curve

Let a closed curve $X$ in the plane run through the points $(x(t), y(t))$, and let $Z$ be the line $x = 0$. Suppose that $x'(t) \neq 0$ at each crossing. Give a crossing the sign $+1$ if $x$ grows there and $-1$ if $x$ falls. Between two crossings that follow each other along $X$ the function $x$ keeps its sign, so the two crossings have different signs. The curve closes, so the signs $+1$ and $-1$ occur equally often. The sum is $0$ for each closed curve in the plane.

On the torus $\mathbb{R}^2/\mathbb{Z}^2$ let $Z$ be the meridian $x = 0$. Follow a closed curve and let $x$ grow beyond $1$ in place of a jump. A crossing with the sign $+1$ now takes $x$ over the next integer, and a crossing with the sign $-1$ takes it back. So the sum of the signs is the number of rounds of the curve in the direction of $x$. It can be any integer, and a bend does not change it. The parity of Chapter 3 is only its remainder modulo $2$: it cannot see the difference between a curve with two rounds and one with none.

## Three integers of the same kind

*A vector field.* Take the plane field $v(z) = z^2$, with complex numbers for the points and the arrows. When $z$ goes round the unit circle once, the arrow $v(z)$ turns round twice. Now change the field to $v(z) = z^2 - \varepsilon$ with a small $\varepsilon > 0$. On the unit circle this is a small change, and the arrows still turn twice. The one zero has become the two zeros $\pm \sqrt{\varepsilon}$, and near each of them the arrows turn once. For the field $v(x, y) = (x^2 - \varepsilon, y)$ the arrows on the unit circle do not make a full turn. There are two zeros again, and their turns are $+1$ and $-1$. For $\varepsilon < 0$ this field has no zero at all.

*A map.* The map $z \mapsto z^2$ of the unit circle covers each point twice, and both times in the positive direction. A map that runs forward, back and forward again covers some points three times. If a cover in the negative direction counts $-1$, the sum is the same for all points. This is the degree of the map.

*A pair of curves.* Two closed curves in space do not meet in general. But one of them bounds a disc, perhaps with crossings with itself, and the other curve goes through this disc. Count the passes with signs. Section 4.8 proves that the sum does not depend on the disc, and that it is an integral over the two curves.

In all three cases an equation has finitely many solutions, each with a sign. When the data move, solutions appear and disappear in pairs with opposite signs. So the sum stays. The next two sections make this precise for each manifold.

## What the signs cost

Signs need orientations. In the plane we said "from left to right", and this needs a direction of $Z$ and an orientation of the plane. Move a crossing once along the core of a Möbius band, and left and right are exchanged. So there we have only the parity. An integer of the same kind comes back in one case: at a zero of a vector field on $M$, the point and the arrow live in the same tangent space $T_pM$. A change of the orientation changes both, and the sign stays. This is why @thm:oint-poincare-hopf below holds for each closed manifold, oriented or not.

::: check chk:oint-opening
1. A closed curve in the plane minus the origin crosses the positive $x$-axis five times, four times upwards and once downwards. How often does it go round the origin?
2. Can the parity of Chapter 3 distinguish the fields $z^2$ and $(x^2, y)$ near $0$? Can the number of turns?
3. The field $z^2 - \varepsilon$ has two zeros for each small $\varepsilon \neq 0$, positive or negative. The field $(x^2 - \varepsilon, y)$ has none for $\varepsilon < 0$. Why is this no contradiction to a count that does not change?
:::
