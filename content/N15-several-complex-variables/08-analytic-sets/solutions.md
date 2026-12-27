---
title: Solutions
---

## Check yourself

::: answer chk:aset-opening
1. All $m \ge 0$ except $m = 1$. An even power is $t^{2i} = z^i$, and an odd power from $t^3$ on is $t^{2i + 3} = z^iw$. For $m = 1$ see @eq:aset-cusp-pullback. For $t^7$ take $g = z^2w$.
2. Yes. The series $\sin t - t = -\frac{t^3}{6} + \frac{t^5}{120} - \cdots$ has only odd powers, from $t^3$ on. So $g = w \sum_{j \ge 1} \frac{(-1)^j}{(2j + 1)!} \, z^{j - 1}$ is a solution.
:::

::: answer chk:aset-definition
1. Let $a = (a_1, a_2)$ with $a_1 \ne 0$. A small ball around $a$ contains at most one point of $A$. There $A$ is given by $1 = 0$, or by $z - \frac1m = w = 0$. The set $A \cup \{0\}$ is not analytic. Let $f$ be one of its equations near $0$. Then $f(z, 0)$ has the zeros $\frac1m$, so it is $0$ for all $z$ near $0$. So the common zeros contain a piece of the $z$-axis, but $A \cup \{0\}$ does not.
2. The components are $w = 0$ and $z^2 = w^3$. The second one is a cusp, and it is irreducible as in @ex:aset-germs. The regular one is $w = 0$.
:::

::: answer chk:aset-hypersurface
1. The factors are $z$ and $w$, so the ideal is $(zw)$. All points of the cross except $0$ are regular.
2. We have $F' = \begin{pmatrix} 1 & 0 \\ w & z \end{pmatrix}$ with the determinant $z$. For $z = 0$ the rank is 1. By Step 1 it would be $0$ or $2$. There is no contradiction, since $F$ is not injective: $F(0, w) = 0$ for all $w$.
:::

::: answer chk:aset-parametrization
1. $W = x^2 - y^2z$, so $k = 2$ and $\delta = 4y^2z$. There is only one point over $(y, z)$ if $yz = 0$.
2. For $z \ne 0$ there are two roots $w$ of $z^3$, so two sheets. For $w \ne 0$ there are three roots $z$ of $w^2$, so three sheets.
:::

::: answer chk:aset-nullstellensatz
1. $\mathcal{V}(I)$ is the line $z = 0$, and $\sqrt{I} = (z)$. There is no such $N$: each element of $I$ is a multiple of $z$, and $w^N$ is not.
2. $N = 1$. By @thm:aset-hypersurface the ideal of the zeros is $(p)$, so $f$ is a multiple of $p$.
:::

::: answer chk:aset-dimension
1. $A \cap B$ is the line $z = w = 0$, of dimension 1. Both $A$ and $B$ have the dimension 2 at $0$, and $2 + 2 - 3 = 1$. So the bound is reached.
2. A curve is not possible: by part 2 of @cor:aset-cut the dimension at each common zero is at least $4 - 2 = 2$. A plane is possible with three functions, for example $z_1$, $z_2$ and $z_1 + z_2$. The corollary is only a lower bound.
:::

::: answer chk:aset-global
1. $z^3 - zw^2 = z(z - w)(z + w)$. In $\mathbb{C}^2$ there are the three lines $z = 0$, $z = w$ and $z = -w$. For $z \ne 0$ the first one is empty. The other two without $0$ are connected submanifolds, and they do not meet, so there are two components.
2. $K$ is compact and infinite, so @prop:aset-compact excludes it. Directly: an equation $f$ of $K$ near a point $a \in K$ has zeros that converge to $a$, so $f = 0$ near $a$. Then $K$ would contain a disc.
:::

