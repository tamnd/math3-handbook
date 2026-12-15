---
title: Solutions
---

## Check yourself

::: answer chk:ftc-integral-function
1. By linearity, $F(x) = 2 \int_0^x t \, dt + \int_0^x 1 \, dt = x^2 + x$.
2. For $x \le 1$, $F(x) = x$. For $x > 1$, $F(x) = 1 + 3(x - 1) = 3x - 2$. The bound is $|f| \le 3$, and $B = 3$ is the smallest, since $F$ has the slope 3 on $[1, 2]$.
3. No. Dirichlet's function is not integrable on $[0, x]$ for $x > 0$ (@prop:ri-dirichlet), so $\int_0^x D$ has no meaning. A bounded function need not have an integral function.
:::

::: answer chk:ftc-first
1. $F'(x) = (1 + x^2)^5$, by @cor:ftc-continuous.
2. $G(x) = -\int_3^x \frac{dt}{1 + t^4}$, so $G'(x) = -\frac{1}{1 + x^4}$.
3. $F(x) = |x| - 1$. It is differentiable at each $x \ne 0$, with $F'(x) = -1$ for $x < 0$ and $F'(x) = 1$ for $x > 0$, one-sided at $\pm 1$. At 0 the left derivative is $-1$ and the right derivative is $1$, so $F'(0)$ does not exist. The function $f$ is continuous at each $x \ne 0$, as the first form needs.
:::

::: answer chk:ftc-second
1. $\big[ x^3 - 2x^2 + x \big]_0^2 = 8 - 8 + 2 = 2$, and $\big[ 2 \sqrt x \big]_1^9 = 6 - 2 = 4$.
2. The antiderivatives on $\mathbb{R}$ are $x^2 + C$, by @prop:antiderivatives-differ-by-constant. The condition $1 + C = 5$ gives $x^2 + 4$.
3. The function $x^{-1/3}$ is not defined at 0 and it is unbounded near 0, so it is not integrable on $[-1, 1]$. The function $\tfrac32 x^{2/3}$ is not differentiable at 0, since its difference quotient $\tfrac32 h^{-1/3}$ is unbounded. Chapter 12 gives the integral a meaning as an improper integral.
:::

::: answer chk:ftc-parts
1. Take $f(x) = x$ and $g(x) = -(1 - x)^4/4$. Then $\int_0^1 x (1 - x)^3 \, dx = \big[ -\tfrac14 x (1 - x)^4 \big]_0^1 + \tfrac14 \int_0^1 (1 - x)^4 \, dx = \tfrac14 \cdot \tfrac15 = \tfrac{1}{20}$.
2. $I_4 = \tfrac89 \, I_3 = \tfrac89 \cdot \tfrac{16}{35} = \tfrac{128}{315}$.
3. The term $[fg]_a^b = f(b) g(b) - f(a) g(a)$ is 0.
:::

::: answer chk:ftc-substitution
1. With $g(x) = 1 + x^3$ and $f(u) = u^4/3$: $\int_1^2 \frac{u^4}{3} \, du = \frac{32 - 1}{15} = \frac{31}{15}$.
2. With $c = 2$, $d = 1$: $\frac12 \int_1^3 u^5 \, du = \frac{729 - 1}{12} = \frac{182}{3}$.
3. With $g(x) = -x$ on $[-c, c]$, @thm:substitution gives $\int_{-c}^{c} f(-x) \cdot (-1) \, dx = \int_{c}^{-c} f(u) \, du = -\int_{-c}^{c} f$. The left side is $\int_{-c}^c f(x) \, dx$, since $-f(-x) = f(x)$. So the integral equals its own negative, and it is 0.
:::

::: answer chk:ftc-logarithm
1. $\ell(12) = \ell(2^2 \cdot 3) = 2 \ell(2) + \ell(3)$, and $\ell(\tfrac89) = 3 \ell(2) - 2 \ell(3)$.
2. By the chain rule, $\frac{2x}{x^2 + 1}$.
3. $\ell(4) = 2 \ell(2)$, and the row $n = 1000$ gives $1.385794 < \ell(4) < 1.386794$, an interval of length $0.001$.
:::

## Exercises

