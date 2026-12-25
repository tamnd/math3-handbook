---
title: Newton polygons
---

Let $K$ be a nonarchimedean valued field with the valuation $v$, and let
$$ g(x) = a_0 + a_1x + \dots + a_nx^n \in K[x] , \qquad a_0 \neq 0 , \quad a_n \neq 0 . $$ {#eq:lext-polynomial}
The sizes of the roots of $g(x)$ can be read from the sizes of its coefficients.

::: definition def:lext-newton-polygon (Newton polygon)
The **Newton polygon** of $g(x)$ is the lower border of the convex hull of the points $(i, v(a_i))$ with $a_i \neq 0$. It is the graph of the largest convex function $h$ on $[0, n]$ with $h(i) \leq v(a_i)$ for all $i$. Its *sides* are the maximal segments of the graph. A side has a *slope* and a *length*, which is the length of its projection to the horizontal axis.
:::

::: lean def:lext-newton-polygon
:::

The slopes increase from left to right, and the lengths have the sum $n$. The end points of the sides are called *vertices*. Each vertex is one of the points $(i, v(a_i))$.

::: theorem thm:lext-newton-polygon (Sides and roots) {lean="none: the proof needs the slopes of the Newton polygon, which Mathlib does not have"}
Let $L$ be an extension of $K$ in which $g(x)$ is a product of linear factors, with an absolute value that extends the one of $K$. If the Newton polygon of $g(x)$ has a side of slope $-m$ and length $l$, then exactly $l$ roots of $g(x)$ in $L$ have the valuation $m$, counted with multiplicity. All roots have a valuation of this kind.
:::

::: proof
Division by $a_n$ moves the polygon in the vertical direction, and we may suppose $a_n = 1$. Let $\alpha_1, \dots, \alpha_n$ be the roots with $v(\alpha_1) \leq \dots \leq v(\alpha_n)$, and put
$$ s_i = v(\alpha_1) + \dots + v(\alpha_i) , \qquad s_0 = 0 . $$
The coefficient $a_{n - i}$ is, up to the sign, the sum of all products of $i$ different roots. Each such product has a valuation of at least $s_i$, so $v(a_{n - i}) \geq s_i$. If $i = n$ or $v(\alpha_i) < v(\alpha_{i + 1})$, then exactly one product has the valuation $s_i$, and all others have a larger one. So then $v(a_{n - i}) = s_i$. This also holds for $i = 0$.

Let $h$ be the function on $[0, n]$ with $h(n - i) = s_i$ that is linear between the integers. Its slope between $n - i$ and $n - i + 1$ is $-v(\alpha_i)$. These slopes increase from left to right, so $h$ is convex. All points $(i, v(a_i))$ lie on or above the graph of $h$, and they lie on it at the ends and at each point where the slope changes. So the graph of $h$ is the Newton polygon. The number of $i$ with $v(\alpha_i) = m$ is the length of the side of slope $-m$.
:::

The theorem does not need a complete field. If $K$ is complete, the polygon also tells how $g(x)$ factors over $K$.

::: corollary cor:lext-slopes (One factor for each slope) {lean="none: the proof needs the theorem on sides and roots, which this library has not stated yet"}
Let $K$ be complete, and let the polygon of $g(x)$ have the sides with the slopes $-m_1, \dots, -m_r$ and the lengths $l_1, \dots, l_r$. Then $g = a_n g_1 \cdots g_r$ with monic polynomials $g_j \in K[x]$ of degree $l_j$, and all roots of $g_j(x)$ have the valuation $m_j$. In particular, the polygon of an irreducible polynomial has only one side.
:::

::: proof
Factor $g(x)$ over $K$ in irreducible polynomials. The roots of one irreducible factor are conjugate, so they have the same valuation (@cor:lext-conjugates). Let $g_j(x)$ be the product of the monic irreducible factors whose roots have the valuation $m_j$, with their multiplicities. Its degree is $l_j$ by the theorem.
:::

::: example ex:lext-polygon-cubic (Roots of two sizes)
Let $g(x) = x^3 + 2x^2 + 2x + 8$ over $\mathbb{Q}_2$. The points are $(0, 3)$, $(1, 1)$, $(2, 1)$ and $(3, 0)$. In @fig:lext-newton-polygon the polygon has the vertices $(0, 3)$, $(1, 1)$ and $(3, 0)$, and the point $(2, 1)$ is above it. So one root has the valuation $2$, and two roots have the valuation $\frac12$. By the corollary the first root lies in $\mathbb{Q}_2$. The other two are the roots of a quadratic polynomial over $\mathbb{Q}_2$. It is irreducible, since no element of $\mathbb{Q}_2$ has the valuation $\frac12$, and it gives an extension with $e = 2$.
:::

::: figure fig:lext-newton-polygon {fig=t5-lext-newton-polygon width=0.75}
The Newton polygon of $x^3 + 2x^2 + 2x + 8$ over $\mathbb{Q}_2$. The side of slope $-2$ has length $1$, for one root of valuation $2$. The side of slope $-\frac12$ has length $2$, for two roots of valuation $\frac12$. The point $(2, 1)$ is above the polygon.
:::

::: pitfall pit:lext-one-side (One side does not mean irreducible)
The polygon of $x^2 - 1$ over $\mathbb{Q}_p$ has one side of slope $0$, and the polynomial is reducible. The polygon sees only the valuations of the roots. The next proposition looks at their residue classes too.
:::

::: corollary cor:lext-product (The polygon of a product) {lean="none: the statement uses the sides of a Newton polygon, which Mathlib does not have"}
Let $g, h \in K[x]$ with $g(0)h(0) \neq 0$. The sides of the Newton polygon of $g(x)h(x)$ are the sides of the two polygons, in the order of their slopes. Two sides of the same slope are joined to one side.
:::

::: proof
The absolute value of $K$ extends to a field $L$ in which $g(x)h(x)$ is a product of linear factors: take the algebraic closure of the completion of $K$ (@cor:lext-conjugates). The roots of $g(x)h(x)$ are the roots of $g(x)$ and those of $h(x)$. By the theorem, the length of the side of slope $-m$ is the number of roots of valuation $m$, and these numbers add up.
:::

This is the theorem of Dumas [@dumas1906]. It holds over a field $K$ that is not complete, so also over $\mathbb{Q}$ with a prime $p$. It says that a factorization of a polynomial cuts its polygon in parts. Each part has end points with integer coordinates. So a side without points with integer coordinates between its ends cannot be cut, and its length is the least degree of a factor that uses it. We can use more than one prime.

::: example ex:lext-two-primes (Two primes together)
We show that $g(x) = x^5 + 6x^2 + 12x + 36$ is irreducible over $\mathbb{Q}$.

- For $p = 2$ the points are $(0, 2)$, $(1, 2)$, $(2, 1)$, $(5, 0)$. The polygon has sides of slope $-\frac12$ and length $2$, and of slope $-\frac13$ and length $3$. Neither side can be cut. So each factor of $g(x)$ over $\mathbb{Q}$ has the degree $2$, $3$ or $5$.
- For $p = 3$ the points are $(0, 2)$, $(1, 1)$, $(2, 1)$, $(5, 0)$. The polygon has sides of slope $-1$ and length $1$, and of slope $-\frac14$ and length $4$. So each factor over $\mathbb{Q}$ has the degree $1$, $4$ or $5$.

Only the degree $5$ is possible for both primes at once. Over $\mathbb{Q}_2$ and over $\mathbb{Q}_3$ the polynomial is reducible, by @cor:lext-slopes. So neither prime decides without the other.
:::

## The residual polynomial

Let the valuation of $K$ be discrete with $v = v_K$, and let $S$ be a side of slope $-m$ with the left end $(i_0, v(a_{i_0}))$ and length $l$. We write $m = \frac he$ in lowest terms with $e \geq 1$. The points of $S$ with an integer first coordinate $i_0 + i$ and an integer height are those with $e \mid i$, so $e \mid l$. The *residual polynomial* of $S$ is
$$ r(y) = \sum_{j = 0}^{l/e} \overline{\pi^{jh - v(a_{i_0})}a_{i_0 + je}} \; y^j \in k[y] . $$ {#eq:lext-residual}
The class of $\pi^{jh - v(a_{i_0})}a_{i_0 + je}$ is not $0$ exactly when the point of $a_{i_0 + je}$ lies on $S$. So $r(y)$ has degree $l/e$, and $r(0) \neq 0$.

::: proposition prop:lext-residual (Roots on one side) {lean="none: the statement uses the sides of a Newton polygon, which Mathlib does not have"}
Let $K$ be complete with a discrete valuation, and let $\alpha_1, \dots, \alpha_l$ be the roots of $g(x)$ of valuation $m = \frac he$. Let $\beta_i \in \bar k$ be the class of $\alpha_i^e/\pi^h$ in the residue field of $\bar K$.

1. We have $\prod_{i = 1}^{l}(y - \beta_i) = c\,r(y)^e$ with a constant $c \in k^\times$.
2. Let $r_1(y)$ be an irreducible factor of $r(y)$ of degree $d$ that divides $r(y)$ only once. Then the $ed$ roots $\alpha_i$ for which $\beta_i$ is a root of $r_1(y)$ are the roots of one irreducible factor of $g(x)$ over $K$. This factor gives an extension of $K$ with the ramification index $e$ and the residue degree $d$.
:::

::: proof
1. Let $\rho \in \bar K$ with $\rho^e = \pi^h$, so $v(\rho) = m$. The coefficient of $z^{i_0 + i}$ in $g(\rho z)$ is $a_{i_0 + i}\rho^{i_0 + i}$. Its valuation is $v(a_{i_0 + i}) + (i_0 + i)m$. This is at least $M = v(a_{i_0}) + i_0m$, with equality exactly for the points on $S$. So we divide $g(\rho z)$ by $a_{i_0}\rho^{i_0}$ and reduce, and we get
$$ z^{i_0} \cdot c_1 \cdot r(z^e) , \qquad c_1 \in k^\times , $$
because $\rho^{je} = \pi^{jh}$. The roots of this polynomial that are not $0$ are the classes of $\alpha_1/\rho, \dots, \alpha_l/\rho$, with multiplicities. Indeed, $g(\rho z)$ is a constant times a product with one factor for each root $\alpha$ of $g(x)$. We take the factor $z - \alpha/\rho$ if $v(\alpha) \geq m$, and $1 - z\rho/\alpha$ if $v(\alpha) < m$. For $v(\alpha) > m$ the factor reduces to $z$, and for $v(\alpha) < m$ it reduces to $1$. The $e$-th power of the class of $\alpha_i/\rho$ is $\beta_i$. If $r(y) = c_2\prod_j(y - \gamma_j)$, then $r(z^e) = c_2\prod_j(z^e - \gamma_j)$. For each $j$ the $e$ roots of $z^e - \gamma_j$ have the $e$-th power $\gamma_j$. So each $\gamma_j$ occurs $e$ times among the $\beta_i$.
2. By part 1 there are $ed$ such roots, counted with multiplicity. An automorphism of $\bar K$ over $K$ keeps the valuation of a root $\alpha_i$, and it changes the class $\beta_i$ by an automorphism over $k$. So if one root of an irreducible factor of $g(x)$ belongs to $r_1(y)$, then all its roots do. Let $\alpha$ be one of the $ed$ roots, and $E = K(\alpha)$. The value group of $E$ contains $\frac he$ with $\gcd(h, e) = 1$, so $e$ divides $e(E/K)$. The residue field of $E$ contains a root of $r_1(y)$, so $d$ divides $f(E/K)$. Hence $[E : K] \geq ed$. The minimal polynomial of $\alpha$ has at most the $ed$ roots of our set, so $[E : K] = ed$, $e(E/K) = e$ and $f(E/K) = d$.
:::

If $e = 1$ and $h = 0$, part 2 is Hensel's lemma for a simple factor of $\bar g(x)$. The residual polynomial extends it to the other sides. Ore used these polynomials in 1928 to find the primes over $p$ in a number field [@ore1928].

::: example ex:lext-three-slopes (Three slopes)
Let $g(x) = x^5 + x^4 + x^3 + 2x + 16$ over $\mathbb{Q}_2$. @fig:lext-slopes shows the polygon with the vertices $(0, 4)$, $(1, 1)$, $(3, 0)$, $(5, 0)$. The residual polynomials are $1 + y$, $1 + y$ and $1 + y + y^2$, and all three are irreducible over $\mathbb{F}_2$. So $g = g_1g_2g_3$ with irreducible factors.

- The factor $g_1(x)$ has degree $1$ and a root of valuation $3$ in $\mathbb{Q}_2$.
- The factor $g_2(x)$ has degree $2$ and gives a field with $e = 2$ and $f = 1$.
- The factor $g_3(x)$ has degree $2$ and gives a field with $e = 1$ and $f = 2$.
:::

::: figure fig:lext-slopes {fig=t5-lext-slopes width=0.95}
The Newton polygon of $x^5 + x^4 + x^3 + 2x + 16$ over $\mathbb{Q}_2$. The three sides have the slopes $-3$, $-\frac12$ and $0$ and the lengths $1$, $2$ and $2$. Each side belongs to one irreducible factor over $\mathbb{Q}_2$, and the table gives $e$ and $f$ of its field.
:::

The polygon is quick to compute, because the points come in the order of their first coordinates.

::: algorithm alg:lext-newton-polygon (Newton polygon)
Input: a polynomial $g \in \mathbb{Z}[x]$ with $g(0) \neq 0$, and a prime $p$. Output: the sides of the Newton polygon of $g(x)$ over $\mathbb{Q}_p$, from left to right.

1. Take the points $(i, v_p(a_i))$ with $a_i \neq 0$ from left to right, and keep a list of points, the vertices of the polygon of the points seen so far.
2. For a new point $c$, let $a$, $b$ be the last two points of the list. While $b$ is not below the segment from $a$ to $c$, remove $b$ from the list. Then append $c$.
3. Two points that follow each other in the list are the ends of a side.

```go file=examples/T5/newton/newton.go region=polygon
// Polygon returns the sides of the Newton polygon of g over Q_p, from left to
// right. The coefficient of x^i is g[i], and the first and the last are not 0.
func Polygon(g []*big.Int, p int64) []Side {
    type point struct{ i, v int }
    var hull []point
    for i, a := range g {
        if a.Sign() == 0 {
            continue
        }
        c := point{i, Valuation(a, p)}
        for len(hull) >= 2 {
            a, b := hull[len(hull)-2], hull[len(hull)-1]
            if (b.v-a.v)*(c.i-a.i) < (c.v-a.v)*(b.i-a.i) {
                break // b is below the segment from a to c
            }
            hull = hull[:len(hull)-1]
        }
        hull = append(hull, c)
    }
    var sides []Side
    for j := 1; j < len(hull); j++ {
        a, b := hull[j-1], hull[j]
        d := gcd(a.v-b.v, b.i-a.i)
        sides = append(sides, Side{a.i, a.v, b.i - a.i, (a.v - b.v) / d, (b.i - a.i) / d})
    }
    return sides
}
```
:::

Each point enters the list once and leaves it at most once. So the algorithm does at most $2(n + 1)$ comparisons after the valuations are known. The test in step 2 compares two slopes, and it uses only integers.

::: check chk:lext-newton-polygon
1. Find the valuations of the roots of $x^4 + 2x^3 + 4x + 4$ over $\mathbb{Q}_2$.
2. Let $g(x) = x^n + \dots + a_0$ have coefficients in $\mathcal{O}_K$, with a discrete valuation $v = v_K$ and $v(a_0) = 1$. The polygon has only one side of slope $-\frac1n$ in one case. In which case?
3. Find the residual polynomial of $x^2 - 5$ over $\mathbb{Q}_2$ for its only side. What does @prop:lext-residual say, and what does it say after the substitution $x = 2z + 1$?
:::
