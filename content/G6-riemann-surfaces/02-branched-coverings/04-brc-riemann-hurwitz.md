---
title: The Riemann-Hurwitz formula
---

A covering map with $n$ sheets multiplies the Euler characteristic by $n$ (@prop:cell-covering-euler). A branched covering does the same, except that each ramification point $p$ removes $e_p - 1$ points from a fibre. This section turns that count into a formula for the genus.

## The formula

::: theorem thm:brc-riemann-hurwitz (Riemann-Hurwitz)
Let $f \colon X \to Y$ be a branched covering of degree $n$, where $X$ has genus $g$ and $Y$ has genus $h$. Then the **Riemann-Hurwitz formula**
$$ 2g - 2 = n (2h - 2) + \sum_{p \in X} (e_p - 1) $$ {#eq:brc-riemann-hurwitz}
holds. The sum is finite, since only the ramification points contribute.
:::

::: proof
The proof has three steps.

1. Triangulate $Y$ so that the branch points are vertices and each triangle is small.
2. Lift each triangle to $n$ triangles of $X$.
3. Count the cells of $X$.

Let $B$ be the branch locus. For each $b \in B$ choose a disc $D_b$ as in @eq:brc-over-disc, with the discs pairwise disjoint.

*A triangulation of $Y$.* By Section 1.2, $Y$ is a compact smooth surface, so it has a triangulation by @thm:pou-triangulation: a finite simplicial complex with a homeomorphism from its space to $Y$. If $b \in B$ lies inside a triangle, join it to the three vertices, which cuts the triangle into three. If $b$ lies inside an edge, join it to the opposite vertices of the two triangles on that edge. After these steps each point of $B$ is a vertex. Barycentric subdivision keeps the vertices, and it shrinks the simplices (@lem:exc-diameter). By the Lebesgue number of the open cover of $Y$ by $Y \setminus B$ and the discs $D_b$ (@thm:cpt-lebesgue-number), after enough subdivisions each closed triangle lies in one of these sets. A closed triangle meets $B$ only in its vertices. So a closed triangle with a vertex $b \in B$ lies in $D_b$, and the others lie in $Y \setminus B$.

*Lifting the simplices.* Let $T$ be a closed triangle or edge with no vertex in $B$. It is simply connected and lies in $Y \setminus B$, so by @prop:brc-covering-off-branch and @cor:covr-simply-connected-lift the inclusion of $T$ has $n$ lifts to $X$, one through each point over a point of $T$. A lift is continuous and injective on the compact set $T$, so it is a homeomorphism onto its image. Now let $T$ have the vertex $b \in B$. The set $T \setminus \{ b \}$ is simply connected, and it lies in $D_b \setminus \{ b \}$. By @eq:brc-over-disc, $f^{-1}(D_b \setminus \{ b \})$ is the union of the punctured discs $U_i \setminus \{ p_i \}$, on which $f$ is the covering $z_i \mapsto z_i^{k_i}$. So $T \setminus \{ b \}$ has $k_i$ lifts into $U_i$, and $n$ lifts in all. Each lift extends continuously to $T$ by $b \mapsto p_i$, since $|z_i| = |w|^{1/k_i}$ tends to $0$ with $w$. Again each lift is injective (@fig:brc-lifted-triangulation).

*Counting.* The lifted vertices, open edges and open triangles are the cells of a finite CW structure on $X$, with the lifted closed triangles as the closed $2$-cells. Let $Y$ have $V$ vertices, $E$ edges and $F$ triangles. Each open edge and each open triangle has $n$ lifts. A vertex outside $B$ has $n$ points over it, and $b \in B$ has
$$ |f^{-1}(b)| = n - \sum_{p \in f^{-1}(b)} (e_p - 1) . $$
Hence $\chi(X) = n V - n E + n F - \sum_{p} (e_p - 1) = n \chi(Y) - \sum_p (e_p - 1)$, by @thm:cell-euler-invariance. With $\chi = 2 - 2g$ from Section 1.8, this is @eq:brc-riemann-hurwitz.
:::

::: figure fig:brc-lifted-triangulation {fig=g6-brc-lifted-triangulation width=0.8}
On the right, triangles of $Y$ round a branch point $b$, drawn as a hexagon of six triangles. On the left, their lift under a map with $e_p = 2$ over $b$: twelve triangles round $p$, since each triangle has two lifts, and the vertex $b$ has one.
:::

By part 1 of @prop:brc-monodromy-product, the contribution of a branch point $b$ is $n$ minus the number of cycles of its local monodromy. So the genus can be read from the monodromy permutations. The Go package `monodromy` does this.

::: algorithm alg:brc-genus (Genus from monodromy)
Input: the degree $n$, the genus $h$ of $Y$, and the local monodromies $\sigma_b \in S_n$ for $b \in B$.

1. For each $b$, count the cycles $c(\sigma_b)$ of $\sigma_b$, fixed points included.
2. Set $R = \sum_b (n - c(\sigma_b))$.
3. If $R$ is odd, stop: the data are not those of a branched covering. Otherwise output $g = 1 + n (h - 1) + R/2$.
:::

```go file=examples/G6/monodromy/genus.go region=genus
// Genus returns the genus g of a branched covering of degree n of a surface
// of genus h with the local monodromies sigmas, by the Riemann-Hurwitz
// formula 2g - 2 = n(2h - 2) + R with R = sum of n - cycles(sigma).
func Genus(n, h int, sigmas [][]int) (int, error) {
    if n < 1 || h < 0 {
        return 0, fmt.Errorf("monodromy: degree %d and genus %d", n, h)
    }
    R := 0
    for _, s := range sigmas {
        if len(s) != n {
            return 0, fmt.Errorf("monodromy: %v is not in S_%d", s, n)
        }
        c, err := Cycles(s)
        if err != nil {
            return 0, err
        }
        R += n - c
    }
    if R%2 != 0 {
        return 0, fmt.Errorf("monodromy: R = %d is odd", R)
    }
    return 1 + n*(h-1) + R/2, nil
}
```

For the torus and $\wp$, @prop:brc-wp-degree gives $n = 2$, $h = 0$ and four points with $e = 2$. The formula says $2g - 2 = 2(-2) + 4 = 0$, so $g = 1$, as it should be. For $z \mapsto z^n$ it says $-2 = n(-2) + 2(n - 1)$. Since the sum in @eq:brc-riemann-hurwitz is not negative, the formula gives $g \ge h$ for each branched covering.

## Hyperelliptic surfaces

::: definition def:brc-hyperelliptic (Hyperelliptic surface)
A compact Riemann surface of genus $g \ge 2$ is a **hyperelliptic Riemann surface** if it has a branched covering of degree $2$ to $\mathbb{P}^1$.
:::

Let $h \in \mathbb{C}[x]$ have degree $N \ge 1$ and $N$ distinct roots, and let $m = \lceil N/2 \rceil$. Let $X$ be the affine curve $y^2 = h(x)$, glued to the affine curve $v^2 = k(u)$ with $k(u) = u^{2m} h(1/u)$ along $x \ne 0$, $u \ne 0$, by $u = 1/x$ and $v = y/x^m$. This is the construction of Section 1.7 for $x^5 - 1$.

::: proposition prop:brc-hyperelliptic-genus (Genus of $y^2 = h(x)$)
The surface $X$ is compact, the function $x$ is a branched covering $X \to \mathbb{P}^1$ of degree $2$ with $2m$ branch points, and $X$ has genus $m - 1$. So for $N = 2g + 1$ or $N = 2g + 2$ with $g \ge 2$, $X$ is hyperelliptic of genus $g$.
:::

::: proof
The polynomial $k$ has the roots $1/a$ for the roots $a \ne 0$ of $h$, and also the simple root $0$ when $N$ is odd. So $k$ has distinct roots, the second affine curve is smooth, and $X$ is a Riemann surface; it is compact as in Section 1.7. Over $x_0 \in \mathbb{C}$ there are two points if $h(x_0) \ne 0$. Over each root of $h$ there is one point with $e = 2$, by the computation of Section 2.1. If $N$ is even, $k(0)$ is the leading coefficient of $h$, so $u = 0$ gives two points $v = \pm \sqrt{k(0)}$ and no ramification. If $N$ is odd, $u = 0$ is a simple root of $k$, so there is one point over $\infty$, with $e = 2$. In both cases there are $2m$ ramification points with $e = 2$. Then @eq:brc-riemann-hurwitz gives $2g - 2 = 2(-2) + 2m$, so $g = m - 1$.
:::

The surface of $y^2 = x^5 - 1$ has genus $2$, and so has the surface of $y^2 = x^6 - 1$. The cases $N = 3$ and $N = 4$ give genus $1$; the cubic $y^2 = 4x^3 - g_2 x - g_3$ of @thm:ell-differential-equation is one of them. The surface can also be built by cutting. Cut two copies of $\mathbb{P}^1$ along $m$ disjoint arcs that join the $2m$ branch points in pairs. Then glue each edge of a cut in one copy to the opposite edge in the other copy, as in @fig:brc-hyperelliptic-cuts. Two spheres joined by $m$ tubes have genus $m - 1$. Each hyperelliptic surface is the surface of such an equation, but the proof needs the algebraic form of the existence theorem of Section 2.6, which Chapter 8 proves.

::: figure fig:brc-hyperelliptic-cuts {fig=g6-brc-hyperelliptic-cuts width=0.85}
Two copies of $\mathbb{P}^1$, each cut along three arcs that join the six branch points of $y^2 = x^5 - 1$ in pairs, one arc ending at $\infty$. The edges marked with the same letter are glued crosswise. The result is two spheres joined by three tubes, a surface of genus $2$.
:::

## Plane curves

For the Fermat curve $C_d$, Section 2.1 found $n = d$ and $d$ ramification points with $e = d$. So $2g - 2 = d(-2) + d(d - 1)$, and
$$ g(C_d) = \frac{(d - 1)(d - 2)}{2} . $$ {#eq:brc-plane-genus}
The cubic has genus $1$, and the quartic $x^4 + y^4 = z^4$ has genus $3$. The same value holds for each smooth plane curve.

::: proposition prop:brc-plane-curve-genus (Genus of a plane curve)
A smooth plane curve $C \subset \mathbb{P}^2$ of degree $d \ge 1$ has genus $(d - 1)(d - 2)/2$.
:::

::: proof
Let $F$ be the homogeneous polynomial of $C$. Choose a point $O \notin C$ and coordinates with $O = (0 : 1 : 0)$, so the coefficient $F(0, 1, 0)$ of $y^d$ is not $0$. The map $\pi(x : y : z) = (x : z)$ is defined on $C$, since $O \notin C$, and it is holomorphic as in Section 2.1.

*Local form.* In the chart $z = 1$, write $f(x, y) = F(x, y, 1)$, and let $p = (x_0, y_0)$ lie on $C$. Where $f_y(p) \ne 0$, $x$ is a chart and $e_p = 1$. Where $f_y(p) = 0$, smoothness gives $f_x(p) \ne 0$, so $y$ is a chart, and $x = x_0 + \varphi(y)$ with $e_p = \operatorname{ord}_{y_0} \varphi$. Differentiating $f(x_0 + \varphi(y), y) = 0$ gives
$$ f_y = -f_x \, \varphi'(y) \quad \text{on } C \text{ near } p . $$ {#eq:brc-polar}
So in both cases $f_y$, as a function on $C$, has a zero of order $e_p - 1$ at $p$. In particular $p$ is not a ramification point exactly when $y_0$ is a simple root of $f(x_0, t)$. The chart $x = 1$ gives the same with $z$ in place of $x$.

*Counting.* Since $\pi$ has finitely many branch points, we may change the coordinates $x, z$ so that $(1 : 0)$ is not a branch point. Then $F(1, t, 0)$, a polynomial of degree $d$ in $t$, has $d$ simple roots, so the fibre over $(1 : 0)$ has $d$ points and $\deg \pi = d$. At each of them $F_y \ne 0$, and $z$ is a chart with a simple zero. The function $G = F_y(x, y, z) / z^{d - 1}$ is meromorphic on $C$. It equals $f_y$ where $z \ne 0$, and it has a pole of order $d - 1$ at each of the $d$ points over $(1 : 0)$. So $G$ has $d(d - 1)$ poles, hence $d(d - 1)$ zeros by Section 2.2. Since all ramification points lie where $z \ne 0$, they give $\sum_p (e_p - 1) = d(d - 1)$. Now @eq:brc-riemann-hurwitz gives $2g - 2 = -2d + d(d - 1)$. @exr:brc-plane-curve asks for the details.
:::

The Klein quartic $x^3 y + y^3 z + z^3 x = 0$ of Section 1.7 has genus $3$. A smooth plane curve has genus $0$, $1$, $3$, $6$, $10$ and so on. The genus $2$ surface of $y^2 = x^5 - 1$ is not a smooth plane curve, and its closure in $\mathbb{P}^2$ is singular, as Chapter 1 noted.

::: check chk:brc-riemann-hurwitz
1. Check @eq:brc-riemann-hurwitz for $z \mapsto z^2 + 1/z^2$, with the ramification points of @chk:brc-degree.
2. Find the genus of the surface of $y^2 = x^7 - x$, and the number of its points over $\infty$.
3. Can a surface of genus $1$ have a branched covering of degree $3$ onto a surface of genus $2$?
:::