::: answer chk:aset-chow
1. The coordinates in $z'$ have no common zero on the cone. On the cone $z_0 = z_2 = 0$ gives $s = t = 0$, so $z' = (z_0, z_2)$ is possible. The pair $(z_0, z_1)$ vanishes for $s = 0$, and $(z_1, z_2)$ for $t = 0$. With $\ell = z_1$ we have $z_1^3 = s^3t^6 = z_0z_2^2$. So $H = t^3 - z_0z_2^2$, and $V$ is the set $z_1^3 = z_0z_2^2$.
2. The set is not closed. For $z \to \infty$ the points $[1 : z : \frac1z] = [\frac1z : 1 : \frac{1}{z^2}]$ go to $[0 : 1 : 0]$, and for $z \to 0$ they go to $[0 : 0 : 1]$. These two points are missing.
:::

::: answer chk:aset-remmert
1. Yes. Take $p = 0$ in @thm:aset-remmert-stein: $\dim B = 0$, and $\dim_x A = 1 > 0$ for all $x \in A$.
2. $A = \{\frac1m : m = 1, 2, \dots\}$ is analytic in $\mathbb{C} \setminus \{0\}$, but $\bar A = A \cup \{0\}$ is not analytic in $\mathbb{C}$. Here $B = \{0\}$ and $A$ have the same dimension $0$, so there is no $p$ with $0 \le p$ and $0 > p$.
:::

## Exercises

::: solution exr:aset-regular-points
Let $f$ be the difference of the two sides. A point with $f = 0$ and $f' \ne 0$ is regular (@prop:hsev-equations). Let $S$ be the set $f = 0$, $f' = 0$. If the germ of $f$ at $a \in S$ has no multiple factor, then $a$ is singular by @thm:aset-hypersurface. If $p^2$ divides $f$ near $a$ with $p(a) = 0$, then $f'$ vanishes on $\{p = 0\}$, and $S$ has the dimension $n - 1$ at $a$. In the five examples $S$ is smaller. So $S$ is the set of singular points.

1. $f' = (2z, 2w)$ is $0$ only at $0$, and $0 \notin A$. There are no singular points.
2. $f' = (2zw - w^2, z^2 - 2zw)$. On each of the three lines this is $0$ only at $0$. So $0$ is the singular point.
3. $f' = (2z, -5w^4)$. The singular point is $0$.
4. $f' = (yz, xz, xy)$ is $0$ if two of the coordinates are $0$. The singular points are those of the three axes, and $1 < 2$.
5. $f' = (y, x, -3z^2)$. The singular point is $0$.
:::

::: solution exr:aset-dimension-point
$A$ is the union of $H = \{z = 0\}$, of dimension 3, and $L = \{w = v = 0\}$, of dimension 2. Both are linear spaces, so they are irreducible, and none contains the other. For $x \in H$ the dimension is 3, also for the points in $L$. For the points of $L$ with $z \ne 0$ it is 2. The two sets meet in the $u$-axis $z = w = v = 0$. There the germ has two components, so it is singular. All other points are regular. Two equations in $\mathbb{C}^4$ leave the dimension 2 at least, and the bound is reached at the points of $L$ with $z \ne 0$.
:::

::: solution exr:aset-three-lines
$z^2w - w^3 = w(z - w)(z + w)$. So $A$ is the union of the lines $w = 0$, $w = z$ and $w = -z$. The regular points are those different from $0$. They form three connected parts, the lines without $0$. By @thm:aset-global-components the closures are the components, so $A$ has three. The germ at $0$ has the same three components. The germ at $(1, 1)$ is the line $w = z$, and it is irreducible. In $\mathbb{C}^2 \setminus \{0\}$ the components are the three lines without $0$.
:::

::: solution exr:aset-conjugate
No. Let $f = \sum f_{jk}z^jw^k$ vanish on the set near $0$. For $z = re^{i\theta}$ we get
$$ 0 = f(z, \bar z) = \sum_m r^m \sum_{j + k = m} f_{jk} e^{i(j - k)\theta} \text{ for small } r \text{ and all } \theta . $$
So for each $m$ the inner sum is $0$ for all $\theta$. The numbers $j - k = 2j - m$ are different for the terms with $j + k = m$, so all $f_{jk}$ are $0$. Only $f = 0$ vanishes on the set near $0$. If the set were analytic, it would contain a neighborhood of $0$, and it does not.
:::

