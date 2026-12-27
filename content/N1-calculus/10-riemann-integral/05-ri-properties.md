---
title: Properties of the integral
---

The definition gives the integral of $x^2$ on $[0, 1]$, but each new function would need a new computation. The rules of this section build new integrals from known ones. One lemma does most of the work: the gap $M_k - m_k$ on a piece is the largest difference between two values of $f$ on the piece.

::: lemma lem:ri-oscillation (The gap on a piece)
Let $f$ be bounded on an interval $J$, with supremum $M$ and infimum $m$ on $J$. Then
$$ M - m = \sup \{ |f(x) - f(y)| : x, y \in J \} . $$
:::

::: proof
For $x, y \in J$, both $f(x)$ and $f(y)$ lie in $[m, M]$, so $|f(x) - f(y)| \le M - m$. Conversely, let $\eta > 0$. By @prop:reals-sup-approx there are points $x, y \in J$ with $f(x) > M - \eta/2$ and $f(y) < m + \eta/2$, so $|f(x) - f(y)| \ge f(x) - f(y) > M - m - \eta$. So no number less than $M - m$ is an upper bound, and $M - m$ is the supremum.
:::

::: lean lem:ri-oscillation
:::

So if $|g(x) - g(y)| \le |f(x) - f(y)|$ for all $x, y$ in each piece, the gaps of $g$ are at most those of $f$, and $U(g, P) - L(g, P) \le U(f, P) - L(f, P)$ for each partition. We use this for $g = |f|$.

::: theorem thm:integral-properties (Properties of the integral)
Let $f$ and $g$ be integrable on $[a, b]$, and let $c$ be a real number.

