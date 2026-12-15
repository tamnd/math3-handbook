---
title: Solutions
---

## Check yourself

::: answer chk:ri-area
1. $L_5 = \frac{4 \cdot 5 \cdot 9}{6 \cdot 125} = \frac{6}{25} = 0.24$ and $U_5 = \frac{5 \cdot 6 \cdot 11}{6 \cdot 125} = \frac{11}{25} = 0.44$. The difference is $\frac{5}{25} = \frac15$.
2. The function $1 - x^2$ decreases on $[0, 1]$, so the right end of each piece gives the inner rectangle and the left end gives the outer one. The inner area is $\frac1n \sum_{k=1}^{n} \big(1 - (\tfrac kn)^2\big) = 1 - U_n$, and the outer area is $1 - L_n$.
3. If $A \ne \tfrac13$, then $|A - \tfrac13| > 0$, and by @cor:reals-one-over-n there is an $n$ with $\frac1n < |A - \tfrac13|$. This contradicts $|A - \tfrac13| \le \frac1n$. So the inequality for all $n$ forces $A = \tfrac13$.
:::

::: answer chk:ri-darboux
1. The function decreases. On $[0, \tfrac12]$, $m_1 = 2.5$ and $M_1 = 3$; on $[\tfrac12, 2]$, $m_2 = 1$ and $M_2 = 2.5$. So $L(f, P) = 1.25 + 1.5 = 2.75$ and $U(f, P) = 1.5 + 3.75 = 5.25$.
2. The pieces are now $[0, \tfrac12]$, $[\tfrac12, 1]$ and $[1, 2]$, so $L = 1.25 + 1 + 1 = 3.25$ and $U = 1.5 + 1.25 + 2 = 4.75$. Indeed $2.75 \le 3.25 \le 4.75 \le 5.25$.
3. $P \cup Q = \{0, \tfrac13, \tfrac12, 1\}$.
:::

::: answer chk:ri-definition
1. On some piece of each partition the function has no supremum or no infimum in $\mathbb{R}$, so the lower or the upper sum is not defined. The definition asks for a bounded function.
2. The integral lies in $[L(f, P), U(f, P)]$, so $2.37 \le \int_a^b f < 2.38$.
3. With $n$ equal pieces, $L_n = \frac1n \sum_{k=0}^{n-1} \frac kn = \frac{n - 1}{2n}$ and $U_n = \frac{n + 1}{2n}$. The gap is $\frac1n \to 0$, and both sums tend to $\tfrac12$. So $\int_0^1 x \, dx = \tfrac12$.
:::

::: answer chk:ri-integrable-classes
1. The function $\sqrt x$ increases, so the gap is $\frac{(f(4) - f(0))(4 - 0)}{n} = \frac8n$. It is below $10^{-3}$ when $n > 8000$.
2. For $x, y \in [-1, 1]$, $|x^3 - y^3| = |x - y| \, |x^2 + xy + y^2| \le 3|x - y|$. The proof asks for $|f(x) - f(y)| < \varepsilon/(b - a) = 0.1/2 = 0.05$, so $\delta = 0.05/3 = \tfrac1{60}$ works.
3. For $x \in (\tfrac{1}{n + 1}, \tfrac1n]$, $f(x) = \tfrac1n \le \tfrac{2}{n + 1} < 2x$. So $0 \le f(x) < 2x$ for $x > 0$, and $f(x) \to 0 = f(0)$ as $x \to 0^+$: $f$ is continuous at 0. It is integrable by @thm:monotone-integrable.
:::

::: answer chk:ri-properties
1. $\int_0^1 (x^2 - 2x + 1) \, dx = \tfrac13 - 2 \cdot \tfrac12 + 1 = \tfrac13$.
2. On $[0, 1]$, $x(1 - x) = \tfrac14 - (x - \tfrac12)^2 \le \tfrac14$, so $0 \le x^2(1 - x)^2 \le \tfrac1{16}$. The order rule with the constant $\tfrac1{16}$ gives the bound.
3. $\int_2^5 f - \int_3^5 f = \int_2^5 f + \int_5^3 f = \int_2^3 f$.
:::

