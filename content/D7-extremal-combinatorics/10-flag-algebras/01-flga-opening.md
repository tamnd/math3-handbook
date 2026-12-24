---
title: Counting on small sets
---

## A proof from three vertices

Let $G$ be a graph with $n \ge 3$ vertices. For $i = 0, 1, 2, 3$ let $d_i$ be the probability that three random vertices of $G$ span exactly $i$ edges. We always choose a set of three different vertices, and all sets are equally likely. Then

$$ d_0 + d_1 + d_2 + d_3 = 1 . $$ {#eq:flga-sum-one}

Let $\rho$ be the *edge density* of $G$, the number of edges divided by $\binom n2$. It is the probability that a random pair is an edge. We can choose a random pair in two steps: first three random vertices, then two of the three. So $\rho$ is the mean of the edge density in the sample,

$$ \rho = \frac{d_1 + 2 d_2 + 3 d_3}{3} . $$ {#eq:flga-edge-density}

These relations are linear. They cannot prove Mantel's theorem, because $d_2 = 1$ and $d_0 = d_1 = d_3 = 0$ satisfies both, with $\rho = \frac23$. We need a reason why not every sample can be a path with two edges.

The reason sits at the vertices. Choose a random vertex $v$, and then a random pair of other vertices. The probability that both are neighbors of $v$ is

$$ \frac1n \sum_v \frac{\binom{d(v)}{2}}{\binom{n-1}{2}} = \frac{d_2}{3} + d_3 . $$ {#eq:flga-two-neighbors}

Here is why. The vertex and the pair form three random vertices with one of them marked. If the three span two edges, the marked vertex must be the middle one, and this has the probability $\frac13$. If they span a triangle, each mark is good. With 0 or 1 edges no mark is good.

Now put $x_v = \frac{d(v)}{n-1}$. The mean of the $x_v$ is $\rho$, since the sum of the degrees is twice the number of edges. The fraction $\binom{d(v)}{2} / \binom{n-1}{2}$ is almost $x_v^2$. Two different neighbors are chosen, and this makes it a little smaller:

$$ x_v^2 - \frac{\binom{d(v)}{2}}{\binom{n-1}{2}} = \frac{x_v (1 - x_v)}{n - 2} \le \frac{1}{4(n-2)} . $$ {#eq:flga-small-error}

The mean of the squares is at least the square of the mean. In other words, the mean of $(x_v - \rho)^2$ is not negative. So @eq:flga-two-neighbors gives

$$ \frac{d_2}{3} + d_3 \ge \rho^2 - \frac{1}{4(n-2)} . $$ {#eq:flga-first-square}

This is the relation that we missed. If $G$ has no triangle, then $d_3 = 0$, and @eq:flga-edge-density gives $\rho \ge \frac23 d_2$. Together

$$ \rho \ge 2 \cdot \frac{d_2}{3} \ge 2 \rho^2 - \frac{1}{2(n-2)} . $$

For large $n$ the last term is as small as we like, and we get $\rho \le \frac12$ in the limit. This is the bound of @thm:tur-mantel without its exact form.

::: example ex:flga-cube (The graph of the cube)
Let $G$ be the graph of the cube, with 8 vertices and 12 edges. Each vertex has 3 neighbors, and there are no triangles. There are $\binom83 = 56$ sets of three vertices. A set with two edges has a middle vertex and two of its neighbors, so there are $8 \cdot 3 = 24$ of them. There are $12 \cdot 6 = 72$ pairs of an edge and another vertex. They count each set with two edges twice, so $72 - 2 \cdot 24 = 24$ sets have exactly one edge. The other 8 sets have no edge. So

$$ d_0 = \tfrac17, \quad d_1 = \tfrac37, \quad d_2 = \tfrac37, \quad d_3 = 0 . $$

The formula @eq:flga-edge-density gives $\frac13 (\frac37 + \frac67) = \frac37$, and this is $12/28$. In @eq:flga-first-square the left side is $\frac17$. The right side is $\frac{9}{49} - \frac{1}{24} \approx 0.142$, slightly less than $\frac17 \approx 0.143$. For 8 vertices the error term still matters, since $\frac{9}{49} > \frac17$.
:::

## The same steps for another question

Color the edges of $G$ red, and color the missing edges blue. How few triangles with one color can there be? Three vertices form a triangle of one color when they span 0 or 3 edges of $G$, so we want a lower bound for $d_0 + d_3$.

Again we mark a vertex. Three vertices with 1 or 2 edges have exactly two marks at which an edge and a missing edge meet. So $\frac23 (d_1 + d_2)$ is the probability that a random pair at a random vertex $v$ has one neighbor and one vertex that is not a neighbor. In the limit this is the mean of $2 x_v (1 - x_v)$, and $2 x (1 - x) \le \frac12$ for each real $x$. We get $d_1 + d_2 \le \frac34$, up to an error of order $\frac1n$, and

$$ d_0 + d_3 \ge \frac14 $$

in the limit. This is the theorem of Goodman. The exact form for each $n$ follows in @sec:flga-averaging.

Look at what the two proofs have in common.

1. There is a small number $m$, here 3, and the unknown numbers are the densities of all graphs on $m$ vertices.
2. The quantity that we want is a linear function of these densities.
3. A marked vertex and a square give an inequality that is linear in the densities, up to an error of order $\frac1n$. For Goodman the square is $(1 - 2x)^2 \ge 0$, which says the same as $2x(1-x) \le \frac12$.
4. A combination of the inequalities gives the bound.

The step that needs an idea is the choice of the marks and of the squares. For $m = 3$ we can guess it. For $m = 5$ there are 34 graphs. With one, two or three marked vertices there are many squares, and the right combination is hard to see. But all relations are linear, and the squares are given by coefficients. So a computer can search for them.

To make this precise we need words for a small graph with marked vertices, for its density, and for the product of two such densities. These are the flags of the next section.

::: pitfall pit:flga-limit-only (What the method gives)
The method gives bounds for densities when $n$ goes to infinity. Its error of order $\frac1n$ hides the exact numbers. Take @eq:flga-first-square. This inequality does not give the bound $\lfloor n^2/4 \rfloor$ of @thm:tur-mantel. An extra step can remove the error, and in @sec:flga-pentagons a blow-up does it. Such a step is not always possible.
:::

::: check chk:flga-opening
1. Compute $d_0, \dots, d_3$ for $K_{3,3}$, and test @eq:flga-edge-density.
2. Why does the vector $d_2 = 1$, $d_0 = d_1 = d_3 = 0$ violate @eq:flga-first-square for large $n$?
3. For which graphs is the mean of the $(x_v - \rho)^2$ equal to 0?
:::