::: solution exr:aset-axis-ideal
By @eq:aset-regular-ideal $\mathcal{I}(Z_0) = (w, v)$. The first ideal is equal to it, since $w = (w + zv) - z \cdot v$. The second one has the zero set $w = 0$, $zv = 0$. This is the union of the $z$-axis and the $v$-axis, so it is not $Z_0$. The third one has the zero set $Z_0$, but it does not contain $w$. Its radical is $(w, v)$.
:::

::: solution exr:aset-intersection
1. Near a point let $A_1$ be given by the $f_i$ and $A_2$ by the $g_j$. The products $f_ig_j$ give $A_1 \cup A_2$, and induction gives all finite unions. The set $\{\frac1m : m \ge 1\} \cup \{0\}$ in $\mathbb{C}$ is closed, and it is a union of points. It is not analytic, since a function with these zeros is $0$ near $0$.

2. Let $a \in \Omega$. For a finite set $F \subseteq J$ let $A_F = \bigcap_{j \in F} A_j$. It is analytic. The ring $\mathcal{O}_{n, a}$ is Noetherian, so the family of the ideals $\mathcal{I}((A_F)_a)$ has a maximal element. Let it belong to $F$, and put $B = A_F$. For each $j \in J$ the germ of $B \cap A_j$ at $a$ has the same ideal as $B_a$, so $B_a \subseteq (A_j)_a$.

   If $a \notin B$, then the intersection of all $A_j$ is empty near $a$. Let $a \in B$, and let $B^1, \dots, B^s$ be the components of $B_a$ with polydiscs $P_i$ around $a$ as in @thm:aset-parametrization. Let $V \subseteq \bigcap_i P_i$ be a neighborhood of $a$ in which $B$ is the union of the $B^i$. We show $B \cap V \subseteq A_j$ for all $j \in J$. In some neighborhood $U$ of $a$ the set $B^i$ is in $A_j$. By density $U$ contains an open part of the connected submanifold $B^i_\delta$. By @lem:aset-identity $B^i_\delta \subseteq A_j$. The set $A_j$ is closed, so $B^i \cap P_i \subseteq A_j$. Hence $\bigcap_j A_j \cap V = B \cap V$. The neighborhood $V$ does not depend on $j$.
:::

::: solution exr:aset-nonseparation
By @lem:aset-identity with $M = \Omega$ the set $A$ contains no ball. So $\Omega \setminus A$ is dense. Suppose $\Omega \setminus A = U_1 \cup U_2$ with disjoint, open, non-empty sets. Their closures in $\Omega$ cover $\Omega$, and $\Omega$ is connected. So there is a point $a$ in both closures. Let $Q$ be a polydisc around $a$ in which $A$ is given by equations, and let $g \ne 0$ be one of them. By @cor:hart-connected the set $Q \setminus \{g = 0\}$ is connected. It is in $U_1 \cup U_2$, so it is in one of them, say in $U_1$. It is dense in $Q$, so it meets the non-empty open set $U_2 \cap Q$. This is a contradiction.

The matrices with $\det = 0$ form an analytic set in the domain $\mathbb{C}^{m^2}$, and it is not all of it. So $GL_m(\mathbb{C})$ is connected.
:::

::: solution exr:aset-two-generators
1. Let $f \in \mathfrak{p}$ have the linear part $\alpha z_1 + \beta z_2 + \gamma z_3$. Then $0 = f(t^3, t^4, t^5) = \alpha t^3 + \beta t^4 + \gamma t^5 + \cdots$, where the other terms have degree at least 6. So the linear part is $0$, and each element of $\mathfrak{p}$ has order at least 2. Suppose $\mathfrak{p} = (g_1, g_2)$. The part of degree 2 of $a_1g_1 + a_2g_2$ is $a_1(0)$ times that of $g_1$ plus $a_2(0)$ times that of $g_2$. So the parts of degree 2 of the elements of $\mathfrak{p}$ form a space of dimension at most 2. But @eq:aset-space-curve gives $z_2^2 - z_1z_3$, $z_2z_3$ and $z_3^2$, and they are linearly independent.

