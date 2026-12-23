---
title: Unit distances
---

In 1946 P. Erdős asked how often the distance 1 can occur among $n$ points of the plane [@erdos1946]. This is a question about a graph.

::: definition def:zara-unit-graph (Unit distance graph)
Let $P$ be a finite set of points in the plane. The **unit distance graph** of $P$ has the vertex set $P$, and two points are adjacent if their distance is exactly 1. We write $u(P)$ for the number of its edges, and $u(n)$ for the largest value of $u(P)$ for a set $P$ of $n$ points.
:::

The number 1 has no special role: we can scale the plane, so each fixed distance gives the same function $u(n)$.

::: example ex:zara-unit-grid (A grid and a hexagon)
The 25 points $(x, y)$ with $x, y \in \{0, 1, 2, 3, 4\}$ have $2 \cdot 5 \cdot 4 = 40$ pairs at distance 1. The distance $\sqrt 5$ is better. It belongs to the vectors $(1, 2)$, $(2, 1)$, $(1, -2)$, $(2, -1)$ and their negatives. Each of these four directions gives $4 \cdot 3 = 12$ pairs, together $48$. After a scaling by $1/\sqrt 5$ we get $u(25) \ge 48$.

The corners of a regular hexagon with side 1 and its center are 7 points. The six sides and the six segments to the center have length 1, so $u(7) \ge 12$.
:::

Two different circles with radius 1 have at most two common points. This fact about circles becomes a forbidden subgraph.

::: proposition prop:zara-unit (A first bound)
A unit distance graph contains no $K_{2,3}$, and $u(n) \le n^{3/2}$ for every $n \ge 1$.
:::

::: proof
Suppose that the points $a \ne b$ both have the distance 1 from three points $x$, $y$, $z$. Then $x, y, z$ lie on both circles with radius 1 around $a$ and $b$. Different circles have at most two common points, so this is impossible. By @thm:tur-kst with $s = 2$ and $t = 3$
$$ u(n) \le \operatorname{ex}(n, K_{2,3}) \le \frac{\sqrt 2}{2} \, n^{3/2} + \frac{n}{2} . $$
For $n \ge 3$ we have $\frac{1}{2} \le \left(1 - \frac{\sqrt 2}{2}\right) \sqrt n$, since $0.29 \cdot 1.73 > 0.5$. So the right side is at most $n^{3/2}$. For $n = 1$ and $n = 2$ the claim is $0 \le 1$ and $1 \le 2^{3/2}$.
:::

In space the same idea works with one more point. Three points $a, b, c$ and three points $x, y, z$ cannot have all nine distances equal to 1. If $a, b, c$ are on a line, then a sphere with radius 1 around $x$ meets the line in three points, which is impossible. Otherwise $x$, $y$, $z$ lie on the line through the center of the circle $abc$ perpendicular to its plane, and the sphere around $a$ meets this line in at most two points. So a unit distance graph in space has no $K_{3,3}$ and at most a constant times $n^{5/3}$ edges. In dimension 4 the method breaks down, and there are point sets with about $n^2/4$ pairs at distance 1 (@exr:zara-unit-four-thirds).

## A better exponent

The graph $K_{2,3}$ is not the only obstruction. The points and the circles lie in the plane, and arcs of circles cannot be drawn without many crossings. J. Spencer, E. Szemerédi and W. T. Trotter proved that $u(n) \le c \, n^{4/3}$ [@spencerszemeredi1984]. L. A. Székely found a short proof from the [[crossing-number|crossing number]] [@szekely1997]. @exr:altr-unit-circles has the main step, and @exr:zara-unit-four-thirds asks for a proof with the constant 5.

A proof that uses only the forbidden $K_{2,3}$ cannot give an exponent below $\frac{3}{2}$. The polarity graph has no $C_4$, so it has no $K_{2,3}$, and it has about $\frac{1}{2} n^{3/2}$ edges. So for large $n$ it is not a unit distance graph.

## The conjecture of Erdős and the claims of 2026

From below, Erdős used a square grid and a distance that occurs for many vectors, as in @ex:zara-unit-grid. He got $u(n) \ge n^{1 + c/\log\log n}$ for a constant $c > 0$ and all large $n$. The exponent tends to 1, and he conjectured that $u(n) \le n^{1 + o(1)}$. For eighty years no better lower bound was known.

In 2026 several preprints claimed new bounds. None of them was refereed when this chapter was written, so we record them as claims, and no proof here uses them.

- On 20 May 2026 OpenAI announced a construction with at least $n^{1 + \delta}$ pairs at distance 1 for a fixed $\delta > 0$ and infinitely many $n$ [@openai2026d]. This would show that the conjecture is false. A preprint of the same day by nine mathematicians explains and simplifies the construction [@alonbloom2026].
- W. Sawin claims more than $n^{1.014}$ pairs for arbitrarily large $n$, also in a preprint of 20 May 2026 [@sawin2026].
- On 23 September 2026 OpenAI published a preprint that claims the upper bound $u(n) \le c \, n^{4/3 - \varepsilon}$ for some fixed $\varepsilon > 0$ that it does not compute [@openai2026c].

So the proved bounds are $n^{1 + c/\log\log n}$ and a constant times $n^{4/3}$, and the claims are inside this range.

::: check chk:zara-unit-distances
1. Compute the number of pairs at distance 5 in the grid of 25 points of @ex:zara-unit-grid.
2. Find a unit distance graph that contains $K_{2,2}$.
3. Why is the graph $K_4$ not a unit distance graph? Does @prop:zara-unit show it?
:::
