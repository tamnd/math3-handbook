---
title: Roots as functions
---

The coefficients of a Weierstrass polynomial are holomorphic in $z'$. Its zeros need not be. Where can we choose them as holomorphic functions, and what happens at the other points?

::: proposition prop:wprp-discriminant (The discriminant) {lean="none: Mathlib has the discriminant as Polynomial.discr; the statement on germs is new"}
Let $W$ be a Weierstrass polynomial of degree $k \ge 1$ in $z_n$, let $P = P' \times D$ be good for $W$, and let $w_1(z'), \dots, w_k(z')$ be the zeros of $W(z', \cdot)$ for $z' \in P'$. Put
$$ \Delta(z') = \prod_{i < j} (w_i(z') - w_j(z'))^2 . $$ {#eq:wprp-discriminant}

1. $\Delta$ is holomorphic on $P'$.
2. $\Delta$ is not identically $0$ exactly if $W$ has no multiple factor in $\mathcal{O}_n$: there is no $p \in \mathcal{O}_n$ with $p(0) = 0$ such that $p^2$ divides $W$.
3. Let $c' \in P'$ with $\Delta(c') \ne 0$. Then there are a neighborhood $U'$ of $c'$ and holomorphic functions $h_1, \dots, h_k$ on $U'$ with $W = \prod_i (z_n - h_i(z'))$ on $U' \times \mathbb{C}$. Their values at each point of $U'$ are different.
:::

::: proof
1. The product $\prod_{i < j}(w_j - w_i)$ is the determinant of the matrix with the entries $w_j^{i - 1}$. Multiply this matrix by its transpose: $\Delta = \det (s_{i + j - 2})_{i, j = 1, \dots, k}$ with the power sums $s_m = \sum_l w_l^m$. These are holomorphic by @eq:wprp-power-sums.
2. Let $p^2$ divide $W$ with $p(0) = 0$. Then $p$ is regular in $z_n$ of order $\ge 1$. So $W(z', \cdot)$ has a zero of order at least 2 for each small $z'$, and $\Delta = 0$ near $0$, hence on $P'$. In the other direction, let $W$ have no multiple factor. As in the proof of @prop:wprp-coprime $W$ is a product of monic irreducible polynomials in $\mathcal{O}_{n - 1}[z_n]$. They are different, and they are irreducible over the field of fractions $K$. In characteristic 0 an irreducible polynomial has no multiple root in an extension of $K$, by @thm:sepn-multiple-root, and two different monic irreducible polynomials have no common root. So $W$ has $k$ different roots in an extension of $K$, and its discriminant (@def:cgal-discriminant) is not $0$. Newton's formulas and the determinant express it by the coefficients of $W$ in the same way as $\Delta$. So it is the germ of $\Delta$.
3. At $(c', w_i(c'))$ we have $W = 0$ and $\partial_nW \ne 0$. By the implicit function theorem (@thm:hsev-inverse) there is a holomorphic $h_i$ near $c'$ with $h_i(c') = w_i(c')$ and $W(z', h_i(z')) = 0$. Near $c'$ the $k$ values $h_i(z')$ are different, so they are all the zeros of $W(z', \cdot)$.
:::

For $W = w^2 + a_1w + a_2$ the discriminant is $a_1^2 - 4a_2$. For the function $e^w - 1 - w + z$ of @sec:wprp-opening it is
$$ \Delta(z) = -8z + \frac{8}{9}z^2 - \frac{16}{405}z^3 + \cdots . $$
So near $z = 0$ the two zeros are different for $z \ne 0$. For $w^3 + aw + b$ over $\mathcal{O}_2$, with the coordinates $(a, b)$, it is $-4a^3 - 27b^2$ by @prop:cgal-cubic-formula.

The polynomial $w^3 - 3w + 2z$ is not a Weierstrass polynomial, since for $z = 0$ it is $w^3 - 3w$. But @eq:wprp-discriminant makes sense for each monic polynomial in $z_n$ whose coefficients are holomorphic functions of $z'$. Part 1 of @prop:wprp-discriminant holds too, because by Newton's formulas the power sums are polynomials in the coefficients. Part 3 holds with the same proof. @fig:wprp-discriminant shows this example.

::: figure fig:wprp-discriminant {fig=n15-wprp-discriminant width=0.95}
The zeros of $w^3 - 3w + 2z$ for real $z$, as a curve over the $z$-line. The discriminant is $108(1 - z^2)$. Over $z = 1$ and $z = -1$ two zeros meet. Over each other point the zeros are different, and near it they are holomorphic functions of $z$. For $|z| > 1$ two of them are not real.
:::

## One turn around the origin

Now let $n = 2$. The discriminant of a polynomial $W$ without multiple factors is a function of one variable $z$ that is not identically $0$. So there is $R > 0$ such that $\Delta(z) \ne 0$ for $0 < |z| < R$. Over this punctured disc the zeros are locally holomorphic functions. We follow them on a circle around $0$. After one turn we have the same set of zeros, but each zero may have moved to the place of another one.

Take $W = w^3 - z^2$. For $z = re^{i\theta}$ the zeros are $r^{2/3}e^{2i\theta/3}$ times the three cube roots of 1. After one turn each zero is multiplied by $e^{4\pi i/3}$. So the three zeros change places in a cycle, see @fig:wprp-loop. After three turns each one is back at its place, and it has gone around $0$ twice. With $z = t^3$ the zero is $t^2$, a holomorphic function of $t$.

::: figure fig:wprp-loop {fig=n15-wprp-loop width=1.0}
The zeros of $w^3 - z^2$ during one turn. Left: $z$ goes once around the circle. Right: each zero goes $\frac23$ of a full turn, and it ends at the place of another zero. The paths of the zeros are drawn as spirals next to the circle.
:::

::: definition def:wprp-puiseux (Puiseux series) {lean="none: convergent Puiseux series are not in Mathlib"}
A **Puiseux series** in $z$ is an expression $\sum_{j \ge m} c_jz^{j/d}$ with $d \ge 1$, $m \in \mathbb{Z}$ and $c_j \in \mathbb{C}$, where $\sum_{j \ge m} c_jt^j$ converges for small $t \ne 0$. We identify $z^{1/d}$ with $(z^{1/(de)})^e$ for each $e \ge 1$. Its *order* is the least $j/d$ with $c_j \ne 0$, and it is $\infty$ for the series $0$.
:::

So a Puiseux series is $h(z^{1/d})$ with a function $h$ that is holomorphic near $0$ or has a pole there. At a point $z \ne 0$ there are $d$ values of the root $z^{1/d}$. They give the values $h(\zeta t)$ with $t^d = z$ and $\zeta^d = 1$.

::: theorem thm:wprp-puiseux (Puiseux's theorem) {lean="none: rests on prop:wprp-discriminant"}
Let $W \in \mathcal{O}_1[w]$ be a Weierstrass polynomial of degree $d \ge 1$ that is irreducible in $\mathcal{O}_2$.

1. There is a function $h$ that is holomorphic near $0 \in \mathbb{C}$, with $h(0) = 0$ and
$$ W(t^d, w) = \prod_{\zeta^d = 1} (w - h(\zeta t)) $$ {#eq:wprp-puiseux}
for all $t$ near $0$ and all $w \in \mathbb{C}$. So the zeros of $W$ are the values of the Puiseux series $h(z^{1/d})$. For $t \ne 0$ near $0$ the $d$ numbers $h(\zeta t)$ are different.
2. If $h_1$ also has the property @eq:wprp-puiseux, then $h_1(t) = h(\zeta t)$ for some $\zeta$ with $\zeta^d = 1$.
:::

The plan of the proof: the map $z = e^s$ unrolls the punctured disc to a half-plane, where the zeros are $d$ global holomorphic functions. One turn is the shift $s \mapsto s + 2\pi i$, and it permutes these functions. A cycle of this permutation gives a factor of $W$. So there is only one cycle. Its functions have the period $2\pi i d$, and they are functions of $e^{s/d}$.

::: proof
*The half-plane.* Let $\{|z| < R\} \times D(0, \rho)$ be good for $W$, with $\Delta(z) \ne 0$ for $0 < |z| < R$. This is possible by @prop:wprp-discriminant, since $W$ is irreducible. Let $H = \{s : \operatorname{Re} s < \log R\}$. For $s \in H$ the $d$ zeros of $W(e^s, \cdot)$ are different, and near each $s \in H$ they are the values of $d$ holomorphic functions $h_i$ of $s$ with different values. Start at a point $s_0$ with one of them. It can be continued along each path in $H$. For this we cover the path by finitely many discs with such functions. The overlap of two discs is connected, so on it each function of the first disc agrees with exactly one of the second. The set $H$ is convex, so it is simply connected. By @thm:gz-monodromy there are holomorphic functions $\varphi_1, \dots, \varphi_d$ on $H$ that begin at $s_0$ with the $d$ zeros. By the identity theorem $W(e^s, \varphi_i(s)) = 0$ on $H$. Where $\varphi_i$ and $\varphi_j$ have the same value, they agree nearby, and so everywhere. So for $i \ne j$ their values are different on all of $H$, and
$$ W(e^s, w) = \prod_{i = 1}^{d} (w - \varphi_i(s)) , \qquad s \in H . $$

*The shift.* The function $\varphi_i(s + 2\pi i)$ is again a continuous zero of $W(e^s, \cdot)$, so it is $\varphi_{\tau(i)}(s)$ with an index $\tau(i)$ that does not depend on $s$. The map $\tau$ is a permutation of $\{1, \dots, d\}$. Let $T$ be the orbit of $1$ under $\tau$. The coefficients of
$$ V(s, w) = \prod_{i \in T} (w - \varphi_i(s)) $$
are holomorphic on $H$ and have the period $2\pi i$. So they are functions of $z = e^s$. Near each point they are holomorphic in $z$, since $s$ is locally a holomorphic logarithm of $z$. They are bounded, since $|\varphi_i| < \rho$. By @thm:laur-riemann-removable they extend holomorphically to $z = 0$. So $V$ is a monic polynomial in $\mathcal{O}_1[w]$. The same holds for the product over the other indices, so $V$ divides $W$ in $\mathcal{O}_1[w]$. By @lem:wprp-factors $W$ is irreducible in this ring, so $V = W$, and $T$ has $d$ elements.

*The series.* Now $\varphi_1(s + 2\pi i j) = \varphi_{\tau^j(1)}(s)$ runs through all zeros for $j = 0, \dots, d - 1$, and $\varphi_1$ has the period $2\pi i d$. So $\varphi_1(s) = h(e^{s/d})$ with a function $h$ that is holomorphic and bounded for $0 < |t| < R^{1/d}$. It extends to $t = 0$. For $t = e^{s/d}$ we get $\varphi_1(s + 2\pi i j) = h(e^{2\pi i j/d}t)$, and this is @eq:wprp-puiseux for $t \ne 0$. By continuity it holds for $t = 0$. Then $w^d = W(0, w) = (w - h(0))^d$, so $h(0) = 0$.

*Uniqueness.* For small $t \ne 0$ the number $h_1(t)$ is a zero of $W(t^d, \cdot)$, so it is $h(\zeta t)$ for exactly one $\zeta$. The sets of $t$ that belong to the different $\zeta$ are closed in the punctured disc, disjoint and finite in number. The punctured disc is connected, so only one $\zeta$ occurs.
:::

A Weierstrass polynomial that is not irreducible is a product of irreducible ones, and each factor has its own $d$. So all its zeros are Puiseux series in $z$.

## The Newton polygon

How do we find the first term of a Puiseux series? Take $W = w^3 - 3zw + z^2$. If $w \sim cz^\lambda$ with $c \ne 0$, then the three terms have the orders $3\lambda$, $1 + \lambda$ and $2$. The two smallest orders have to be equal, since otherwise the smallest term has nothing to cancel it. There are two possibilities, $\lambda = \frac12$ and $\lambda = 1$. The Newton polygon shows this for each polynomial. Plot the points $(i, \operatorname{ord} b_i)$ for the coefficients $b_i(z)$ of $w^i$. A coefficient $b_i = 0$ gives no point. The lower boundary of their convex hull is the *Newton polygon*, see @fig:wprp-newton.

::: figure fig:wprp-newton {fig=n15-wprp-newton width=1.0}
Left: the Newton polygon of $w^3 - 3zw + z^2$. The edge of slope $-\frac12$ belongs to two zeros of order $\frac12$, and the edge of slope $-1$ belongs to one zero of order 1. Right: the polygon of $w^4 - 2z^3w^2 - 4z^5w + z^6 - z^7$ has one edge of slope $-\frac32$. The point $(1, 5)$ lies above it.
:::

::: proposition prop:wprp-newton (First terms from the Newton polygon) {lean="none: rests on thm:wprp-puiseux"}
Let $W = \sum_{i = 0}^{k} b_i(z)w^i$ be a Weierstrass polynomial in $\mathcal{O}_1[w]$ with $b_k = 1$ and $b_0 \ne 0$. Let $\alpha_1, \dots, \alpha_k$ be its zeros as Puiseux series, repeated by their orders. Let $\lambda > 0$.

1. The number of zeros of order $\lambda$ is the length $i_2 - i_1$ of the edge of slope $-\lambda$ of the Newton polygon, from $(i_1, \operatorname{ord} b_{i_1})$ to $(i_2, \operatorname{ord} b_{i_2})$. If there is no such edge, no zero has the order $\lambda$.
2. The first coefficients $c$ of these zeros $cz^\lambda + \cdots$ are the $i_2 - i_1$ zeros, repeated by their orders, of $\sum_i \beta_iX^{i - i_1}$. The sum is over the points on the edge, and $\beta_i$ is the first coefficient of $b_i$.
:::

::: proof
Order the zeros such that $\lambda_1 \le \dots \le \lambda_k$ for their orders, and let $c_1, \dots, c_k$ be their first coefficients. Up to sign $b_{k - j}$ is the elementary symmetric function $e_j$ of the zeros. Each of its terms has order at least $m_j = \lambda_1 + \dots + \lambda_j$. If $j = k$ or $\lambda_j < \lambda_{j + 1}$, exactly one term has this order, so $\operatorname{ord} b_{k - j} = m_j$. For $j = 0$ we have $b_k = 1$ and $m_0 = 0$. Join the points $(k - j, m_j)$ for $j = 0, \dots, k$. This gives a convex polygonal line, since the $\lambda_j$ do not decrease. Its corners are among the points with $j = 0$, $j = k$ or $\lambda_j < \lambda_{j + 1}$. The length of its edge of slope $-\lambda$ is the number of $j$ with $\lambda_j = \lambda$. All points $(i, \operatorname{ord} b_i)$ lie on the line or above it, and its corners are among them. So it is the Newton polygon.

For part 2 let $\lambda_{q + 1} = \dots = \lambda_{q + l} = \lambda$ be the orders that are equal to $\lambda$. For $0 \le j \le l$ the coefficient of the order $m_{q + j}$ in $e_{q + j}$ is $c_1 \cdots c_q$ times the elementary symmetric function $e_j(c_{q + 1}, \dots, c_{q + l})$. With the signs, the sum in part 2 is a constant times $\prod_{j = 1}^{l} (X - c_{q + j})$.
:::

::: example ex:wprp-cubic (Two terms of each zero)
For $w^3 - 3zw + z^2$ the edge of slope $-\frac12$ gives $X^2 - 3 = 0$, and the edge of slope $-1$ gives $-3X + 1 = 0$. So the zeros begin with $\pm\sqrt3 \, z^{1/2}$ and $\frac13z$. We write the equation as $w = \frac{z}{3} + \frac{w^3}{3z}$ and put the first term of the small zero into the right side:
$$ w_1 = \frac{z}{3} + \frac{z^2}{81} + \cdots . $$
There is exactly one zero of this kind, so $w - w_1$ is a factor of $W$. For the other zeros put $w = \pm\sqrt3 \, z^{1/2} + bz + \cdots$. The coefficient of $z^2$ in $W$ is $3 \cdot 3b - 3b + 1$, so $b = -\frac16$ and
$$ w_{2, 3} = \pm\sqrt3 \, z^{1/2} - \frac{z}{6} + \cdots . $$
The sum of the three zeros has to be $0$, and $\frac13 - \frac16 - \frac16 = 0$. For $z = 0.001$ the two terms give $0.054606$, $-0.054939$ and $0.000333346$. A numerical solution gives $0.054605$, $-0.054938$ and $0.000333346$.
:::

The next listing finds the edges. It starts at the right end $(k, 0)$. Among the lines from this point to the points on its left, it takes the one that rises least per step to the left. It goes on from the farthest point on this line.

```go file=examples/N15/weierstrass/weierstrass.go region=polygon
// Polygon returns the edges of the lower boundary of the convex hull of the
// points (i, order[i]), from the right to the left. Here order[i] is the
// order of the coefficient of w^i, and it is negative if that is 0.
func Polygon(order []int) []Edge {
    var edges []Edge
    for i := len(order) - 1; i > 0; {
        next, best := -1, new(big.Rat)
        for j := i - 1; j >= 0; j-- {
            if order[j] < 0 {
                continue
            }
            slope := big.NewRat(int64(order[j]-order[i]), int64(i-j))
            if next < 0 || slope.Cmp(best) <= 0 {
                next, best = j, slope
            }
        }
        if next < 0 { // the other coefficients are 0, and so are i roots
            break
        }
        edges = append(edges, Edge{i - next, best})
        i = next
    }
    sort.Slice(edges, func(a, b int) bool {
        return edges[a].Order.Cmp(edges[b].Order) < 0
    })
    return edges
}
```

::: check chk:wprp-puiseux
1. Which permutation of the zeros of $w^4 - z^2$ belongs to one turn? Is the polynomial irreducible?
2. The Newton polygon of $w^2 - z^3$ has one edge. What are its slope and its length, and which Puiseux series does it give?
:::