2. On the curve $h$ is $t^{15} - 2t^{15} + t^{15} = 0$. Conversely let $z_2^2 = z_1z_3$ and $h(z) = 0$. Choose $a$ with $a^2 = z_1$ and $b$ with $b^2 = z_3$. Then $z_2 = \pm ab$, and with the right sign of $b$ we have $z = (a^2, ab, b^2)$. Now
$$ h(z) = b^6 - 2a^5b^3 + a^{10} = (b^3 - a^5)^2 . $$
So $b^3 = a^5$. If $a = 0$, then $z = 0$. If $a \ne 0$, let $t = b/a$. Then $t^3 = a^5/a^3 = z_1$, $t^4 = t \cdot a^2 = ab = z_2$ and $t^5 = t \cdot ab = b^2 = z_3$. So two functions are enough for the set, and the ideal needs three.
:::

::: solution exr:aset-polynomial-map
1. By @thm:aset-injective $d = \det F'$ has no zeros in $\mathbb{C}^2$. It is a polynomial. Suppose that it is not constant. If $z$ occurs in it, write $d = \sum_{i \le m} d_i(w)z^i$ with $m \ge 1$ and $d_m \ne 0$, and fix $w$ with $d_m(w) \ne 0$. The polynomial $d(\cdot, w)$ has degree $m \ge 1$, so it has a zero. If only $w$ occurs, $d$ has a zero too. This is a contradiction.
2. $F(z, w) = (z, we^z)$ has the inverse $(z, we^{-z})$, and $\det F' = e^z$.
3. $F(z, w) = (e^z, w)$ has the determinant $e^z$, and $F(z + 2\pi i, w) = F(z, w)$.
:::

::: solution exr:aset-plane-curves
Part 1 is the case $n = 2$ of part 2, since $1 + 1 \ge 2$. For part 2 let $\dim V = d$ and $\dim W = e$ with $d + e \ge n$. Both sets are not empty. Where $z_i \ne 0$, the functions $z_i$ and $z_j/z_i$ are coordinates on $\mathbb{C}^{n + 1}$, and in them $C(V)$ is a product of $\mathbb{C}^*$ and a part of $V$. So $C(V)$ has the dimension $d + 1$ at some point $z$, and at all points $\lambda z$. By @thm:aset-chow homogeneous polynomials define $V$. They define an analytic set $\hat V = C(V) \cup \{0\}$ in $\mathbb{C}^{n + 1}$. The points $\lambda z$ go to $0$ for $\lambda \to 0$, so $\dim_0 \hat V \ge d + 1$ by @cor:aset-dimension. In the same way $\dim_0 \hat W \ge e + 1$. By @cor:aset-cut
$$ \dim_0(\hat V \cap \hat W) \ge (d + 1) + (e + 1) - (n + 1) \ge 1 . $$
So $\hat V \cap \hat W$ contains a point $z \ne 0$, and $[z] \in V \cap W$. In $\mathbb{C}^n$ this is false for $n \ge 2$, for example for the lines $w = 0$ and $w = 1$ in $\mathbb{C}^2$.
:::

::: solution exr:aset-balls
A proper map has finite fibers here, by @prop:aset-compact. So $F$ is a finite map, and by @thm:aset-finite $F(B_n)$ is an analytic set in $B_m$ of dimension $n$ at each of its points. Hence $n \le m$. Let $n = m$. By part 4 of @cor:aset-dimension $F(B_n)$ is a neighborhood of each of its points, so it is open. An analytic set is closed. The ball is connected, so $F(B_n) = B_n$.

