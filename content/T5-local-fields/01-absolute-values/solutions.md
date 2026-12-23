---
title: Solutions
---

## Check yourself

::: answer chk:labs-opening
1. The orders are $1$ at $0$, $-1$ at $i$ and at $-i$, and $\operatorname{ord}_\infty = 2 - 1 = 1$. The sum is $1 - 1 - 1 + 1 = 0$.
2. All orders at real points are $0$, and the order at infinity is $2$. So the sum is $2$. The place of the irreducible polynomial $t^2 + 1$ is missing. The order there is $-1$, and it counts with the weight $2$, its degree.
3. $x = \pm\frac83$. A rational number is determined by its orders at the primes up to the sign, so there are two.
:::

::: answer chk:labs-definition
1. For example $\lvert f \rvert = 2^{-n}$, where $n$ is the order of $f$ at $t = 0$. The field $\mathbb{F}_2(t)$ is not algebraic over $\mathbb{F}_2$, because $t$ is transcendental.
2. Yes, because $\lvert 2 \rvert > 1$. By part 3 of @prop:labs-characteristic-p, $\lvert 2 \rvert = 2^s = \frac32$, so $s = \log_2\frac32 = 0.58\dots$ and $\lvert 3 \rvert = 3^s = 1.90\dots$.
3. An archimedean absolute value has $\lvert 3 \rvert = 3^s > 1$. So this one is nonarchimedean, and it is not trivial on $\mathbb{Q}$. By @thm:padl-ostrowski it is a power of $\lvert x \rvert_3$ on $\mathbb{Q}$. Hence $\lvert 2 \rvert = 1$, $\lvert 6 \rvert = \frac12$ and $\lvert \frac59 \rvert = 4$. If $K$ has the characteristic $p$, then $\lvert 3 \rvert$ is $0$ or $1$, so this case does not occur.
:::

::: answer chk:labs-geometry
1. The difference $10 - 1 = 9$ has the size $\frac19$, so $D(1, \frac19) = D(10, \frac19)$. This disc lies in $D(4, \frac13) = D(1, \frac13)$, since $\lvert 4 - 1 \rvert_3 = \frac13$. The disc $D(5, \frac13)$ is disjoint from $D(4, \frac13)$, since $\lvert 5 - 4 \rvert_3 = 1$, and so also from the small disc.
2. Five. We move one point to $0$. Then all points lie in $\mathbb{Z}_5$, and distance $1$ means different classes modulo $5$. The points $0, 1, 2, 3, 4$ reach the bound.
3. The two largest sizes are equal, so $\lvert x_3 \rvert = 5$.
:::

::: answer chk:labs-valuation
1. The valuations are $2$, $-2$ and $0$. So $\frac95$ lies in $\mathfrak{m}_K$, $\frac59$ is not in $\mathcal{O}_K$, and $\frac{10}{7}$ is a unit. Since $10 \equiv 1$ and $7 \equiv 1 \pmod 3$, its class is $1$.
2. No. If it is discrete, then both numbers are powers of one number, so $2^m = 3^n$ for some integers $m, n \geq 1$. This is false. By @prop:labs-value-group the value group is dense.
3. The two absolute values are equivalent, so they have the same valuation ring, the fractions $\frac ab$ with $5 \nmid b$. The normalized valuation is $v_5$ for both.
:::

::: answer chk:labs-approximation
1. For example $a = \frac{10}{21}$. Its sizes are $3$, $\frac12$, $\frac15$ and $\frac{10}{21}$.
2. Yes. We take $a_1 = \frac18$, $a_2 = 9$, $a_\infty = 100$ and $\varepsilon = 10^{-6}$ in @thm:labs-weak-approximation. Then $\lvert x - \frac18 \rvert_2 < 8 = \lvert \frac18 \rvert_2$, so $\lvert x \rvert_2 = 8$ by @eq:padl-isosceles. In the same way $\lvert x - 9 \rvert_3 < \frac19$ gives $\lvert x \rvert_3 = \frac19$.
3. For $n = 1$, where we need an element of size larger than $1$. And in @prop:padl-equivalent, which we use for $n = 2$. That proposition is false if the first absolute value is trivial and the second is not, because then part 3 holds and part 1 does not.
:::

