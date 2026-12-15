---
title: Exercises
---

::: exercise exr:ri-sums-by-hand {level=1}
1. Compute $L(f, P)$ and $U(f, P)$ for $f(x) = 2x + 1$ on $[0, 2]$ and $P = \{0, \tfrac12, 1, 2\}$.
2. Add the point $\tfrac14$ to $P$ and compute the two sums again. Which sum changed, and by how much?
3. Compute $L(f, P)$ and $U(f, P)$ for $f(x) = x^2$ on $[-1, 1]$ and $P = \{-1, -\tfrac12, 0, \tfrac12, 1\}$.
:::

::: exercise exr:ri-integral-x {level=1}
Use equal pieces and @cor:ri-sequence-of-partitions.

1. Prove that $\int_0^b x \, dx = b^2/2$ and $\int_0^b x^2 \, dx = b^3/3$ for $b > 0$.
2. Prove that $\int_{-c}^0 x \, dx = -c^2/2$ and $\int_{-c}^0 x^2 \, dx = c^3/3$ for $c > 0$.
3. Deduce with @eq:ri-additivity-any-order that for all real $a$ and $b$,
$$ \int_a^b x \, dx = \frac{b^2 - a^2}{2} , \qquad \int_a^b x^2 \, dx = \frac{b^3 - a^3}{3} . $$
:::

::: exercise exr:ri-bounds {level=1}
1. Show that $1 \le \int_0^1 \sqrt{1 + x^3} \, dx \le \sqrt2$. Then use the partition $\{0, \tfrac12, 1\}$ to find a shorter interval that contains the integral.
2. Show that $\tfrac16 \le \int_0^1 \frac{x^2}{1 + x} \, dx \le \tfrac13$.
:::

::: exercise exr:ri-mean-values {level=1}
Use @exr:ri-integral-x. Find the mean value $\mu$ and all points $c$ of @prop:mean-value-integral for

1. $f(x) = x^2$ on $[0, 3]$;
2. $f(x) = 2x + 1$ on $[0, 2]$;
3. $f(x) = x^2$ on $[-1, 2]$.
:::

::: exercise exr:ri-change-one-point {level=2}
Let $f$ be integrable on $[a, b]$, and let $g$ differ from $f$ at finitely many points of $[a, b]$. Prove that $g$ is integrable and that $\int_a^b g = \int_a^b f$. Start with the function $h = g - f$, which is 0 except at finitely many points.
:::

::: exercise exr:ri-step-functions {level=2}
A function $s$ on $[a, b]$ is a step function when there is a partition $\{x_0, \dots, x_n\}$ of $[a, b]$ and numbers $c_1, \dots, c_n$ with $s(x) = c_k$ for all $x$ in the open piece $(x_{k-1}, x_k)$. Its values at the points $x_k$ are arbitrary. Prove that $s$ is integrable and that
$$ \int_a^b s = \sum_{k=1}^{n} c_k \, (x_k - x_{k-1}) . $$
:::

::: exercise exr:ri-abs-integral {level=2}
Let $f$ be integrable on $[a, b]$.

1. Prove that $\big| \int_a^b f \big| \le \int_a^b |f|$.
2. Deduce that $\big| \int_a^b f \big| \le B(b - a)$ when $|f(x)| \le B$ for all $x$.
3. Let $D$ be Dirichlet's function. Show that $|2D - 1|$ is integrable on $[0, 1]$, but that $2D - 1$ is not.
:::

::: exercise exr:ri-odd-even {level=2}
Let $f$ be integrable on $[-c, c]$ with $c > 0$.

1. If $f$ is odd, that is $f(-x) = -f(x)$ for all $x$, prove that $\int_{-c}^{c} f = 0$. Use mirror images of tagged partitions and @cor:ri-riemann-sequence.
2. If $f$ is even, that is $f(-x) = f(x)$, prove that $\int_{-c}^{c} f = 2\int_0^c f$.
3. Compute $\int_{-2}^{2} (x^5 - 3x^3 + x^2) \, dx$ without an antiderivative of $x^5$ or $x^3$.
:::

::: exercise exr:ri-sums-compute {level=2 compute=true}
Let $f(x) = x^3$ on $[0, 1]$.

1. Run the Go program of @sec:ri-definition, or compute with exact fractions, to find the lower and the upper sum for $n = 10$, $100$ and $1000$ equal pieces.
2. Prove that $L_n = (n - 1)^2/(4n^2)$ and $U_n = (n + 1)^2/(4n^2)$. Use $1^3 + 2^3 + \dots + m^3 = \big( m(m + 1)/2 \big)^2$.
3. Deduce that $\int_0^1 x^3 \, dx = \tfrac14$, and find the least $n$ with $U_n - L_n < 10^{-6}$.
4. Compute the midpoint sums for the same $n$, and guess a formula for their error. Prove it with $\sum_{k=1}^{n} (k - \tfrac12)^3 = n^2(2n^2 - 1)/8$.
:::

::: exercise exr:ri-positive {level=2}
1. Let $f$ be continuous on $[a, b]$ with $f \ge 0$ and $\int_a^b f = 0$. Prove that $f(x) = 0$ for all $x$.
2. Give an integrable $f \ge 0$ on $[0, 1]$ with $\int_0^1 f = 0$ that is not the zero function.
3. Let $f$ be continuous on $[a, b]$, with $\int_a^b f g = 0$ for each continuous function $g$ on $[a, b]$. Prove that $f = 0$.
:::