The map $z \mapsto (z, 0)$ from $B_n$ to $B_{n + 1}$ is proper and not onto. The map $z \mapsto z^2$ from $B_1$ to $B_1$ is proper and not injective.
:::

::: solution exr:aset-milnor
1. Let $A$ be the set of the common zeros of the $\partial_jf$ near $0$. Then $0 \in A$. Let $A^1, \dots, A^s$ be the components of $A_0$, with polydiscs $P_i$ as in @thm:aset-parametrization. On the connected submanifold $A^i_\delta$ the derivative of $f$ is $0$, so $f$ is constant there. It is dense in $A^i \cap P_i$, and $0 \in A^i$, so $f = f(0) = 0$ on $A^i \cap P_i$. So all points of $A^i$ near $0$ are common zeros of $f$ and the $\partial_jf$. By the hypothesis $A^i = \{0\}$. Hence $\mathcal{V}(J) = \{0\}$, and part 3 of @cor:aset-primes gives the claim.

2. For $z^2 + w^3$ we have $J = (z, w^2)$, with the basis $1, w$ of $\mathcal{O}_2/J$ and the dimension 2. For $z^3 + w^4$ we have $J = (z^2, w^3)$. The monomials $z^iw^j$ with $i < 2$ and $j < 3$ are a basis, so the dimension is 6. For the umbrella $J = (x, yz, y^2)$. The common zeros form the $z$-axis, so the dimension is infinite by part 3 of @cor:aset-primes.
:::

::: solution exr:aset-weakly-holomorphic
1. By @sec:aset-opening $F : \mathbb{C} \to A$ is a homeomorphism, and near $t \ne 0$ it is a holomorphic parametrization of $A \setminus \{0\}$. So $h$ is continuous on $\mathbb{C}$ and holomorphic for $t \ne 0$. By @thm:laur-riemann-removable it is entire. Conversely, for an entire $h$ the function $g = h \circ F^{-1}$ has the properties, and it is the only one with $g \circ F = h$.
2. If $g$ is the restriction of a holomorphic function, then $h$ has no term of degree 1 by @eq:aset-cusp-pullback, so $h'(0) = 0$. Conversely let $h = \sum c_mt^m$ with $c_1 = 0$. The series $u(z) = \sum_{i \ge 0} c_{2i}z^i$ and $v(z) = \sum_{i \ge 0} c_{2i + 3}z^i$ converge for all $z$. The function $u(z) + wv(z)$ has the values $h(t)$ at $(t^2, t^3)$, so it is an extension of $g$.
3. Here $h(t) = t$ and $g^2 = z$ on $A$. So $g$ is a zero of $X^2 - z$. It is integral over $\mathcal{O}_1$, but it is not in the ring $\mathcal{O}_2/\mathcal{I}(A_0)$.
:::

::: solution exr:aset-sheets-program
*Part 1.* Choose linear coordinates $(x, y)$ of $\mathbb{C}^2$ such that $(u, v)$ is the point $x = 0$, $y = 1$. Then the projection is $(x, y) \mapsto x$. Let $k$ be the order of $s \mapsto f(su, sv)$. The germ $f$ is regular of order $k$ in $y$. By @thm:wprp-preparation its zeros are those of a Weierstrass polynomial of degree $k$ in $y$. It has no multiple factor, so its discriminant is not identically $0$ by @prop:wprp-discriminant. The zeros of the discriminant are isolated in the $x$-line. So over each small $x \ne 0$ there are exactly $k$ points near $0$.

*Part 2.* The program adds the terms of the same degree:

```go file=examples/N15/analytic-sets/curve.go region=sheets
// Sheets returns the number of sheets near 0 of the curve f = 0 in C^2 over a
// line, for the projection along the direction (u, v). It is the order of
// f(su, sv) at s = 0. The result is 0 if the direction lies in the curve.
func Sheets(f []Term, u, v int64) int {
    sum := map[int]*big.Int{}
    top := 0
    for _, t := range f {
        d := t.I + t.J
        top = max(top, d)
        if sum[d] == nil {
            sum[d] = new(big.Int)
        }
        x := new(big.Int).Exp(big.NewInt(u), big.NewInt(int64(t.I)), nil)
        y := new(big.Int).Exp(big.NewInt(v), big.NewInt(int64(t.J)), nil)
        x.Mul(x, y).Mul(x, big.NewInt(t.C))
        sum[d].Add(sum[d], x)
    }
    for d := 1; d <= top; d++ {
        if sum[d] != nil && sum[d].Sign() != 0 {
            return d
        }
    }
    return 0
}
```