::: answer chk:labs-rational-functions
1. $t^2 + 1 = (t + 1)^2$, and $t^3 + t^2 + 1$ is irreducible. The orders are $2$ at $t + 1$, $-1$ at $t^3 + t^2 + 1$ and $3 - 2 = 1$ at $\infty$. With the degrees as weights the sum is $2 - 3 + 1 = 0$.
2. Degree $1$: $t$, $t + 1$, $t + 2$ and $\infty$, so four. Degree $2$: there are $9$ monic polynomials, and $6$ of them are products of two linear ones. So three are irreducible: $t^2 + 1$, $t^2 + t + 2$ and $t^2 + 2t + 2$.
3. Degree $1$ for $t - a$ and for $\infty$, with the residue field $\mathbb{R}$. Degree $2$ for $t^2 + bt + c$ with $b^2 < 4c$, with the residue field $\mathbb{C}$.
:::

::: answer chk:labs-gauss-norm
1. The terms have the sizes $\frac{r^3}{2}$, $r$ and $\frac14$. For $r = \frac14$ the norm is $\frac14$, for $r = 1$ it is $1$, and for $r = 4$ it is $32$.
2. For $r = \frac14$, where $x$ and $4$ are equal, and for $r = \sqrt 2$, where $\frac{r^3}{2} = r$.
3. The strong triangle inequality fails: in a sum with one largest term the size of the sum is not the size of this term. For $g = h = x + 1$ we have $gh = x^2 + 2x + 1$ with the largest coefficient $2$, but the product of the norms is $1$.
:::

::: answer chk:labs-archimedean
1. For $0 < s \leq 1$. For $s > 1$ the triangle inequality fails for $1 + 1$, because $2^s > 2$.
2. Only at $z = 3$, since $f(z) = \lvert 9 - 3(z + \bar z) + z\bar z \rvert = \lvert 3 - z \rvert^2$.
3. The field $\mathbb{Q}(i)$ is not complete. Its completion is $\mathbb{C}$.
:::

::: answer chk:labs-computing
1. Let $e \equiv c \pmod M$. Then $\frac le \equiv nc^{-1} \pmod M$, and this is not $n$ if $c \not\equiv 1$ and $n$ is prime to $M$. One can repair it with $l \equiv nc \pmod M$.
2. We have $d = 1$, $M = 3$, $n = 1$ and $\varepsilon = \frac12$. So $j = 1$ and $e = 4$. The number $l \equiv 1 \pmod 3$ nearest to $40$ is $40$. The answer is $x = \frac{40}{4} = 10$, and $10 - 1 = 9$ has the size $\frac19 \leq \frac13$.
3. If $q$ divides the rest and $q$ is a product of polynomials of smaller degree, then such a factor divides the rest too. But all factors of smaller degree have been taken out before.
:::

## Exercises

::: solution exr:labs-orders
We have $\frac{t^3 + 1}{t^2 + t} = \frac{(t + 1)(t^2 - t + 1)}{t(t + 1)} = \frac{t^2 - t + 1}{t}$. So $\operatorname{ord}_t = -1$, and $\operatorname{ord}_\infty = 1 - 2 = -1$ in all three cases.

Over $\mathbb{Q}$ the polynomial $t^2 - t + 1$ has no zero, and over $\mathbb{F}_2$ it is $t^2 + t + 1$. In both cases it is irreducible, the order there is $1$, and the sum is $2 - 1 - 1 = 0$. Over $\mathbb{F}_3$ it is $t^2 + 2t + 1 = (t + 1)^2$. So the order at $t + 1$ is $2$, and the sum is again $2 - 1 - 1 = 0$. All other orders are $0$.
:::