::: answer chk:ri-mean-value
1. $\int_a^b x \, dx = (b^2 - a^2)/2$ by @exr:ri-integral-x, so $\mu = (a + b)/2$, and $c = (a + b)/2$, the midpoint.
2. $\int_{-1}^1 x^2 \, dx = \tfrac23$, so $\mu = \tfrac13$, and $c^2 = \tfrac13$ gives $c = \pm 1/\sqrt3$.
3. The weight $g(x) = x$ is continuous and at least 0 on $[0, 1]$, and $\int_0^1 x \, dx = \tfrac12$. @prop:ri-weighted-mean-value gives $\int_0^1 x f(x) \, dx = f(c) \cdot \tfrac12$.
:::

::: answer chk:ri-riemann-sums
1. The tags are $\tfrac14$, $\tfrac34$ and $\tfrac32$, with the widths $\tfrac12$, $\tfrac12$ and 1. The sum is $\tfrac1{16} \cdot \tfrac12 + \tfrac9{16} \cdot \tfrac12 + \tfrac94 \cdot 1 = \tfrac{41}{16} = 2.5625$. The integral is $\tfrac83 \approx 2.667$.
2. The widths are $0.1$, $0.4$, $0.1$ and $0.4$, so the mesh is $0.4$. The refinement $\{0, 0.1, 0.3, 0.5, 0.6, 0.8, 1\}$ has the mesh $0.2$.
3. $\frac{n + k}{n^2} = \frac1n \big( 1 + \frac kn \big)$, a Riemann sum of $1 + x$ on $[0, 1]$. The limit is $\int_0^1 (1 + x) \, dx = 1 + \tfrac12 = \tfrac32$.
:::

::: answer chk:ri-not-integrable
1. Each piece contains irrational points, so $m_k = 0$ and $L(f, P) = 0$ for each $P$. The rational points are dense, so $M_k = x_k$, the right end, and $U(f, P_n) = \frac1n \sum_{k=1}^{n} \frac kn = \frac{n + 1}{2n}$. For each $P$, $U(f, P)$ is the upper sum of $x$, which is at least $\tfrac12$. So $U(f) \ge \tfrac12 > 0 = L(f)$, and $f$ is not integrable.
2. Cover $\tfrac1n$ by an open interval of length $\varepsilon/2^{n+1}$. The lengths add up to $\varepsilon/2 < \varepsilon$.
3. The function is discontinuous at each point $\tfrac1n$ and at 0, and continuous elsewhere. This set is countable, so it has measure zero, and the function is integrable.
:::

## Exercises

::: solution exr:ri-sums-by-hand
1. The function increases, so $m_k$ and $M_k$ are the values at the ends. $L(f, P) = 1 \cdot \tfrac12 + 2 \cdot \tfrac12 + 3 \cdot 1 = 4.5$ and $U(f, P) = 2 \cdot \tfrac12 + 3 \cdot \tfrac12 + 5 \cdot 1 = 7.5$.
2. The piece $[0, \tfrac12]$ splits into two pieces of width $\tfrac14$. Its lower term $0.5$ becomes $1 \cdot \tfrac14 + 1.5 \cdot \tfrac14 = 0.625$, and its upper term $1$ becomes $1.5 \cdot \tfrac14 + 2 \cdot \tfrac14 = 0.875$. So $L = 4.625$ and $U = 7.375$: both sums changed, by $0.125$ each. The integral is 6.
3. On the four pieces, $(m_k, M_k)$ is $(\tfrac14, 1)$, $(0, \tfrac14)$, $(0, \tfrac14)$ and $(\tfrac14, 1)$, and each width is $\tfrac12$. So $L = \tfrac12 \cdot \tfrac12 = \tfrac14$ and $U = \tfrac12 \cdot \tfrac52 = \tfrac54$.
:::