For $w^2 = z^3$ it finds 2, 3 and 2 sheets. For $w^2 = z^2 + z^3$ it finds 2, 2 and 3. In the last case $f(s, s) = s^2 - s^2 - s^3$.

*Part 3.* Let $m$ be the order of $f$ and $f_m$ its part of degree $m$. Then $f(su, sv) = s^mf_m(u, v) + \cdots$. So the number is $m$, except for the directions with $f_m(u, v) = 0$. For the cusp $f_2 = w^2$, and the exception is $(1, 0)$. For the second curve $f_2 = w^2 - z^2$, and the exceptions are $(1, 1)$ and $(1, -1)$. These are the directions of the tangent lines at $0$.
:::

::: solution exr:aset-meromorphic
*Step 1.* Let $a \in \mathbb{P}^n$ and $a \in U_i$. The ring of germs is factorial, so near $a$ we may divide $p_i$ and $q_i$ by a common factor. We get $p$ and $q$ whose germs at $a$ have no common factor except units. By @prop:wprp-coprime this holds at all points $c$ near $a$. If $q(c) \ne 0$, then the function is holomorphic near $c$. Let $q(c) = 0$. If the function were equal to a holomorphic $h$ near $c$, then $p = hq$, and $q$ would be a common factor at $c$ that is not a unit. So near $a$ the set $P$ is $\{q = 0\}$. Hence $P$ is an analytic set in $\mathbb{P}^n$, and it contains no non-empty open set.

*Step 2.* For $P = \emptyset$ let $Q = 1$. Else @thm:aset-chow gives a homogeneous polynomial $Q \ne 0$ that vanishes on $P$. Let $h$ be the function on $\mathbb{C}^{n + 1} \setminus \{0\}$ outside of the cone of $P$ with $h(z) = p_i([z])/q_i([z])$. Near a point $b \ne 0$ we have $h(z) = p([z])/q([z])$ with $p$ and $q$ as in Step 1 for $a = [b]$. The polynomial $Q$ vanishes where $q([z]) = 0$. So $Q^N$ is a multiple of $q([z])$ near $b$ for some $N$: if $q(a) \ne 0$, take $N = 0$, and else use part 2 of @cor:aset-primes. So $Q^Nh$ is holomorphic near $b$. The sphere $|b| = 1$ is compact, so one $N$ serves for all its points. Since $h(\lambda z) = h(z)$, the function $g = Q^Nh$ is holomorphic on $\mathbb{C}^{n + 1} \setminus \{0\}$, and $g(\lambda z) = \lambda^mg(z)$ with $m = N \deg Q$.

*The end.* For $n = 0$ there is nothing to show. For $n \ge 1$ the point $0$ has the dimension $0 \le (n + 1) - 2$. By part 2 of @thm:aset-riemann $g$ extends to $\mathbb{C}^{n + 1}$. As in Step 4 of the proof of @thm:aset-chow, $g$ is a homogeneous polynomial of degree $m$ or $0$. So the function is $g/Q^N$.
:::