::: solution exr:labs-sizes
$\lvert x \rvert_\infty = \frac{12}{35}$, $\lvert x \rvert_2 = \frac14$, $\lvert x \rvert_3 = \frac13$, $\lvert x \rvert_5 = 5$, $\lvert x \rvert_7 = 7$, and all others are $1$. Let $y$ have the same sizes at $\infty$ and at all primes except $5$. By the product formula it has the same size at $5$ too. So $\frac yx$ has the size $1$ at every prime, and $y = \pm\frac{12}{35}$.
:::

::: solution exr:labs-triples
1. No. The two longest sides have to be equal.
2. Yes, for example $0$, $25$ and $\frac15$. The differences are $25$ with the size $\frac{1}{25}$, and $\frac15$ and $\frac15 - 25$ with the size $5$.
3. No. All distances in $\mathbb{Q}_5$ are powers of $5$.
:::

::: solution exr:labs-gauss-three
The terms have the sizes $\frac{r^2}{9}$, $\frac r3$ and $1$. The norms are $1$ for $r = 1$, $1$ for $r = 3$ and $9$ for $r = 9$. At $r = 3$ all three terms have the size $1$. For $r < 3$ the term $1$ is larger than the others, and for $r > 3$ the term $9x^2$ is. So a zero has the size $3$.
:::

::: solution exr:labs-restriction
If the restriction to $\mathbb{Q}$ is not trivial, then by @thm:padl-ostrowski it is a power of $\lvert x \rvert_\infty$ or of $\lvert x \rvert_p$. The first is not possible, because $\lvert 2 \rvert \leq 1$. Let $k$ be the residue field. If the restriction is trivial, then all nonzero integers have the size $1$ and are not $0$ in $k$. So $k$ has the characteristic $0$. If it is a power of $\lvert x \rvert_p$, then $\lvert p \rvert < 1$, so $p = 0$ in $k$, and $k$ has the characteristic $p$.
:::

::: solution exr:labs-no-boundary
By @prop:labs-discs every disc $A$ is open and closed. The boundary is the closure of $A$ without the interior of $A$. Both are $A$, so it is empty.

The circle is $D(0, 1)$ without $D^{-}(0, 1)$. It is the intersection of an open and closed set with the complement of one, so it is open and closed. It is not a disc. It contains $1$ and $2$, which have the distance $1$. A disc that contains both has the center $1$ and contains all points at distance $1$ from it, so it contains $0$. But $0$ is not on the circle.
:::

::: solution exr:labs-algebraic-trivial
The integers have at most the size $1$, so the absolute value is nonarchimedean in both cases. Each $f \in k(t)$ is $f = g + ht$ with $g, h \in k(t^2)$. Since $\lvert t \rvert^2 = \lvert t^2 \rvert = 1$, we get $\lvert f \rvert \leq 1$. For $f \neq 0$ the same holds for $f^{-1}$, so $\lvert f \rvert = 1$.

In general, suppose that $x \in L$ has $\lvert x \rvert > 1$. There is an equation $x^n + a_{n - 1}x^{n - 1} + \dots + a_0 = 0$ with $a_i \in K$. The terms have the sizes $\lvert x \rvert^n$ and at most $\lvert x \rvert^i$ for $i < n$. So exactly one term is the largest, and the sum cannot be $0$. Hence $\lvert x \rvert \leq 1$ for all $x \in L$. For $x \neq 0$ the same holds for $x^{-1}$.
:::