::: solution exr:ftc-antiderivatives
1. $\big[ \tfrac{x^3}{3} + x \big]_{-1}^{2} = \tfrac{14}{3} - \big( -\tfrac43 \big) = 6$.
2. $\big[ \tfrac{(x - 2)^3}{3} \big]_0^4 = \tfrac83 + \tfrac83 = \tfrac{16}{3}$.
3. $\big[ \tfrac34 x^{4/3} \big]_1^8 = \tfrac34 (16 - 1) = \tfrac{45}{4}$.
4. $\big[ 2 \sqrt x + \tfrac{x^2}{2} \big]_1^4 = (4 + 8) - \big( 2 + \tfrac12 \big) = \tfrac{19}{2}$.
5. $\int_1^2 (1 - x^{-2}) \, dx = \big[ x + \tfrac1x \big]_1^2 = \tfrac52 - 2 = \tfrac12$.
6. $G(x) = x^3 - 2x + C$ with $1 - 2 + C = 4$, so $G(x) = x^3 - 2x + 5$.
:::

::: solution exr:ftc-derivatives-of-integrals
1. $\sqrt{1 + x^4}$.
2. $-\frac{x^3}{1 + x^2}$.
3. $\frac{3x^2}{1 + x^6}$, by the chain rule.
4. Let $F(u) = \int_0^u \sqrt{1 + t^2} \, dt$. The function is $F(x) - F(-x)$, with the derivative $\sqrt{1 + x^2} + \sqrt{1 + x^2} = 2 \sqrt{1 + x^2}$.
:::

::: solution exr:ftc-parts-practice
1. With $g(x) = -(1 - x)^3/3$: $\int_0^1 x^2 (1 - x)^2 = \tfrac23 \int_0^1 x (1 - x)^3$, since the boundary term is 0. By @chk:ftc-parts this is $\tfrac23 \cdot \tfrac1{20} = \tfrac1{30}$. Expanding: $\int_0^1 (x^2 - 2x^3 + x^4) = \tfrac13 - \tfrac12 + \tfrac15 = \tfrac1{30}$.
2. With $f(x) = x$ and $g(x) = -\tfrac23 (1 - x)^{3/2}$: $\big[ -\tfrac23 x (1 - x)^{3/2} \big]_0^1 + \tfrac23 \int_0^1 (1 - x)^{3/2} \, dx = \tfrac23 \cdot \tfrac25 = \tfrac{4}{15}$. The function $g$ has the left derivative $\sqrt{1 - x} = 0$ at 1, so the rule applies on $[0, 1]$.
3. With $f(x) = x$ and $g(x) = (x - 1)^6/6$: $\big[ \tfrac{x (x - 1)^6}{6} \big]_1^2 - \int_1^2 \tfrac{(x - 1)^6}{6} \, dx = \tfrac13 - \tfrac1{42} = \tfrac{13}{42}$.
4. Integrate by parts twice: $\int_a^b f g'' = [f g']_a^b - \int_a^b f' g'$ and $\int_a^b f' g' = [f' g]_a^b - \int_a^b f'' g$.
:::

::: solution exr:ftc-substitution-practice
1. $u = x^2 + 1$: $\frac12 \int_1^5 u^{-2} \, du = \frac12 \big( 1 - \frac15 \big) = \frac25$.
2. $u = 3x + 1$: $\frac13 \int_1^4 \sqrt u \, du = \frac13 \cdot \frac23 (8 - 1) = \frac{14}{9}$.
3. $u = 1 + \sqrt x$, with $u' = \frac{1}{2 \sqrt x}$: $2 \int_2^3 u^{-2} \, du = 2 \big( \frac12 - \frac13 \big) = \frac13$.
4. The integrand is odd, so the integral is 0 by @chk:ftc-substitution.
:::

::: solution exr:ftc-variable-limits
1. Let $F(u) = \int_0^u f$, which has $F' = f$ on $\mathbb{R}$. Then $G(x) = F(x^2) - F(x)$, and the chain rule gives $G'(x) = 2x f(x^2) - f(x)$.
2. $G(x) = \frac{x^4 - x^2}{2}$, so $G'(x) = 2x^3 - x = 2x \cdot x^2 - x$.
3. $H'(x) = \frac{2}{1 + 4x^2} - \frac{1}{1 + x^2} = \frac{1 - 2x^2}{(1 + 4x^2)(1 + x^2)}$. This is positive for $x < 1/\sqrt2$ and negative for $x > 1/\sqrt2$, so $H$ increases and then decreases, with the largest value at $1/\sqrt2$ (@prop:derivative-sign-monotone). On $[x, 2x]$ the integrand is at most $\frac{1}{1 + x^2}$, and the interval has the length $x$.
:::

