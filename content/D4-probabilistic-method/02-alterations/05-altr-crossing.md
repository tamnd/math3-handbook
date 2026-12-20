---
title: The crossing lemma
---

A graph is [[planar-graph|planar]] when it has a drawing in the plane in which no two edges cross. A graph with many edges is not planar, and it seems plain that it must have many crossings. The crossing lemma makes this exact, and its proof deletes vertices at random.

A drawing of a graph $G$ puts each vertex at its own point of the plane, and each edge on a simple curve that joins its two ends and passes through no other vertex. We call a drawing good if it has three properties. Two edges meet in finitely many points. Two edges with a common end meet only at that end. Two edges with no common end meet at most once, where they cross. A crossing is a pair of edges with no common end that meet. Drawings with straight edges in which no three vertices lie on a line are good. @fig:altr-crossing shows two such drawings of $K_6$.

::: definition def:altr-crossing-number (Crossing number)
The **crossing number** $\operatorname{cr}(G)$ of a graph $G$ is the least number of crossings in a good drawing of $G$.
:::

A good drawing with no crossing is a drawing of a plane graph, so $\operatorname{cr}(G) = 0$ exactly when $G$ is planar. Some books allow all drawings in the definition. A drawing with the least number of crossings can always be made good, by exchanging pieces of two edges at a point where they meet, so both definitions give the same number. We use only good drawings and do not need this fact.

::: figure fig:altr-crossing {fig=d4-altr-crossing width=1}
Two drawings of $K_6$ with straight edges. (a) On a regular hexagon, each set of four vertices gives one crossing, so there are $\binom{6}{4} = 15$ crossings. (b) On two triangles, one inside the other and turned a little, there are 3 crossings, shown as accent dots.
:::

## A bound from Euler's formula