1. Linearity. The functions $f + g$ and $cf$ are integrable, and
$$ \int_a^b (f + g) = \int_a^b f + \int_a^b g , \qquad \int_a^b cf = c \int_a^b f . $$
2. Additivity. For $a < c' < b$, a bounded function $h$ is integrable on $[a, b]$ if and only if it is integrable on $[a, c']$ and on $[c', b]$, and then
$$ \int_a^b h = \int_a^{c'} h + \int_{c'}^b h . $$
3. Order. If $f(x) \le g(x)$ for all $x \in [a, b]$, then $\int_a^b f \le \int_a^b g$.
4. Absolute value. The function $|f|$ is integrable.
:::

::: proof
1. Let $P$ be a partition. On each piece, $f(x) + g(x) \le M_k(f) + M_k(g)$ for all $x$, so $M_k(f + g) \le M_k(f) + M_k(g)$, and in the same way $m_k(f + g) \ge m_k(f) + m_k(g)$. Hence
$$ L(f, P) + L(g, P) \le L(f + g, P) \le U(f + g, P) \le U(f, P) + U(g, P) . $$ {#eq:ri-sum-sandwich}
Let $\varepsilon > 0$. By @thm:riemann-criterion there are partitions $P_1$ and $P_2$ with gaps less than $\varepsilon/2$ for $f$ and for $g$, and by @lem:ri-refinement their common refinement $P$ has both gaps less than $\varepsilon/2$. By @eq:ri-sum-sandwich the gap of $f + g$ for $P$ is less than $\varepsilon$, so $f + g$ is integrable. Both $\int (f + g)$ and $\int f + \int g$ lie between the outer terms of @eq:ri-sum-sandwich, which differ by less than $\varepsilon$. So the two numbers differ by less than $\varepsilon$ for each $\varepsilon > 0$, and they are equal.

For $c \ge 0$ the suprema and infima scale: $M_k(cf) = c M_k(f)$ and $m_k(cf) = c m_k(f)$. So $L(cf, P) = c L(f, P)$ and $U(cf, P) = c U(f, P)$, and the claim follows from the definitions. For $c = -1$, the supremum of $-f$ is minus the infimum of $f$, so $U(-f, P) = -L(f, P)$ and $L(-f, P) = -U(f, P)$. Hence $L(-f) = -U(f) = -\int f$ and $U(-f) = -L(f) = -\int f$. A negative $c$ is $(-1)|c|$.

2. Suppose that $h$ is integrable on $[a, b]$, and let $\varepsilon > 0$. Take a partition $P$ of $[a, b]$ with a gap less than $\varepsilon$, and add the point $c'$. By @lem:ri-refinement the gap stays less than $\varepsilon$. The new partition splits into a partition $P'$ of $[a, c']$ and a partition $P''$ of $[c', b]$, and both sums split:
$$ U(h, P \cup \{c'\}) - L(h, P \cup \{c'\}) = \big( U(h, P') - L(h, P') \big) + \big( U(h, P'') - L(h, P'') \big) . $$
Both terms on the right are at least 0, so each is less than $\varepsilon$, and $h$ is integrable on both parts by @thm:riemann-criterion. Conversely, if $h$ is integrable on both parts, take partitions $P'$ and $P''$ with gaps less than $\varepsilon/2$; their union is a partition of $[a, b]$ with a gap less than $\varepsilon$. In both cases the lower sums satisfy $L(h, P' \cup P'') = L(h, P') + L(h, P'')$, and the same for the upper sums. The number $\int_a^{c'} h + \int_{c'}^b h$ lies between them, and so does $\int_a^b h$. They differ by less than $\varepsilon$, so they are equal.

3. The function $g - f$ is integrable by part 1 and is at least 0, so each of its lower sums is at least 0, and $\int (g - f) \ge 0$. By part 1, $\int g - \int f \ge 0$.

4. For all $x$ and $y$, $\big| |f(x)| - |f(y)| \big| \le |f(x) - f(y)|$, by the triangle inequality (@thm:reals-triangle). By @lem:ri-oscillation and the remark after it, $U(|f|, P) - L(|f|, P) \le U(f, P) - L(f, P)$ for each $P$. A partition with a small gap for $f$ has a small gap for $|f|$, and @thm:riemann-criterion applies.
:::

::: lean thm:integral-properties
:::

Products of integrable functions are integrable too. The proof uses @lem:ri-oscillation in the same way, and it is @exr:ri-product. With part 4 and part 3 you prove $\big| \int_a^b f \big| \le \int_a^b |f|$ in @exr:ri-abs-integral. @fig:ri-integral-additivity shows part 2.

::: figure fig:ri-integral-additivity {fig=n1-integral-additivity width=0.8}
The region under $f(x) = 0.6 + 1.4x - 0.75x^2 + 0.12x^3$ over $[a, b] = [0.4, 3.6]$, cut at $c = 1.9$. The two parts have the areas $\int_a^c f \approx 2.0064$ and $\int_c^b f \approx 2.2636$, and together they make the area $\int_a^b f \approx 4.2701$ of the whole region.
:::

Additivity is fact 3 of @sec:ri-area, and order is fact 2. Part 3 with constant functions and @ex:ri-constant gives the bounds
$$ m(b - a) \le \int_a^b f \le M(b - a) \qquad\text{when } m \le f(x) \le M \text{ on } [a, b] . $$ {#eq:ri-integral-bounds}

## Orientation

So far $a < b$. Additivity becomes simpler to use with two conventions:
$$ \int_a^a f = 0 , \qquad \int_b^a f = - \int_a^b f . $$
With them, additivity holds for any three points $a$, $b$, $c$ of an interval on which $f$ is integrable, in any order:
$$ \int_a^b f = \int_a^c f + \int_c^b f . $$ {#eq:ri-additivity-any-order}
For example, if $a < b < c$, part 2 gives $\int_a^c f = \int_a^b f + \int_b^c f$, so $\int_a^b f = \int_a^c f - \int_b^c f = \int_a^c f + \int_c^b f$. The other orders are checked in the same way. Linearity also holds with the conventions. The order rule and @eq:ri-integral-bounds need $a < b$: for $a > b$ the inequalities turn around.

::: example ex:ri-linear-combination (A polynomial from three integrals)
From @ex:ri-constant, @ex:ri-x-squared and $\int_0^1 x \, dx = \tfrac12$ (@chk:ri-definition), linearity gives
$$ \int_0^1 (3x^2 - 2x + 5) \, dx = 3 \cdot \frac13 - 2 \cdot \frac12 + 5 \cdot 1 = 5 . $$
:::

::: example ex:ri-estimate (An estimate without computing)
Let $f(x) = 1/(1 + x^2)$ on $[0, 1]$. The function is continuous, so it is integrable. It decreases from 1 to $\tfrac12$, so @eq:ri-integral-bounds gives
$$ \frac12 \le \int_0^1 \frac{dx}{1 + x^2} \le 1 . $$
Cut at $\tfrac12$ and use the bounds on each half, with $f(\tfrac12) = \tfrac45$:
$$ \frac12 \cdot \frac45 + \frac12 \cdot \frac12 = 0.65 \le \int_0^1 \frac{dx}{1 + x^2} \le \frac12 \cdot 1 + \frac12 \cdot \frac45 = 0.9 . $$
These are a lower and an upper sum for the partition $\{0, \tfrac12, 1\}$. Chapter 16 shows that the integral is $\pi/4 \approx 0.785$.
:::

::: pitfall pit:ri-abs-converse
The converse of part 4 is false. Let $D$ be Dirichlet's function of Chapter 5, 1 at the rational points and 0 at the irrational points, and let $f = 2D - 1$. Then $|f| = 1$ is integrable, but $f$ is not, by @sec:ri-not-integrable.
:::

::: check chk:ri-properties
1. Use linearity and @ex:ri-x-squared to compute $\int_0^1 (x - 1)^2 \, dx$.
2. Show that $\int_0^1 x^2 (1 - x)^2 \, dx \le \tfrac{1}{16}$ without computing it.
3. Use @eq:ri-additivity-any-order to write $\int_2^5 f - \int_3^5 f$ as one integral.
:::