::: solution exr:labs-switch
1. For $\lvert x \rvert < 1$ we have $x^n \to 0$, so the limit is $1$. For $\lvert x \rvert > 1$ the size of $1 + x^n$ goes to infinity, so the limit is $0$.
2. $\frac{1}{1 + x^n} - 1 = -\frac{x^n}{1 + x^n}$. Since $\lvert x^n \rvert < 1$, the denominator has the size $1$. So the distance is $\lvert x \rvert^n$.
3. The powers of $2$ modulo $5$ are $1, 2, 4, 3$ and so on. For $n \equiv 2 \pmod 4$ the number $1 + 2^n$ is divisible by $5$, so its inverse has a size of at least $5$. For all other $n$ the inverse has the size $1$. The distance between a member of the first kind and one of the second kind is at least $5$. So this is not a Cauchy sequence.
:::

::: solution exr:labs-by-hand
We have $M = 20$ and the class $11$, because $11 \equiv 3 \pmod 4$ and $11 \equiv 1 \pmod 5$. With $e = 201 = 1 + 10 \cdot 20$ the fractions $\frac{l}{201}$ with $l \equiv 11 \pmod{20}$ have a distance less than $0.1$. We need $l$ near $201 \cdot 1.4142 = 284.3$, so $l = 291$. The answer is $x = \frac{291}{201} = \frac{97}{67} = 1.4477\dots$ with the error $0.034$.

Check: $97 - 3 \cdot 67 = -104 = -8 \cdot 13$, and $97 - 67 = 30 = 5 \cdot 6$.
:::

::: solution exr:labs-no-pole
Let $f \neq 0$ and $f = \frac gh$ with coprime $g$ and $h$. An irreducible factor $P$ of $h$ gives $\operatorname{ord}_P(f) < 0$. So $h$ is constant and $f$ is a polynomial. Then $\operatorname{ord}_\infty(f) = -\deg f \geq 0$, so $\deg f = 0$ and $f \in k$.

A rational number with $\lvert x \rvert_p \leq 1$ for all $p$ is an integer. With $\lvert x \rvert_\infty \leq 1$ it is $0$, $1$ or $-1$.
:::

::: solution exr:labs-all-values
Let $k$ be a field, and let $A$ be the set of the finite sums $f = \sum_\gamma a_\gamma t^\gamma$ with real $\gamma \geq 0$ and $a_\gamma \in k$. With $t^\gamma t^\delta = t^{\gamma + \delta}$ this is a commutative ring. For $f \neq 0$ let $v(f)$ be the smallest $\gamma$ with $a_\gamma \neq 0$.

Let $f$ and $g$ be nonzero with the lowest terms $at^\gamma$ and $bt^\delta$. All other products of terms in $fg$ have a larger exponent, so the lowest term of $fg$ is $abt^{\gamma + \delta} \neq 0$. Hence $A$ is a domain and $v(fg) = v(f) + v(g)$. The rule $v(f + g) \geq \min(v(f), v(g))$ can be read from the exponents.

Let $K$ be the field of fractions, and $v(\frac fg) = v(f) - v(g)$. This is well defined by the product rule. For two fractions with one denominator the rule for the sum follows from the rule in $A$. So $\lvert x \rvert = e^{-v(x)}$ is a nonarchimedean absolute value on $K$. The elements $t^\gamma$ and $t^{-\gamma}$ have the sizes $e^{-\gamma}$ and $e^{\gamma}$, so all positive real numbers occur.
:::

::: solution exr:labs-free-radius
Let $a_ix^i$ and $a_jx^j$ be nonzero terms with $i < j$. If their sizes for $r$ are equal, then $r^{j - i} = \lvert \frac{a_i}{a_j} \rvert$, against the assumption. So in each polynomial $g \neq 0$ exactly one term is the largest, and $g = ax^i(1 + u)$ with $a \in K^\times$ and $u \in K(x)$, $\lVert u \rVert_r < 1$.