::: solution exr:ftc-jumps
1. Let $\varepsilon > 0$, and take $\delta > 0$ with $|f(t) - f(c^+)| < \varepsilon$ for $c < t < c + \delta$. For $0 < h < \delta$, as in @eq:ftc-quotient,
$$ \frac{F(c + h) - F(c)}{h} - f(c^+) = \frac1h \int_c^{c + h} \big( f(t) - f(c^+) \big) \, dt . $$
The value of the integrand at $t = c$ does not change the integral (@exr:ri-change-one-point), so the right side is at most $\varepsilon$ in absolute value. The left derivative is the same argument with $h < 0$.
2. A function is differentiable at an inner point if and only if both one-sided derivatives exist and are equal. In @fig:ftc-chain they are $1.5$ and $0.5$. In @ex:ftc-one-point both one-sided limits of $f$ at 0 are 0, so $F'(0) = 0$ although $f(0) = 1$.
:::

::: solution exr:ftc-needs-integrable
1. $\big| G(h)/h \big| = |h \sin(1/h^2)| \le |h|$, so $G'(0) = 0$. For $x \ne 0$, $G'(x) = 2x \sin(1/x^2) - \frac2x \cos(1/x^2)$.
2. At $x_n = 1/\sqrt{2\pi n}$, $\sin(1/x_n^2) = 0$ and $\cos(1/x_n^2) = 1$, so $G'(x_n) = -2 \sqrt{2\pi n}$, which is unbounded.
3. An unbounded function is not integrable, so the hypothesis of @thm:ftc-second fails. The left side of @eq:ftc-second has no meaning.
4. A continuous $f$ is integrable (@thm:continuous-integrable), so @thm:ftc-second applies to $G$.
:::

::: solution exr:ftc-beta
1. Take $f(x) = (1 - x)^n$ and $g(x) = \frac{x^{m+1}}{m + 1}$. The boundary term is 0 at both ends, and $f'(x) = -n (1 - x)^{n-1}$.
2. Apply part 1 $n$ times: $B(m, n) = \frac{n (n - 1) \cdots 1}{(m + 1)(m + 2) \cdots (m + n)} B(m + n, 0) = \frac{n! \, m!}{(m + n)!} \cdot \frac{1}{m + n + 1}$.
3. $B(1, 4) = \frac{1 \cdot 24}{720} = \frac1{30}$ and $B(1, 3) = \frac{6}{120} = \frac1{20}$.
:::

::: solution exr:ftc-wallis-integrals
1. For $n = 0$ both sides are 1. The quotient of the formula for $n$ and for $n - 1$ is $\frac{4 n^2}{(2n)(2n + 1)} = \frac{2n}{2n + 1}$, which is the factor in $(2n + 1) I_n = 2n I_{n-1}$.
2. $(1 - x^2)^n = \sum_{k=0}^{n} \binom{n}{k} (-1)^k x^{2k}$, and $\int_0^1 x^{2k} \, dx = \frac{1}{2k + 1}$.
3. On $[0, 1]$, $0 \le 1 - x^2 \le 1$, so $(1 - x^2)^n \le (1 - x^2)^{n-1}$, and the order property gives $I_n \le I_{n-1}$. Also $(1 - x^2)^n \ge (1 - x)^n$, and $\int_0^1 (1 - x)^n \, dx = \frac{1}{n + 1}$.
:::

::: solution exr:ftc-functional-equation
Let $F(x) = \int_0^x f$. Then $F(0) = 0$, so $f(0) = 0$. For $x > 0$, $f > 0$ on $(0, x]$, so $F(x) > 0$ (@prop:ri-positive-integral). Then $f = \sqrt{2F}$ on $(0, \infty)$, and the chain rule with $F' = f$ (@cor:ftc-continuous) shows that $f$ is differentiable there. Differentiate $f^2 = 2F$: $2 f f' = 2 f$, so $f' = 1$ on $(0, \infty)$. By @prop:zero-derivative-constant, $f(x) - x$ is constant on $(0, \infty)$, and continuity at 0 gives the constant $f(0) = 0$. So $f(x) = x$, and this function satisfies the equation.
:::