::: solution exr:ri-integral-x
1. With $n$ equal pieces of $[0, b]$, the increasing function $x$ has $L_n = \frac bn \sum_{k=0}^{n-1} \frac{kb}{n} = \frac{b^2 (n - 1)}{2n}$ and $U_n = \frac{b^2(n + 1)}{2n}$. The gap $b^2/n$ tends to 0, and both sums tend to $b^2/2$. For $x^2$, the sums of @ex:ri-squares get the factor $b^3$: $L_n = b^3 \frac{(n - 1)(2n - 1)}{6n^2}$ and $U_n = b^3 \frac{(n + 1)(2n + 1)}{6n^2}$, with the gap $b^3/n$ and the limit $b^3/3$.
2. On $[-c, 0]$ the function $x^2$ decreases, and its lower sum for $n$ equal pieces is $\frac cn \sum_{k=0}^{n-1} (\frac{kc}{n})^2$, the lower sum of $x^2$ on $[0, c]$; the upper sums agree in the same way. So the integral is $c^3/3$. The function $x$ increases on $[-c, 0]$, with $L_n = \frac cn \sum_{k=1}^{n} (-\frac{kc}{n}) = -\frac{c^2(n + 1)}{2n}$ and $U_n = -\frac{c^2(n - 1)}{2n}$, so the integral is $-c^2/2$.
3. For each real $a$, $\int_0^a x^2 \, dx = a^3/3$: for $a > 0$ by part 1, for $a = 0$ by the convention, and for $a < 0$ because $\int_0^a x^2 \, dx = -\int_a^0 x^2 \, dx = -|a|^3/3 = a^3/3$. In the same way $\int_0^a x \, dx = a^2/2$. By @eq:ri-additivity-any-order, $\int_a^b = \int_a^0 + \int_0^b = \int_0^b - \int_0^a$, which gives both formulas.
:::

::: solution exr:ri-bounds
1. On $[0, 1]$, $1 \le 1 + x^3 \le 2$, so $1 \le \sqrt{1 + x^3} \le \sqrt2$. The function is continuous, so it is integrable, and @eq:ri-integral-bounds gives the bounds. It increases, so for $\{0, \tfrac12, 1\}$ the lower sum is $\tfrac12 (1 + \sqrt{9/8}) \approx 1.0303$ and the upper sum is $\tfrac12 (\sqrt{9/8} + \sqrt2) \approx 1.2374$. The integral lies in $[1.030, 1.238]$.
2. On $[0, 1]$, $1 \le 1 + x \le 2$, so $\tfrac12 x^2 \le \frac{x^2}{1 + x} \le x^2$. The order rule and @ex:ri-x-squared give $\tfrac16 \le \int_0^1 \frac{x^2}{1 + x} \, dx \le \tfrac13$.
:::

::: solution exr:ri-mean-values
1. $\int_0^3 x^2 \, dx = 9$, so $\mu = 3$. The equation $c^2 = 3$ has one root in $[0, 3]$, $c = \sqrt3$.
2. $\int_0^2 (2x + 1) \, dx = 4 + 2 = 6$, so $\mu = 3$, and $2c + 1 = 3$ gives $c = 1$.
3. $\int_{-1}^2 x^2 \, dx = \frac{8 + 1}{3} = 3$, so $\mu = 1$, and $c^2 = 1$ gives $c = -1$ and $c = 1$, both in $[-1, 2]$.
:::

::: solution exr:ri-change-one-point
Let $h = g - f$, which is 0 except at the points $p_1, \dots, p_m$, and let $B$ bound $|h|$. Let $\eta > 0$, and let $P$ be a partition with $\operatorname{mesh}(P) < \eta$. Each $p_j$ lies in at most two pieces, so at most $2m$ pieces contain one of the points. On the other pieces $h = 0$, so $m_k = M_k = 0$. On each of the at most $2m$ pieces, $-B \le m_k \le M_k \le B$. Hence $U(h, P) \le 2mB\eta$ and $L(h, P) \ge -2mB\eta$. By @thm:riemann-criterion $h$ is integrable, and its integral lies in $[-2mB\eta, 2mB\eta]$ for each $\eta > 0$, so it is 0. By linearity $g = f + h$ is integrable with $\int g = \int f + 0$.
:::

::: solution exr:ri-step-functions
On the piece $[x_{k-1}, x_k]$, the function $s$ differs from the constant $c_k$ at most at the two ends. The constant is integrable with the integral $c_k (x_k - x_{k-1})$ by @ex:ri-constant, so by @exr:ri-change-one-point $s$ is integrable on the piece with the same integral. Additivity (part 2 of @thm:integral-properties), applied $n - 1$ times, gives that $s$ is integrable on $[a, b]$ and that its integral is the sum of the integrals over the pieces.
:::

