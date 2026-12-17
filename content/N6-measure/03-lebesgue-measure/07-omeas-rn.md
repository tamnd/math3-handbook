---
title: Lebesgue measure on $\mathbb{R}^n$
---

Everything so far works in $\mathbb{R}^n$ with boxes in place of intervals. A box is a product $B = I_1 \times \dots \times I_n$ of bounded intervals, and its volume is $|B| = \ell(I_1) \cdots \ell(I_n)$. For $n = 2$ the boxes are rectangles and the volume is area. This section sets up Lebesgue measure on $\mathbb{R}^n$, compares it with the Jordan content of N2 by counting squares, and proves that it is the only translation invariant measure with the unit cube of measure $1$.

## Outer measure and boxes

The Lebesgue outer measure of $E \subseteq \mathbb{R}^n$ is
$$ m^*(E) = \inf \Big\{ \sum_k |B_k| : B_k \text{ open boxes}, \ E \subseteq \bigcup_k B_k \Big\}, $$ {#eq:omeas-outer-rn}
and a set is Lebesgue measurable if it passes the test of Carathéodory for this $m^*$. The proof of @prop:omeas-outer-properties works word for word, so $m^*$ is an outer measure, and @thm:omeas-caratheodory gives the $\sigma$-algebra $\mathcal{L}(\mathbb{R}^n)$ and the measure $m$ on it. When the dimension matters we write $m_n$.

The step that needs new work is the analogue of @thm:omeas-interval. In the plane, cover the rectangle $Q = [0, 2] \times [0, 1]$ by the two open rectangles $(-0.1, 1.2) \times (-0.1, 1.1)$ and $(0.9, 2.1) \times (-0.2, 1.2)$. Draw the lines through all the sides of all three rectangles. They cut the plane into a grid of small rectangles, the cells. Each cell inside $Q$ lies inside one of the two open rectangles, because the sides of the open rectangles are grid lines, so a cell cannot be half in and half out. The area of $Q$ is the sum of the areas of its cells, and each cell is counted at least once in the areas of the covering rectangles. So the two areas add up to at least $2$.

::: proposition prop:omeas-box
For every box $B \subseteq \mathbb{R}^n$, open, closed or neither, $m^*(B) = |B|$.
:::

::: proof
Let $Q$ be a closed box. Enlarging $Q$ a little gives an open box of volume close to $|Q|$, so $m^*(Q) \le |Q|$. Now let open boxes $B_k$ cover $Q$. By the theorem of Heine and Borel finitely many, $B_1, \dots, B_N$, cover $Q$. In each coordinate $i$, list all the ends of the $i$th sides of $Q, B_1, \dots, B_N$. These points cut $\mathbb{R}$ into intervals, and their products cut $\mathbb{R}^n$ into cells. Each cell is a product of intervals between consecutive listed points, so for each box $B_j$ the open cell is either inside $B_j$ or disjoint from it. Each cell of $Q$ has a point in some $B_j$, so the cell lies in the closure of $B_j$. Volume is additive over the cells of a box: multiply out $\prod_i \ell(I_i) = \prod_i \sum_r \ell(I_{i,r})$. Hence
$$ |Q| = \sum_{\text{cells } P \subseteq Q} |P| \le \sum_{j=1}^{N} \ \sum_{\text{cells } P \subseteq \overline{B_j}} |P| = \sum_{j=1}^{N} |B_j|. $$
So $m^*(Q) = |Q|$. Any box $B$ lies between two closed boxes of volumes close to $|B|$, which gives $m^*(B) = |B|$.
:::

The proof of @lem:omeas-half-line works for the half spaces $\{x : x_i > a\}$: a hyperplane $x_i = a$ cuts each box into two boxes whose volumes add up. So these half spaces are measurable. Their intersections give all boxes, every open set of $\mathbb{R}^n$ is a countable union of open boxes with rational corners, and so every Borel set is measurable and $m(B) = |B|$ for every box. The proof of @thm:omeas-regularity also goes through: Lebesgue measure on $\mathbb{R}^n$ is outer and inner regular, and every measurable set differs from a Borel set by a subset of a Borel null set.

## Counting squares

Inner and outer measure suggest a way to compute. Cut the plane into squares of side $2^{-k}$. The squares inside $E$ give a lower bound for $m(E)$, and the squares that meet $E$ give an upper bound. @fig:omeas-dyadic-disc does this for the unit disc.

::: figure fig:omeas-dyadic-disc {fig=n6-omeas-dyadic-disc width=0.95}
The unit disc over grids of squares of side $\frac12$, $\frac14$ and $\frac18$. Dark squares lie in the disc; light squares meet it without lying in it. The dark area and the total area bound $\pi$ from below and from above.
:::

::: algorithm alg:omeas-dyadic (Inner and outer dyadic counts)
1. given a closed set $E$ in a box $R$ with corners on the grid of side $h = 2^{-k}$
2. set $a = 0$ and $A = 0$
3. for each closed square $Q$ of side $h$ in the grid of $R$
4. | if $Q \subseteq E$, set $a = a + 1$
5. | if $Q \cap E \ne \varnothing$, set $A = A + 1$
6. return $a h^2$ and $A h^2$
:::

Steps 3 to 5 are these lines. The set answers the two questions of steps 4 and 5 through the methods `Contains` and `Meets`; for a disc both are exact tests on the corner farthest from the centre and the point nearest to it.

```go file=examples/N6/outer/outer.go region=dyadic
for i := 0; i < nx; i++ {
    for j := 0; j < ny; j++ {
        q := Box{r.X0 + float64(i)*h, r.Y0 + float64(j)*h,
            r.X0 + float64(i+1)*h, r.Y0 + float64(j+1)*h}
        if s.Contains(q) {
            inner++
        }
        if s.Meets(q) {
            outer++
        }
    }
}
```

The squares inside $E$ lie in $E$, and they overlap only along edges, which have measure $0$, so $a h^2 \le m(E)$. The squares that meet $E$ cover $E$, so $m(E) \le A h^2$. For the unit disc the program gives these bounds.

| $k$ | inner area | outer area | gap |
|---|---|---|---|
| 1 | 1 | 4 | 3 |
| 3 | 2.5625 | 3.5 | 0.9375 |
| 5 | 3.007812 | 3.253906 | 0.246094 |
| 7 | 3.107910 | 3.170166 | 0.062256 |
| 10 | 3.137589 | 3.145397 | 0.007809 |

The gap halves when $k$ grows by one. The squares in the gap are the squares that meet the circle, about $8 \cdot 2^k$ of them, each of area $4^{-k}$.

## Jordan content

N2 measured a bounded set $D$ by the Riemann integral of $1$ over $D$, the volume $v(D)$, and it needed $D$ to be Jordan measurable: its boundary has content zero (@def:jordan-measurable). The lower and upper Riemann sums of the function $1_D$ over a grid are exactly the inner and outer areas of @alg:omeas-dyadic. So Jordan content is the common limit of the two counts, when they have one.

::: proposition prop:omeas-jordan
Every Jordan measurable set $D \subseteq \mathbb{R}^n$ is Lebesgue measurable, and $m(D) = v(D)$.
:::

::: proof
The boundary $\partial D$ has content zero, so it can be covered by finitely many boxes of total volume less than $\varepsilon$, for every $\varepsilon > 0$. So $m^*(\partial D) = 0$. The interior of $D$ is open, so Borel. Since $D$ is the union of its interior and the set $D \cap \partial D$ of outer measure $0$, it is measurable.

For the grid of side $2^{-k}$ the inner area $a_k$ and the outer area $A_k$ satisfy $a_k \le m(D) \le A_k$, as above. They are the lower and the upper sum of $1_D$ for that grid. Since $1_D$ is Riemann integrable (N2, @thm:mult-integrable-content-zero), both sums tend to $\int 1_D = v(D)$ as $k \to \infty$. So $m(D) = v(D)$.
:::

The converse fails. Let $S$ be the fat Cantor set and $E = S \times [0, 1]$ in the plane. The sets $S_k \times [0, 1]$ are finite unions of rectangles of total area $\frac12 + 2^{-k-1}$, and they decrease to $E$, so $m(E) = \frac12$ by continuity from above. But $S$ contains no interval, so no square lies in $E$ and every inner count is $0$. The outer counts tend to $m(E) = \frac12$, since $E$ is compact (@exr:omeas-dyadic-counts), but slowly: the program gives the outer areas $0.8750$, $0.7188$, $0.6172$ and $0.5605$ for $k = 4, 6, 8, 10$. The two counts never meet, so $E$ is not Jordan measurable, although it has a Lebesgue measure.

## Translations and dilations

::: proposition prop:omeas-dilation
Let $E \subseteq \mathbb{R}^n$ be Lebesgue measurable, $x \in \mathbb{R}^n$ and $r \ne 0$. Then $E + x$ and $rE$ are Lebesgue measurable, with
$$ m(E + x) = m(E), \qquad m(rE) = |r|^n \, m(E). $$ {#eq:omeas-dilation}
:::

@fig:omeas-dilation shows the factor $|r|^n$ for an L made of three unit squares and $r = 2$.

::: figure fig:omeas-dilation {fig=n6-omeas-dilation width=0.75}
Left: a set $E$ of three unit squares. Right: the set $2E$. Each unit square of $E$ becomes a square of side $2$, made of four unit squares (one is outlined), so $m(2E) = 4 \cdot 3 = 12$.
:::

::: proof
The map $\phi(y) = ry + x$ carries a box $B$ to a box with all sides multiplied by $|r|$, so $|\phi(B)| = |r|^n |B|$. Covers of $E$ by open boxes go to covers of $\phi(E)$ and back, so $m^*(\phi(S)) = |r|^n m^*(S)$ for every set $S$. The proof of @prop:omeas-translate-line then shows that $\phi(E)$ passes the test.
:::

Chapter 11 proves the general rule $m(T(E)) = |\det T| \, m(E)$ for a linear map $T$, of which @eq:omeas-dilation is the case $T = r I$.

## Only one invariant measure

Translation invariance and the size of one cube fix Lebesgue measure completely. The proof counts cubes again. The dyadic cubes of level $k$ are the boxes $\prod_i (j_i 2^{-k}, (j_i + 1) 2^{-k}]$ with integers $j_i$. They are translates of each other, and $2^{nk}$ of them make up the unit cube $(0, 1]^n$.

::: theorem thm:omeas-translation-unique (Uniqueness of Lebesgue measure)
Let $\mu$ be a measure on the Borel sets of $\mathbb{R}^n$ with $\mu(E + x) = \mu(E)$ for every Borel set $E$ and every $x \in \mathbb{R}^n$, and with $c = \mu((0, 1]^n) < \infty$. Then $\mu = c \, m$ on the Borel sets. In particular, Lebesgue measure is the only translation invariant Borel measure that gives $(0, 1]^n$ the measure $1$.
:::

::: proof
A dyadic cube $P$ of level $k$ has $2^{nk}$ translates that make up $(0, 1]^n$, so $2^{nk} \mu(P) = c$ and $\mu(P) = c \, 2^{-nk} = c \, m(P)$. Every bounded set lies in finitely many translates of $(0, 1]^n$, so $\mu$ is finite on bounded sets.

Let $B = \prod_i (a_i, b_i]$ be a bounded half open box. Let $D_k$ be the union of the dyadic cubes of level $k$ inside $B$, and $D_k'$ the union of those that meet $B$. Then $D_k \subseteq B \subseteq D_k'$, and both are finite disjoint unions of cubes, on which $\mu = c \, m$. So
$$ c \, m(D_k) \le \mu(B) \le c \, m(D_k'). $$
Since $D_k \supseteq \prod_i (a_i + 2^{-k}, b_i - 2^{-k}]$ and $D_k' \subseteq \prod_i (a_i - 2^{-k}, b_i + 2^{-k}]$ once $2^{-k}$ is small, both bounds tend to $c \, m(B)$. So $\mu(B) = c \, m(B)$.

Let $\mathcal{A}_n$ be the finite disjoint unions of boxes $\prod_i (a_i, b_i]$ with $-\infty \le a_i < b_i \le \infty$. As on the line, this is an algebra that generates the Borel sets, and $m$ on $\mathcal{A}_n$ is a $\sigma$-finite premeasure. An unbounded box is the increasing union of bounded ones, so by continuity from below $\mu = c \, m$ on $\mathcal{A}_n$. Both $\mu$ and $c \, m$ are measures on the Borel sets that extend the $\sigma$-finite premeasure $c \, m$ on $\mathcal{A}_n$, so they are equal by @thm:omeas-extension.
:::

The condition $c < \infty$ matters. The measure that gives every nonempty Borel set the measure $\infty$ is translation invariant, and so is counting measure; neither is a multiple of $m$. The same kind of uniqueness holds for the Haar measure of a locally compact group, a subject beyond this volume.

::: check chk:omeas-rn
1. Find $m_2$ of the triangle with corners $(0, 0)$, $(1, 0)$, $(0, 1)$ by @prop:omeas-jordan, and say why the diagonal side has measure $0$.
2. In @fig:omeas-dyadic-disc with $k = 1$, why do all $16$ squares meet the disc?
3. Let $E \subseteq \mathbb{R}^3$ be measurable with $m(E) = 5$. Find $m(-2E + (1, 1, 1))$.
:::