::: solution exr:aset-rank
1. The rank of $B$ is at most $r$ exactly if all minors with $r + 1$ rows are $0$. So $M_r$ is analytic. Let $B$ have rank $r$. We change the order of the rows and columns such that the block $a$ of the first $r$ rows and columns is invertible at $B$. It is invertible near $B$ too. There
$$ \begin{pmatrix} 1 & 0 \\ -ca^{-1} & 1 \end{pmatrix} \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} a & b \\ 0 & d - ca^{-1}b \end{pmatrix} , $$
so the rank is $r$ exactly if $d = ca^{-1}b$. Hence $M_r$ is near $B$ the graph of a holomorphic function of $(a, b, c)$. Its dimension is $pq - (p - r)(q - r) = r(p + q - r)$. Let $E_r$ be the matrix with $r$ entries $1$ at the start of the diagonal and $0$ else. The matrices of rank $r$ are $gE_rh$ with $g \in GL_p(\mathbb{C})$ and $h \in GL_q(\mathbb{C})$. By @exr:aset-nonseparation they are a continuous image of a connected set.

2. Let $B = gE_sh$ with $s < r$. For small $\varepsilon \ne 0$ the matrix $g(E_s + \varepsilon(E_r - E_s))h$ has rank $r$. So $M_r \setminus M_{r - 1}$ is dense in $M_r$. It is open in $M_r$, so it is a subset of $\operatorname{Reg} M_r$. It is connected and dense in $\operatorname{Reg} M_r$, so $\operatorname{Reg} M_r$ is connected. By @thm:aset-global-components $M_r$ is irreducible, of the dimension of part 1.

3. By part 1 the points outside $M_{r - 1}$ are regular. Let $B \in M_{r - 1}$, and suppose that $M_r$ is near $B$ a submanifold, with the equations $g_1 = \dots = g_m = 0$ of @prop:hsev-equations. Let $E$ have rank 1. The rank of $B + \lambda E$ is at most $r$ for all $\lambda$, so $g_i(B + \lambda E) = 0$ for small $\lambda$, and $g_i'(B)E = 0$. The matrices of rank 1 span $\mathbb{C}^{pq}$, so $g_i'(B) = 0$. But these derivatives are linearly independent, so there are no equations, and $M_r$ is a neighborhood of $B$. This is false, since the dimension of $M_r$ is $pq - (p - r)(q - r) < pq$.
:::

::: solution exr:aset-growth
1. The inverse image in $A$ of a compact set in $\mathbb{C}^d$ is closed, since $A$ is closed in $\mathbb{C}^n$, and it is bounded. So the projection is proper, and by @prop:aset-compact it has finite fibers. By @thm:aset-finite its image is an analytic set in $\mathbb{C}^d$ of dimension $d$. It contains a ball, so it is $\mathbb{C}^d$ by @lem:aset-identity.

2. The map $A \to \mathbb{C}^d \times \mathbb{C}$, $z \mapsto (z', \ell(z''))$, is proper too. Its image $A_\ell$ is an analytic set of pure dimension $d$. For $z \in A$ we have $|\ell(z'')| \le |\ell| \, C(1 + |z'|)^N$, so the projection $A_\ell \to \mathbb{C}^d$ is proper. Now @lem:aset-monic gives $H_\ell = t^k + a_1t^{k - 1} + \dots + a_k$ with the zero set $A_\ell$.