::: solution exr:ri-abs-integral
1. The function $|f|$ is integrable by part 4 of @thm:integral-properties. Since $-|f| \le f \le |f|$, the order rule and linearity give $-\int |f| \le \int f \le \int |f|$, that is $|\int f| \le \int |f|$.
2. $|f| \le B$, so $\int |f| \le B(b - a)$ by the order rule and @ex:ri-constant. Combine with part 1.
3. $|2D - 1| = 1$ at each point, a constant, which is integrable. If $2D - 1$ were integrable, then by linearity $D = \frac12 \big( (2D - 1) + 1 \big)$ would be integrable, which contradicts @prop:ri-dirichlet.
:::

::: solution exr:ri-odd-even
1. By additivity $f$ is integrable on $[0, c]$ and on $[-c, 0]$. Let $S_n$ be the Riemann sum of $f$ on $[0, c]$ with $n$ equal pieces and the right ends $t_k = kc/n$ as tags. The mirror partition of $[-c, 0]$, with the points $-kc/n$, has the tags $-t_k$, one in each piece, and its Riemann sum is $\sum f(-t_k) \frac cn = -S_n$. Both meshes tend to 0, so by @cor:ri-riemann-sequence, $\int_{-c}^0 f = \lim (-S_n) = -\int_0^c f$. Additivity gives $\int_{-c}^c f = 0$.
2. In the same way the mirror sum is $S_n$, so $\int_{-c}^0 f = \int_0^c f$, and the total is $2 \int_0^c f$.
3. The polynomial $x^5 - 3x^3$ is odd and continuous, so its integral is 0. The function $x^2$ is even, so its integral is $2 \cdot \tfrac83 = \tfrac{16}{3}$. The answer is $\tfrac{16}{3}$.
:::

::: solution exr:ri-sums-compute
1. For $n = 10$: $L = 0.2025$ and $U = 0.3025$. For $n = 100$: $L = 0.245025$ and $U = 0.255025$. For $n = 1000$: $L = 0.24950025$ and $U = 0.25050025$.
2. $L_n = \frac1n \sum_{k=0}^{n-1} \frac{k^3}{n^3} = \frac{1}{n^4} \Big( \frac{(n - 1)n}{2} \Big)^2 = \frac{(n - 1)^2}{4n^2}$, and in the same way $U_n = \frac{(n + 1)^2}{4n^2}$.
3. $U_n - L_n = \frac{(n + 1)^2 - (n - 1)^2}{4n^2} = \frac1n$, and both sums tend to $\tfrac14$. By @cor:ri-sequence-of-partitions the integral is $\tfrac14$. The gap is below $10^{-6}$ when $n > 10^6$, so the least $n$ is $1000001$.
4. The midpoint sums are $0.24875$, $0.2499875$ and $0.249999875$. With the given formula the midpoint sum is $\frac{1}{n^4} \cdot \frac{n^2(2n^2 - 1)}{8} = \frac14 - \frac{1}{8n^2}$, so the error is $\frac{1}{8n^2}$.
:::

::: solution exr:ri-positive
1. If $f(x_0) > 0$ for some $x_0$, then $\int_a^b f > 0$ by @prop:ri-positive-integral. So $f = 0$ everywhere.
2. Let $f(\tfrac12) = 1$ and $f(x) = 0$ elsewhere. By @exr:ri-change-one-point, $\int_0^1 f = 0$.
3. Take $g = f$. Then $f^2$ is continuous and at least 0, with $\int f^2 = 0$, so $f^2 = 0$ by part 1, and $f = 0$.
:::

::: solution exr:ri-limits-of-sums
1. $\sum_{k=1}^{n} \frac{k}{n^2} = \frac1n \sum_{k=1}^{n} \frac kn$, a Riemann sum of $x$ on $[0, 1]$. The limit is $\tfrac12$.
2. $\frac{(n + k)^2}{n^3} = \frac1n \big( 1 + \frac kn \big)^2$, a Riemann sum of $x^2$ on $[1, 2]$ with $n$ equal pieces and right ends as tags. The limit is $\int_1^2 x^2 \, dx = \frac{8 - 1}{3} = \frac73$.
3. $\frac{k(n - k)}{n^3} = \frac1n \cdot \frac kn \big( 1 - \frac kn \big)$, a Riemann sum of $x - x^2$ on $[0, 1]$. The limit is $\tfrac12 - \tfrac13 = \tfrac16$.
:::