::: solution exr:ftc-log-rules
1. Let $r = p/q$ with $q \ge 1$. By @prop:ftc-log-properties, $q \, \ell(x^{p/q}) = \ell\big( (x^{p/q})^q \big) = \ell(x^p) = p \, \ell(x)$.
2. For $x > 1$, $\frac1x \le \frac1t \le 1$ on $[1, x]$, so $\frac{x - 1}{x} \le \ell(x) \le x - 1$. For $0 < x < 1$, $1 \le \frac1t \le \frac1x$ on $[x, 1]$, so $1 - x \le -\ell(x) \le \frac{1 - x}{x}$, which is the same pair of bounds. The functions $1 - 1/t$ and $1/t - 1/x$ are continuous, not identically 0 and of one sign on the interval, so the inequalities are strict for $x \ne 1$ (@prop:ri-positive-integral).
3. For $x > 1$, $0 < \ell(x) = 2 \ell(\sqrt x) \le 2 (\sqrt x - 1) < 2 \sqrt x$, so $0 < \ell(x)/x < 2/\sqrt x \to 0$.
4. Apply part 2 to $x^{1/n}$ and use $\ell(x^{1/n}) = \ell(x)/n$. For $x = 2$ and $n = 10$ the bounds are $0.669670$ and $0.717735$.
:::

::: solution exr:ftc-log-two
1. The gap is $\frac{1}{2n}$, so $n > 500000$ is needed.
2. Let $H_m = 1 + \frac12 + \dots + \frac1m$. The right side is $H_{2n} - 2 \big( \frac12 + \frac14 + \dots + \frac1{2n} \big) = H_{2n} - H_n$, which is the left side.
3. Let $S_m$ be the partial sums of the series. By part 2, $S_{2n}$ is the lower sum, so $S_{2n} \to \ell(2)$ by @cor:ri-sequence-of-partitions. Also $S_{2n+1} = S_{2n} + \frac{1}{2n + 1} \to \ell(2)$. So $S_m \to \ell(2)$.
:::

::: solution exr:ftc-mean-value-link
1. The integral function $F$ is continuous on $[a, b]$ and differentiable with $F' = f$ (@cor:ftc-continuous). The mean value theorem gives $c \in (a, b)$ with $F(b) - F(a) = f(c)(b - a)$, and $F(b) - F(a) = \int_a^b f$.
2. By @thm:ftc-second, $G(b) - G(a) = \int_a^b G'$, and @prop:mean-value-integral gives $c \in [a, b]$ with $\int_a^b G' = G'(c)(b - a)$. This proves the mean value theorem for functions with a continuous derivative, with $c$ in the closed interval.
:::

::: solution exr:ftc-log-characterization
1. $h(1) = h(1 \cdot 1) = 2 h(1)$.
2. For $x > 0$ and $x + k > 0$, $h(x + k) = h\big( x (1 + k/x) \big) = h(x) + h(1 + k/x)$. So
$$ \frac{h(x + k) - h(x)}{k} = \frac1x \cdot \frac{h(1 + k/x) - h(1)}{k/x} \to \frac{h'(1)}{x} $$
as $k \to 0$.
3. The function $h - h'(1) \ell$ has the derivative 0 on $(0, \infty)$ and the value 0 at 1. By @prop:zero-derivative-constant it is 0.
:::

::: solution exr:ftc-riemann-lebesgue
1. On a piece $(x_{k-1}, x_k)$ where $s = c_k$, $\big| \int_{x_{k-1}}^{x_k} c_k \sin(\lambda x) \, dx \big| = |c_k| \, \frac{|\cos(\lambda x_{k-1}) - \cos(\lambda x_k)|}{\lambda} \le \frac{2|c_k|}{\lambda}$. The values at the points $x_k$ do not change the integral. So $\big| \int_a^b s(x) \sin(\lambda x) \, dx \big| \le \frac{2}{\lambda} \sum_k |c_k| \to 0$.
2. Let $\varepsilon > 0$. By @thm:riemann-criterion there is a partition $P$ with $\int_a^b f - L(f, P) < \varepsilon/2$. Let $s = m_k$ on the open pieces and let $s(x_k)$ be the smaller of the values on the two neighbouring pieces. Then $s \le f$ and $\int_a^b s = L(f, P)$ (@exr:ri-step-functions). The product $f(x) \sin(\lambda x)$ is integrable by @exr:ri-product. By @exr:ri-abs-integral,
$$ \Big| \int_a^b f(x) \sin(\lambda x) \, dx \Big| \le \int_a^b (f - s) + \Big| \int_a^b s(x) \sin(\lambda x) \, dx \Big| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} $$
for all large $\lambda$, by part 1.
:::

