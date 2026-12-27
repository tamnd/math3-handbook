---
title: Sets with finitely many pieces
---

Two facts about polynomials and one about the sine show what this chapter is about.

A polynomial $p \neq 0$ in one variable has finitely many real roots. Between two neighboring roots it has no change of sign, by the intermediate value theorem. So the set of all $x$ with $p(x) > 0$ is a finite union of open intervals. By elimination of quantifiers more is true (@cor:rcfm-line): each set of real numbers that a formula in $+$, $\cdot$ and $<$ defines is a finite union of points and open intervals.

The sine does not fit into this picture. Its zeros are infinitely many points with no interval between them that belongs to the set. So the sine on all of $\mathbb{R}$ has no definition from $+$, $\cdot$, $<$ and real constants.

## The circle in the plane

Now go up to dimension $2$. The unit circle $x^2 + y^2 = 1$ cuts the plane into pieces. We want pieces that a formula describes by bounds on $x$ and then bounds on $y$. The first coordinate has two special values, $x = -1$ and $x = 1$. They cut the line into two points and three intervals. Over each of these five sets stands a column.

- Over $(-\infty, -1)$ the vertical lines do not meet the circle. The column is one piece.
- Over the point $-1$ the vertical line meets the circle in one point. The column has three pieces: the point, the half-line below and the half-line above.
- Over $(-1, 1)$ the vertical lines meet the circle in the two points $y = -\sqrt{1 - x^2}$ and $y = \sqrt{1 - x^2}$. The column has five pieces: two arcs, the part below, the part between and the part above.
- The point $1$ is like the point $-1$, and $(1, \infty)$ is like $(-\infty, -1)$.

Together these are $1 + 3 + 5 + 3 + 1 = 13$ pieces, as @fig:omin-circle shows. The circle is the union of four of them, two points and two arcs. The closed disc is the union of five: these four and the region between the arcs.

::: figure fig:omin-circle {fig=f8-omin-circle width=0.7}
The $13$ pieces of the plane that belong to the unit circle. The vertical lines over $-1$ and $1$ separate the columns, and the numbers below the axis count the pieces of each column. The picture leaves out that all pieces except the arcs, the two points of the circle and the region inside go on without end.
:::

These pieces will be called cells. A cell in the plane stands over a point or an interval. It is either the graph of a continuous function or the region between two such graphs, where the bounds $-\infty$ and $\infty$ are allowed.

## One condition for all dimensions

Which sets in $\mathbb{R}^n$ can be cut into finitely many cells? For a set that polynomials define, the answer could come from algebra. This chapter takes another way. Suppose only that we have a class of definable sets, closed under the operations of logic, and that in dimension $1$ each of them is a finite union of points and intervals. Then a set in the plane cannot be bad either, because a formula turns bad behavior in the plane into a bad set on the line.

::: example ex:omin-oscillation (A bad curve gives a bad set on the line)
Let $f(x) = \sin(1/x)$ for $x > 0$. Its graph has infinitely many waves near $x = 0$. The formula "$x > 0$ and $f(x) = 0$" defines the set of the points $1/(k\pi)$ with $k = 1, 2, 3, \dots$. This set is infinite and contains no interval. So $f$ is definable in no structure on $\mathbb{R}$ in which each definable subset of the line is a finite union of points and intervals.
:::

The theorems of Sections 13.4 to 13.7 make this precise. The method is the same each time: write the bad behavior as a formula with one free variable, and look at the subset of the line that it defines. It is finite or contains an interval, and on an interval we get a contradiction.

::: check chk:omin-opening

1. Write the set of all $x$ with $x^4 - 5x^2 + 4 \leq 0$ as a finite union of points and open intervals.
2. Which of the $13$ pieces of the plane make up the set $x^2 + y^2 \geq 1$?
3. The set of all $x > 0$ with $x \sin(1/x) > 0$ is a union of intervals. Is it a finite union of points and intervals?
:::