3. Up to the sign $a_j(z')$ is the elementary symmetric function of degree $j$ of the $k$ zeros. So
$$ |a_j(z')| \le \binom{k}{j} \, |\ell|^j \, C^j (1 + |z'|)^{jN} . $$
Let $p_m$ be the part of degree $m$ of the Taylor series of $a_j$ at $0$. For each $r > 0$
$$ p_m(z') = \frac{1}{2\pi r^m} \int_0^{2\pi} a_j(re^{i\theta}z') \, e^{-im\theta} \, d\theta . $$
For $m > jN$ the right side goes to $0$ for $r \to \infty$. So $p_m = 0$, and $a_j$ is a polynomial.

4. Let $q \notin A$, and let $(q', x_1), \dots, (q', x_s)$ be the points of $A$ over $q'$. Then $q'' \ne x_i$ for all $i$. Choose $\ell$ with $\ell(q'' - x_i) \ne 0$ for all $i$. Then $\ell(q'')$ is not a zero of $H_\ell(q', \cdot)$. So $A$ is the set of common zeros of the polynomials $H_\ell(z', \ell(z''))$. By @thm:noeth-hilbert-basis finitely many of them are enough.

*Graphs.* If $g$ is a polynomial, the graph is the zero set of $w - g(z)$. Conversely let the graph be the zero set of polynomials, and let $p \ne 0$ be one of them. Then $p(z, g(z)) = 0$. We write $p = \sum_{i \le m} b_i(z)w^i$ with $b_m \ne 0$. Here $m \ge 1$, since $b_0(z) = 0$ for all $z$ is excluded. The absolute value of a zero of a polynomial is at most $1$ plus the sum of the absolute values of the other coefficients, each divided by the absolute value of the leading one. So $|g(z)| \le 1 + \sum_{i < m} |b_i(z)/b_m(z)|$ for large $|z|$, and this is at most $C|z|^N$. By the argument of step 3 $g$ is a polynomial.

The case $N = 1$ is Exercise 11.7 in Chapter II of [@demailly2012].
:::

::: solution exr:aset-lean
Suppose $K \ne \emptyset$, and take a coordinate $j$. The continuous function $|z_j|$ has a maximum on the compact set $K$, at a point $x$. Let $S = \{y \in K : y_j = x_j\}$. This set is closed in $K$ and contains $x$. It is also open in $K$: at each $y \in S$ the function $|z_j|$ has the same maximal value, so the hypothesis says that $z_j$ is constant near $y$. Since $K$ is connected, $S = K$. So each coordinate is constant on $K$, and $K$ is one point.

```lean
import Mathlib.Topology.Connected.Clopen
import Mathlib.Topology.Order.Compact
import Mathlib.Analysis.Complex.Basic

open Topology in
theorem subsingleton_of_max {n : ℕ} {K : Set (Fin n → ℂ)}
    (hK : IsCompact K) (hc : IsPreconnected K)
    (h : ∀ j, ∀ x ∈ K, (∀ y ∈ K, ‖y j‖ ≤ ‖x j‖) →
      ∀ᶠ y in 𝓝[K] x, y j = x j) :
    K.Subsingleton := by
  rcases K.eq_empty_or_nonempty with rfl | hne
  · exact Set.subsingleton_empty
  have key : ∀ j, ∃ c, ∀ y ∈ K, y j = c := by
    intro j
    obtain ⟨x, hx, hmax⟩ := hK.exists_isMaxOn hne
      (f := fun y : Fin n → ℂ => ‖y j‖) (by fun_prop)
    have : PreconnectedSpace K := isPreconnected_iff_preconnectedSpace.mp hc
    let S : Set K := {y | y.1 j = x j}
    have hclosed : IsClosed S := isClosed_eq
      ((continuous_apply j).comp continuous_subtype_val) continuous_const
    have hopen : IsOpen S := by
      rw [isOpen_iff_mem_nhds]
      intro y (hy : y.1 j = x j)
      have hev := h j y.1 y.2 (fun z hz => by rw [hy]; exact hmax hz)
      rw [nhdsWithin_eq_map_subtype_coe y.2] at hev
      filter_upwards [hev] with z hz
      exact hz.trans hy
    have hS : S = Set.univ :=
      IsClopen.eq_univ ⟨hclosed, hopen⟩ ⟨⟨x, hx⟩, rfl⟩
    refine ⟨x j, fun y hy => ?_⟩
    have hyS : (⟨y, hy⟩ : K) ∈ S := hS ▸ Set.mem_univ _
    exact hyS
  intro a ha b hb
  funext j
  obtain ⟨c, hj⟩ := key j
  rw [hj a ha, hj b hb]
```

The proof compiles with Mathlib. The theorem can replace the steps with @lem:aset-identity in the proof of @prop:aset-compact. There $K$ is an irreducible component $A_l$ of the compact set. It is closed in a compact set, so it is compact. It is connected, because it is the closure of the connected set $M_l$. The hypothesis on the maxima is @prop:aset-maximum.
:::