::: solution exr:ri-product
For $x, y$ in a piece,
$$ f(x) g(x) - f(y) g(y) = f(x) \big( g(x) - g(y) \big) + g(y) \big( f(x) - f(y) \big) , $$
so $|f(x) g(x) - f(y) g(y)| \le B |g(x) - g(y)| + B |f(x) - f(y)|$. By @lem:ri-oscillation the gap of $fg$ on each piece is at most $B$ times the gap of $g$ plus $B$ times the gap of $f$. Multiply by $\Delta x_k$ and add:
$$ U(fg, P) - L(fg, P) \le B \big( U(g, P) - L(g, P) \big) + B \big( U(f, P) - L(f, P) \big) . $$
Given $\varepsilon > 0$, take a common refinement $P$ with both gaps less than $\varepsilon/(2B)$, with $B > 0$. The gap of $fg$ is then less than $\varepsilon$, and @thm:riemann-criterion applies.
:::

::: solution exr:ri-thomae
Each piece of a partition contains irrational points, where $T = 0$, so $L(T, P) = 0$ for each $P$. Let $\varepsilon > 0$. The points of $[0, 1]$ with $T(x) \ge \varepsilon/2$ are the fractions $p/q$ with $q \le 2/\varepsilon$, a finite set; let $m$ be the count of its points. Take a partition $P$ with $\operatorname{mesh}(P) < \varepsilon/(8m)$. At most $2m$ pieces contain one of these points, and on them $M_k \le 1$; their terms add up to at most $2m \cdot \varepsilon/(8m) = \varepsilon/4$. On the other pieces $M_k \le \varepsilon/2$, and their terms add up to at most $\varepsilon/2$. So $U(T, P) < \varepsilon$. By @thm:riemann-criterion $T$ is integrable, and its integral lies in $[0, \varepsilon)$ for each $\varepsilon > 0$, so it is 0.
:::

::: hint exr:ri-finitely-many-discontinuities
Let $|f| \le B$, and suppose that $f$ is continuous on $(a, b]$. Given $\varepsilon > 0$, take $\eta$ with $0 < \eta < b - a$ and $2B\eta < \varepsilon/2$. On $[a + \eta, b]$ the function is continuous, so it is integrable, and a partition of $[a + \eta, b]$ has a gap less than $\varepsilon/2$. Add the point $a$: the piece $[a, a + \eta]$ adds at most $2B\eta$ to the gap. For a discontinuity at $b$ the argument is the same. In general, cut $[a, b]$ at points between the discontinuities, so that each part has discontinuities only at its ends, and use additivity.
:::

::: hint exr:ri-darboux-mesh
For part 1, choose $P_0$ with $U(f, P_0) < U(f) + \varepsilon/2$, and repeat the comparison of $U(f, P)$ with $U(f, P \cup P_0)$ from the proof of @thm:riemann-sums-converge: for $\operatorname{mesh}(P) < \delta$ it gives $U(f, P) < U(f, P_0) + 2NB\delta$. For part 2, the mesh of $P_n$ tends to 0, so by part 1 $U(f, P_n) \to U(f)$ and $L(f, P_n) \to L(f)$, and the gap tends to $U(f) - L(f)$.
:::

::: solution exr:ri-cauchy-schwarz
1. By @exr:ri-product the functions $f^2$, $fg$ and $g^2$ are integrable. For each real $t$, $(f + tg)^2 \ge 0$, so
$$ 0 \le \int_a^b (f + tg)^2 = \int_a^b f^2 + 2t \int_a^b fg + t^2 \int_a^b g^2 . $$
If $\int g^2 > 0$, this quadratic polynomial in $t$ has no two distinct real roots, so its discriminant is at most 0: $4 (\int fg)^2 - 4 \int f^2 \int g^2 \le 0$. If $\int g^2 = 0$, the expression $\int f^2 + 2t \int fg$ is at least 0 for all $t$, which forces $\int fg = 0$, and the inequality holds.
2. Take $g = 1$ on $[0, 1]$, with $\int_0^1 g^2 = 1$.
:::