::: exercise exr:ri-limits-of-sums {level=2}
Write each limit as an integral with @cor:ri-riemann-sequence, and compute it with @exr:ri-integral-x.

1. $\displaystyle \lim_{n \to \infty} \sum_{k=1}^{n} \frac{k}{n^2}$.
2. $\displaystyle \lim_{n \to \infty} \sum_{k=1}^{n} \frac{(n + k)^2}{n^3}$.
3. $\displaystyle \lim_{n \to \infty} \sum_{k=1}^{n} \frac{k(n - k)}{n^3}$.
:::

::: exercise exr:ri-product {level=3}
Let $f$ and $g$ be integrable on $[a, b]$. Prove that the product $fg$ is integrable. Use @lem:ri-oscillation and a bound $B$ with $|f|, |g| \le B$.
:::

::: exercise exr:ri-thomae {level=3}
Let $T$ be Thomae's function on $[0, 1]$: $T(x) = 1/q$ when $x = p/q$ in lowest terms with $q \ge 1$, and $T(x) = 0$ when $x$ is irrational. Prove that $T$ is integrable on $[0, 1]$ with $\int_0^1 T = 0$.
:::

::: exercise exr:ri-finitely-many-discontinuities {level=3}
Let $f$ be bounded on $[a, b]$ and continuous at all points of $[a, b]$ except finitely many. Prove that $f$ is integrable on $[a, b]$. Start with the case of one discontinuity at the end $a$.
:::

::: exercise exr:ri-darboux-mesh {level=3}
Let $f$ be bounded on $[a, b]$.

1. Prove that for each $\varepsilon > 0$ there is a $\delta > 0$ with $U(f, P) < U(f) + \varepsilon$ and $L(f, P) > L(f) - \varepsilon$ for each partition $P$ with $\operatorname{mesh}(P) < \delta$. This is Darboux's theorem.
2. Deduce that $f$ is integrable if and only if $U(f, P_n) - L(f, P_n) \to 0$, where $P_n$ is the partition into $n$ equal pieces.
:::

::: exercise exr:ri-cauchy-schwarz {level=3}
Let $f$ and $g$ be integrable on $[a, b]$.

1. Prove the Cauchy-Schwarz inequality
$$ \Big( \int_a^b f g \Big)^2 \le \int_a^b f^2 \cdot \int_a^b g^2 . $$
2. Deduce that $\big( \int_0^1 f \big)^2 \le \int_0^1 f^2$ for each integrable $f$ on $[0, 1]$.
:::

::: exercise exr:ri-lebesgue-criterion {level=4 source=lebesgue1902}
Prove Lebesgue's criterion (@rem:ri-lebesgue): a bounded function $f$ on $[a, b]$ is integrable if and only if its set of discontinuities has measure zero. Follow these steps.

1. The oscillation of $f$ at $x$ is $\omega(x) = \lim_{\delta \to 0^+} \sup \{ |f(y) - f(z)| : y, z \in [a, b], |y - x| < \delta, |z - x| < \delta \}$. Prove that the limit exists and that $f$ is continuous at $x$ if and only if $\omega(x) = 0$.
2. For $\varepsilon > 0$ let $D_\varepsilon = \{ x : \omega(x) \ge \varepsilon \}$. Prove that the set of discontinuities is the union of the sets $D_{1/m}$, and that a countable union of sets of measure zero has measure zero.
3. Suppose that $f$ is integrable. Show that the pieces of a partition $P$ whose interior meets $D_{1/m}$ have a total width at most $m \, (U(f, P) - L(f, P))$, and deduce that $D_{1/m}$ has measure zero.
4. Suppose that the set of discontinuities has measure zero. Prove that $D_\varepsilon$ is closed, and that a closed bounded set of measure zero can be covered by finitely many open intervals of total length less than any given $\eta > 0$. Use @thm:bolzano-weierstrass.
5. Build a partition whose pieces either lie in these finitely many intervals or have an oscillation less than $2\varepsilon$, and conclude with @thm:riemann-criterion.
:::

## Talk about it

- At school the integral of $f$ is "the change of an antiderivative". Discuss with a partner what the definition of this chapter adds, and give a function that has an integral but that you cannot integrate by the school rule.
- Explain to a friend, with @fig:ri-refinement, why a new point of a partition can only lower the upper sum, and why this makes each lower sum smaller than each upper sum.
- The definition of Darboux uses infima and suprema, and the definition of Riemann uses values at tags. Discuss which is easier for a proof and which is easier for a computer, and what @thm:riemann-sums-converge says about the choice.
- A function with infinitely many jumps can be integrable, but Dirichlet's function is not. Discuss with @rem:ri-lebesgue what makes the difference, and whether the size of a set can be measured by intervals.
- A small project: write a program that computes Riemann sums of $\sqrt{x}$ on $[0, 1]$ with $n$ equal pieces and left ends, right ends and midpoints as tags, for $n = 10, 100, 1000, 10000$. The integral is $\tfrac23$, as Chapter 11 shows. Plot the error of each sum against $n$ on a logarithmic scale, and compare the slopes with those for $x^2$.