::: solution exr:ftc-young
1. The region under the graph of $f$ over $[0, a]$ has the area $\int_0^a f$. The region to the left of the graph over $[0, b]$ on the vertical axis has the area $\int_0^b f^{-1}$, since the graph of $f^{-1}$ is the graph of $f$ reflected in the line $y = x$. Together the two regions cover the rectangle $[0, a] \times [0, b]$. If $b = f(a)$ they fill it exactly, and otherwise one of them sticks out of it.
2. The inverse $f^{-1}$ is continuous (Chapter 6). By @thm:substitution with $g = f$ on $[0, a]$, and then by parts,
$$ \int_0^{f(a)} f^{-1}(y) \, dy = \int_0^a f^{-1}\big( f(x) \big) f'(x) \, dx = \int_0^a x f'(x) \, dx = a f(a) - \int_0^a f . $$
3. Let $b > f(a)$. For $y > f(a)$, $f^{-1}(y) > a$, so $\int_{f(a)}^{b} f^{-1} > a (b - f(a))$ by @prop:ri-positive-integral. With part 2, $\int_0^a f + \int_0^b f^{-1} > a f(a) + a (b - f(a)) = ab$. For $b < f(a)$, $f^{-1}(y) < a$ on $(b, f(a))$, so $\int_b^{f(a)} f^{-1} < a (f(a) - b)$, and $\int_0^a f + \int_0^b f^{-1} = a f(a) - \int_b^{f(a)} f^{-1} > ab$.
4. If $p \ge 2$, take $f(x) = x^{p-1}$, which has a continuous derivative on $[0, \infty)$. Its inverse is $y^{1/(p-1)} = y^{q-1}$, since $(p - 1)(q - 1) = 1$. Then $\int_0^a f = a^p/p$ and $\int_0^b f^{-1} = b^q/q$. If $1 < p < 2$, then $q > 2$, and the same argument with $f(y) = y^{q-1}$ and the roles of $a$ and $b$ exchanged gives the result.
:::

::: solution exr:ftc-taylor-integral
1. For $n = 0$ the formula is $f(x) = f(a) + \int_a^x f'$, which is @thm:ftc-second. For the step from $n - 1$ to $n$, integrate the remainder $\frac{1}{(n-1)!} \int_a^x (x - t)^{n-1} f^{(n)}(t) \, dt$ by parts, with the antiderivative $-\frac{(x - t)^n}{n!}$ of $\frac{(x - t)^{n-1}}{(n-1)!}$ in $t$. The boundary term is $\frac{f^{(n)}(a)}{n!} (x - a)^n$, and the new integral is the remainder for $n$.
2. For $x > a$, $\big| \frac{1}{n!} \int_a^x (x - t)^n f^{(n+1)}(t) \, dt \big| \le \frac{M}{n!} \int_a^x (x - t)^n \, dt = \frac{M (x - a)^{n+1}}{(n + 1)!}$. The case $x < a$ is the same with the orientation convention. This is the bound that the Lagrange form of the remainder in Chapter 9 gives.
:::

::: solution exr:ftc-integral-inequality
1. $f(x) = \int_0^x f'$, and Cauchy-Schwarz with $g = 1$ on $[0, x]$ gives $f(x)^2 \le x \int_0^x f'^2 \le x \int_0^1 f'^2$.
2. Integrate the inequality of part 1 over $[0, 1]$: $\int_0^1 f^2 \le \int_0^1 x \, dx \cdot \int_0^1 f'^2 = \frac12 \int_0^1 f'^2$.
3. For $f(x) = x$: $\frac13 \le \frac12 \cdot 1$. For $f(x) = 2x - x^2$: $\int_0^1 f^2 = \frac{8}{15}$ and $\int_0^1 f'^2 = \int_0^1 4(1 - x)^2 = \frac43$, so $\frac{8}{15} \le \frac23$.
:::

::: hint exr:ftc-volterra
1. The total length is $\sum_{k \ge 1} 2^{k-1} 4^{-k} = \frac14 \sum_{k \ge 0} 2^{-k} = \frac12$. After step $k$ each remaining interval has a length below $2^{-k}$, so no interval survives all steps.
2. On a removed interval of length at most $\frac14$, $|k'(x)| = |2x \sin(1/x) - \cos(1/x)| \le 2 \cdot \frac18 + 1 < 3$. At $\gamma$ the derivative of $k(x - \alpha)$ is 0, which matches the constant part.
3. $|V(x) - V(c)|/|x - c| \le |x - c|$.
4. A piece with a point of $C$ inside contains an end of a removed interval inside it, say $\alpha$, and $k'(x - \alpha) = 2(x - \alpha) \sin \frac{1}{x - \alpha} - \cos \frac{1}{x - \alpha}$ takes values close to $-1$ and $1$ at points close to $\alpha$.
5. $U - L \ge 1 \cdot \big( 1 - \frac12 \big)$.
:::