Let $f \in K(x)$ with $\lVert f \rVert_r = 1$. Then $f = cx^n\frac{1 + u}{1 + u'}$ with $c \in K^\times$, $n \in \mathbb{Z}$, $\lVert u \rVert_r < 1$ and $\lVert u' \rVert_r < 1$. So $\lvert c \rvert r^n = 1$, and the assumption gives $n = 0$ and $\lvert c \rvert = 1$. Now
$$ f - c = c\,\frac{u - u'}{1 + u'} $$
has a norm less than $1$. So the class of $f$ is the class of $c$, and the residue field is $k$.

For $r = 1$ the residue field grows from $k$ to $k(\bar x)$, and the value group stays the same. Here the residue field stays the same. The value group grows, because it now contains $r$ and all its powers.
:::

::: solution exr:labs-exponents
1. We take $x = p$ for a prime $p$. Only the places $p$ and $\infty$ have a size different from $1$, and $p^{-s_p}p^{s_\infty} = 1$. So $s_p = s_\infty$ for each $p$.
2. Let $w \in S$. The place $w$ is not trivial, so there is $a \in K$ with $\lvert a \rvert_w > 1$. By @thm:labs-weak-approximation there is a sequence $(x_n)$ in $K$ that converges to $a$ at $w$ and to $1$ at the other places of $S$. The sizes converge too, since $\bigl\lvert \lvert x \rvert_v - \lvert y \rvert_v \bigr\rvert_\infty \leq \lvert x - y \rvert_v$. So the product for $x_n$ converges to $\lvert a \rvert_w^{s_w}$. This is not $1$, because $s_w \neq 0$. Hence for large $n$ the product for $x_n$ is not $1$.
:::

::: solution exr:labs-sqrt-two
By @cor:labs-archimedean-embedding they are $\lvert \sigma(x) \rvert_\infty^s$ with an embedding $\sigma \colon \mathbb{Q}(\sqrt 2) \to \mathbb{C}$ and $0 < s \leq 1$. There are two embeddings, $\sqrt 2 \mapsto \sqrt 2$ and $\sqrt 2 \mapsto -\sqrt 2$. All these functions are absolute values. The two embeddings give different places, because $1 + \sqrt 2$ has a size above $1$ for the first and below $1$ for the second. So there are two archimedean places.

We need $a + b\sqrt 2 \approx 1$ and $a - b\sqrt 2 \approx 0$, so $a = \frac12$ and $b \approx \frac{1}{2\sqrt 2} = 0.3535\dots$. With $b = \frac{6}{17} = 0.3529\dots$ the two values are $0.99913\dots$ and $0.00086\dots$.
:::

::: solution exr:labs-s-units
Let $P_1, \dots, P_n$ be the monic irreducible polynomials in $S$. A function $f \in U_S$ has no other irreducible factors, so $f = cP_1^{e_1} \cdots P_n^{e_n}$ with $c \in k^\times$ and $e_i \in \mathbb{Z}$. The map $f \mapsto (e_1, \dots, e_n)$ is a homomorphism $U_S \to \mathbb{Z}^n$ with the kernel $k^\times$. So $U_S/k^\times$ is a subgroup of $\mathbb{Z}^n$, and such a subgroup is free and finitely generated.

If $\infty \in S$, every vector in $\mathbb{Z}^n$ occurs, and the rank is $n = \lvert S \rvert - 1$. If $\infty \notin S$, then $n = \lvert S \rvert$, and we also need $\operatorname{ord}_\infty(f) = 0$. By the product formula this is $e_1\deg P_1 + \dots + e_n\deg P_n = 0$. The solutions are the kernel of a nonzero map $\mathbb{Z}^n \to \mathbb{Z}$, so the rank is $n - 1$. In both cases the rank is $\lvert S \rvert - 1$.
:::

::: solution exr:labs-rank-two
1. Let $w(f) = (a, b)$ and $w(g) = (a', b')$. The orders at $x$ add up, and $(fg)_0 = f_0g_0$. So the orders at $y$ add up too, and $w(fg) = w(f) + w(g)$. For the sum let $a \leq a'$ and $f + g \neq 0$. If $a < a'$, then $f + g$ has the order $a$ at $x$ and $(f + g)_0 = f_0$, so $w(f + g) = w(f)$ is the minimum. If $a = a'$, then $x^{-a}(f + g)$ has the value $f_0 + g_0$ at $x = 0$. If this is not $0$, then $f + g$ has the order $a$ at $x$ and the second entry is at least $\min(b, b')$. If it is $0$, then the order of $f + g$ at $x$ is larger than $a$, and $w(f + g)$ is larger than both.
2. $V$ consists of $0$ and all $f$ with $w(f) \geq (0, 0)$. The smallest positive value is $(0, 1) = w(y)$, so the maximal ideal is $\mathfrak{m} = yV$. Let $\mathfrak{p}$ consist of $0$ and all $f$ with $a > 0$. This is an ideal, and it is prime, because for $f, g \in V$ with $a = a' = 0$ the product has $a + a' = 0$. It is not $\mathfrak{m}$, because $y \notin \mathfrak{p}$, and $x \in \mathfrak{p}$. Let $\mathfrak{q} \neq 0$ be any prime ideal. If $\mathfrak{q}$ contains an element with $w = (0, b)$, then it contains $y^b$ and so $y$, and $\mathfrak{q} = \mathfrak{m}$. Otherwise $\mathfrak{q} \subseteq \mathfrak{p}$. Let $f \in \mathfrak{q}$ have $w(f) = (a, b)$, and let $g \in \mathfrak{p}$ with $g \neq 0$. For $n > a$ the first entry of $w(g^n)$ is larger than $a$. So $g^n \in fV \subseteq \mathfrak{q}$ and $g \in \mathfrak{q}$. Hence $\mathfrak{q} = \mathfrak{p}$.
3. Let $R$ consist of $0$ and all $f$ with $a \geq 0$. This is a ring that contains $V$. It is not $V$, because $w(y^{-1}) = (0, -1)$, and it is not the whole field, because $x^{-1} \notin R$. But we have seen in @sec:labs-valuation that no ring lies strictly between the valuation ring of an absolute value and the field.
:::