::: proposition prop:altr-crossing-euler (Crossings from Euler's formula)
Let $G$ have $n \ge 3$ vertices and $m$ edges. Then $\operatorname{cr}(G) \ge m - 3n + 6$. So $\operatorname{cr}(G) \ge m - 3n$ for every graph $G$.
:::

::: proof
Take a good drawing of $G$ with $\operatorname{cr}(G)$ crossings, and remove one of the two edges of each crossing. At most $\operatorname{cr}(G)$ edges go, and the drawing of the graph $H$ that remains has no crossing. So $H$ is planar, with $n$ vertices and at least $m - \operatorname{cr}(G)$ edges.

We show that $H$ has at most $3n - 6$ edges. If $H$ is connected, this is @prop:planar-edge-bound, which comes from Euler's formula (@thm:euler-formula). Otherwise let $H$ have $c \ge 2$ components with $n_1, \dots, n_c$ vertices. A component with $n_i \ge 3$ vertices has at most $3 n_i - 6$ edges, and a component with one or two vertices has at most $n_i - 1$ edges. In all cases a component has at most $3 n_i - 3$ edges, and the sum is at most $3n - 3c \le 3n - 6$. Hence $m - \operatorname{cr}(G) \le 3n - 6$.

For the second claim, a graph with $n \le 2$ vertices has $m \le 1$. Then $m - 3n < 0$ when $n \ge 1$, and $m - 3n = 0$ when $n = 0$.
:::

For $K_6$ the bound is $15 - 18 + 6 = 3$, and the drawing in @fig:altr-crossing (b) has 3 crossings. So $\operatorname{cr}(K_6) = 3$. For $K_n$ with large $n$ the bound is about $n^2/2$, while the hexagon drawing has $\binom{n}{4}$ crossings. The truth is of the order $n^4$, and the next theorem proves it.

## The crossing lemma

::: theorem thm:altr-crossing-lemma (Crossing lemma)
Let $G$ have $n$ vertices and $m \ge 4n$ edges. Then
$$ \operatorname{cr}(G) \ge \frac{m^3}{64 n^2} . $$
:::

::: proof
Fix a good drawing of $G$ with $\operatorname{cr}(G)$ crossings. Let $0 < p \le 1$, and put each vertex into a set $S$ with probability $p$, independently of the other vertices. Let $H$ be the subgraph induced by $S$, drawn as in the drawing of $G$. This drawing of $H$ is good. Let $n_H$, $m_H$ and $x_H$ be the numbers of vertices, edges and crossings of this drawing of $H$. By @prop:altr-crossing-euler,
$$ x_H \ge \operatorname{cr}(H) \ge m_H - 3 n_H . $$
This holds for each outcome, so it holds for the means.

We compute the means. A vertex is in $S$ with probability $p$, so $\mathbb{E}[n_H] = pn$. An edge is in $H$ when its two ends are in $S$, so $\mathbb{E}[m_H] = p^2 m$. A crossing is a pair of edges with no common end, because the drawing is good. So it involves four distinct vertices, and it is a crossing of the drawing of $H$ when all four are in $S$. Hence $\mathbb{E}[x_H] = p^4 \operatorname{cr}(G)$. By linearity of expectation,
$$ p^4 \operatorname{cr}(G) \ge p^2 m - 3 p n , \qquad \operatorname{cr}(G) \ge \frac{m}{p^2} - \frac{3n}{p^3} . $$
Take $p = 4n/m$, which is at most 1 since $m \ge 4n$. Then
$$ \operatorname{cr}(G) \ge \frac{m^3}{16 n^2} - \frac{3 m^3}{64 n^2} = \frac{m^3}{64 n^2} . $$
:::

The proof uses the weak bound $m - 3n$ on a random part of the graph. The part has $p^2 m$ edges and $pn$ vertices, so for the right $p$ the weak bound is strong for the part. Each crossing of the part is a crossing of $G$, and it survives with probability $p^4$.

For $K_n$ we have $m = n(n - 1)/2$, and $m \ge 4n$ when $n \ge 9$. The lemma gives $\operatorname{cr}(K_n) \ge n(n - 1)^3 / 512$. A. Hill found drawings of $K_n$ with
$$ H(n) = \frac{1}{4} \left\lfloor \frac{n}{2} \right\rfloor \left\lfloor \frac{n - 1}{2} \right\rfloor \left\lfloor \frac{n - 2}{2} \right\rfloor \left\lfloor \frac{n - 3}{2} \right\rfloor $$
crossings, about $n^4/64$, and R. K. Guy conjectured that they are optimal. The conjecture is proved for $n \le 12$. So the lemma gives the right order $n^4$, and its constant is too small by a factor of about 8. @fig:altr-crossing-random shows the two bounds against $H(n)$.

::: figure fig:altr-crossing-random {fig=d4-altr-crossing-random width=1}
Lower bounds for $\operatorname{cr}(K_n)$ as parts of Hill's count $H(n)$, for $9 \le n \le 80$. The solid curve is the crossing lemma, which tends to $1/8$. The dashed curve is the bound $m - 3n + 6$ of @prop:altr-crossing-euler, which tends to 0.
:::

The lemma is sharp up to a constant factor for all $m \ge 4n$. Take $n/k$ disjoint copies of $K_k$ with $k$ about $2m/n$. The graph has about $m$ edges. Draw each copy on a regular polygon, with $\binom{k}{4}$ crossings, and keep the copies apart. The total is about $(n/k) k^4 / 24 = m^3 / (3 n^2)$.

## Counting crossings by a program

@alg:altr-crossings counts the crossings of a drawing with straight edges. Two segments $ab$ and $cd$ with no common end cross when $c$ and $d$ lie on different sides of the line $ab$, and $a$ and $b$ lie on different sides of the line $cd$. The side is the sign of a $2 \times 2$ determinant.

::: algorithm alg:altr-crossings (Crossings of a straight-line drawing)
1. let $x = 0$
2. for each pair of edges $ab$ and $cd$ with no common end: increase $x$ by 1 if the line $ab$ separates $c$ from $d$ and the line $cd$ separates $a$ from $b$
3. return $x$
:::

```go file=examples/D4/deletion/deletion.go region=crossings
count := 0
for i, e := range edges {
    for _, f := range edges[i+1:] {
        if e[0] == f[0] || e[0] == f[1] || e[1] == f[0] || e[1] == f[1] {
            continue // edges with a common end do not cross
        }
        a, b, c, d := pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]]
        if orient(a, b, c)*orient(a, b, d) < 0 && orient(c, d, a)*orient(c, d, b) < 0 {
            count++
        }
    }
}
return count
```

The tests of the program count 15 crossings for $K_6$ on a regular hexagon, 5 for $K_5$ on a regular pentagon, and 3 for the drawing of $K_6$ on two triangles.

## Points and lines

Let $P$ be a finite set of points and $L$ a finite set of lines in the plane. An incidence is a pair $(q, \ell)$ with $q \in P$, $\ell \in L$ and $q$ on $\ell$. Let $I(P, L)$ be the number of incidences. Two points lie on one line, so a short count gives $I(P, L) \le \lvert P \rvert \lvert L \rvert^{1/2} + \lvert L \rvert$, and E. Szemerédi and W. T. Trotter found the right order [@szemereditrotter1983]. L. A. Székely saw that the crossing lemma gives a short proof [@szekely1997].

::: theorem thm:altr-szemeredi-trotter (Szemerédi and Trotter)
For a finite set $P$ of points and a finite set $L$ of lines in the plane,
$$ I(P, L) \le 4 \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} + 4 \lvert P \rvert + \lvert L \rvert . $$
:::