::: solution exr:labs-five-places
`Approximate` of @alg:labs-approximate with the four conditions, $a = 1.41421356$ and $\varepsilon = 10^{-6}$ gives
$$ x = \frac{113158624684208131}{80015200030080003} = 1.4142141\dots . $$
The denominator is $3e$ with $d = 3$, because $\frac13$ has a $3$ in its denominator. The second computation factors the differences. The orders of $x - 1$ at $2$, of $x - \frac13$ at $3$, of $x - 2$ at $5$ and of $x$ at $7$ are $10$, $5$, $4$ and $3$. The distance to $1.41421356$ is less than $6 \cdot 10^{-7}$.
:::

::: solution exr:labs-lean
One direction is the strong triangle inequality. For the other direction we use it for the other two orders of the points. The larger side cannot be bounded by the smaller one, so it is bounded by the third side.

```lean
import Mathlib.Topology.MetricSpace.Ultra.Basic

example {X : Type*} [PseudoMetricSpace X] [IsUltrametricDist X] (x y z : X)
    (h : dist x y ≠ dist y z) :
    dist x z = max (dist x y) (dist y z) := by
  apply le_antisymm (dist_triangle_max x y z)
  have h1 := dist_triangle_max x z y
  have h2 := dist_triangle_max y x z
  rw [dist_comm z y] at h1
  rw [dist_comm y x] at h2
  rcases lt_or_gt_of_ne h with hlt | hlt
  · rw [max_eq_right hlt.le]
    rcases le_max_iff.mp h2 with h3 | h3
    · exact absurd h3 (not_le.mpr hlt)
    · exact h3
  · rw [max_eq_left hlt.le]
    rcases le_max_iff.mp h1 with h3 | h3
    · exact h3
    · exact absurd h3 (not_le.mpr hlt)
```
:::