::: proof
A line with no point of $P$ adds nothing to $I(P, L)$, and the right side grows with $\lvert L \rvert$. So we may assume that each line holds a point of $P$. Build a graph $G$ with the vertex set $P$. On each line $\ell$ with $k_\ell$ points, join each point to the next point along $\ell$, which gives $k_\ell - 1$ edges. Two points lie on one line only, so no pair is joined twice. Thus $G$ has $n = \lvert P \rvert$ vertices and
$$ m = \sum_{\ell \in L} (k_\ell - 1) = I(P, L) - \lvert L \rvert $$
edges. Draw each edge as the segment between its ends. A segment holds no point of $P$ other than its ends, and on each line the segments meet only at common ends. So the drawing is good, and each crossing lies at the meeting point of two lines. Two lines meet at most once, and at that point at most one segment of each line passes. So
$$ \operatorname{cr}(G) \le \binom{\lvert L \rvert}{2} < \frac{\lvert L \rvert^2}{2} . $$
If $m < 4n$, then $I(P, L) = m + \lvert L \rvert < 4 \lvert P \rvert + \lvert L \rvert$. If $m \ge 4n$, the crossing lemma gives $m^3 / (64 n^2) < \lvert L \rvert^2 / 2$, so
$$ m < \bigl( 32 \, \lvert P \rvert^2 \lvert L \rvert^2 \bigr)^{1/3} < 4 \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} , $$
and $I(P, L) = m + \lvert L \rvert < 4 (\lvert P \rvert \lvert L \rvert)^{2/3} + \lvert L \rvert$. In both cases the bound holds.
:::

The exponent $2/3$ cannot be lowered, as a grid shows.

::: example ex:altr-grid-lines (A grid with many incidences)
Let $k \ge 1$. Take the points $P = \{1, \dots, k\} \times \{1, \dots, 2k^2\}$ and the lines $y = ax + b$ with $a \in \{1, \dots, k\}$ and $b \in \{1, \dots, k^2\}$. For $x = 1, \dots, k$ the value $ax + b$ lies between 2 and $2k^2$, so each line holds $k$ points of $P$. Then $\lvert P \rvert = 2k^3$, $\lvert L \rvert = k^3$ and $I(P, L) = k^4$. Since $(\lvert P \rvert \lvert L \rvert)^{2/3} = 2^{2/3} k^4$,
$$ I(P, L) = 2^{-2/3} \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} \approx 0.63 \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} . $$
So the theorem is sharp up to a constant factor. @fig:altr-incidences shows the case $k = 3$.
:::

::: figure fig:altr-incidences {fig=d4-altr-incidences width=1}
The grid of @ex:altr-grid-lines for $k = 3$: 54 points and 27 lines, with 81 incidences. The three lines through the point $(2, 9)$ are in the accent color. The horizontal scale is larger than the vertical scale.
:::

::: check chk:altr-crossing
1. Compute the bound of @prop:altr-crossing-euler for $K_{3,3}$, and for the Petersen graph, which has 10 vertices and 15 edges.
2. In the proof of the crossing lemma, where is it used that the drawing is good?
3. Why does the proof of @thm:altr-szemeredi-trotter join only consecutive points on each line, and not all pairs?
:::
