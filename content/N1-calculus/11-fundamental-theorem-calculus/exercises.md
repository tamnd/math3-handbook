---
title: Exercises
---

::: exercise exr:ftc-antiderivatives {level=1}
Compute the integrals with antiderivatives.

1. $\int_{-1}^{2} (x^2 + 1) \, dx$
2. $\int_0^4 (x - 2)^2 \, dx$
3. $\int_1^8 x^{1/3} \, dx$
4. $\int_1^4 \Big( \frac{1}{\sqrt x} + x \Big) \, dx$
5. $\int_1^2 \frac{x^2 - 1}{x^2} \, dx$
6. Find the antiderivative $G$ of $3x^2 - 2$ on $\mathbb{R}$ with $G(1) = 4$.
:::

::: exercise exr:ftc-derivatives-of-integrals {level=1}
Find the derivatives of the functions. Do not compute the integrals.

1. $\int_0^x \sqrt{1 + t^4} \, dt$
2. $\int_x^2 \frac{t^3}{1 + t^2} \, dt$
3. $\int_0^{x^3} \frac{dt}{1 + t^2}$
4. $\int_{-x}^{x} \sqrt{1 + t^2} \, dt$
:::

::: exercise exr:ftc-parts-practice {level=1}
1. Compute $\int_0^1 x^2 (1 - x)^2 \, dx$ by parts twice, and check the result by expanding the product.
2. Compute $\int_0^1 x \sqrt{1 - x} \, dx$ by parts.
3. Compute $\int_1^2 x (x - 1)^5 \, dx$ by parts.
4. Let $f$ and $g$ be of class $C^2$ on an open interval that contains $[a, b]$. Prove that
$$ \int_a^b f g'' = \big[ f g' - f' g \big]_a^b + \int_a^b f'' g . $$
:::

::: exercise exr:ftc-substitution-practice {level=1}
Compute the integrals by substitution.

1. $\int_0^2 \frac{x}{(x^2 + 1)^2} \, dx$
2. $\int_0^1 \sqrt{3x + 1} \, dx$
3. $\int_1^4 \frac{dx}{\sqrt{x} \, (1 + \sqrt{x})^2}$
4. $\int_{-2}^{2} x^3 (4 + x^2)^7 \, dx$
:::

::: exercise exr:ftc-variable-limits {level=2}
1. Let $f$ be continuous on $\mathbb{R}$ and $G(x) = \int_x^{x^2} f(t) \, dt$. Prove that $G'(x) = 2x \, f(x^2) - f(x)$.
2. Check the formula for $f(t) = t$ by computing $G$.
3. Let $H(x) = \int_x^{2x} \frac{dt}{1 + t^2}$ for $x > 0$. Find $H'$, show that $H$ has its largest value at $x = 1/\sqrt2$, and show that $H(x) \le x/(1 + x^2)$.
:::

::: exercise exr:ftc-jumps {level=2}
Let $f$ be integrable on $[a, b]$, let $a < c < b$, and let the one-sided limits $f(c^-) = \lim_{t \to c^-} f(t)$ and $f(c^+) = \lim_{t \to c^+} f(t)$ exist. Let $F$ be the integral function of $f$.

1. Prove that $F$ has the right derivative $f(c^+)$ and the left derivative $f(c^-)$ at $c$.
2. Deduce that $F$ is differentiable at $c$ if and only if $f(c^-) = f(c^+)$. Compare with @ex:ftc-one-point and @fig:ftc-chain.
:::

::: exercise exr:ftc-needs-integrable {level=2}
Let $G(x) = x^2 \sin(1/x^2)$ for $x \ne 0$ and $G(0) = 0$, with $\sin$ and $\cos$ as in Chapter 16.

1. Prove that $G$ is differentiable on $\mathbb{R}$ with $G'(0) = 0$, and compute $G'(x)$ for $x \ne 0$.
2. Show that $G'$ is unbounded on $[0, 1]$. Use the points $x_n = 1/\sqrt{2\pi n}$.
3. Explain why @thm:ftc-second does not apply to $G$ on $[0, 1]$, although $G$ is an antiderivative of $G'$ there.
4. Explain why this cannot happen for a continuous function: if $f$ is continuous on $[a, b]$ and $G$ is an antiderivative of $f$ on $[a, b]$, then $\int_a^b f = [G]_a^b$.
:::

::: exercise exr:ftc-beta {level=2}
For integers $m, n \ge 0$ let $B(m, n) = \int_0^1 x^m (1 - x)^n \, dx$.

1. Prove that $B(m, n) = \frac{n}{m + 1} B(m + 1, n - 1)$ for $n \ge 1$.
2. Deduce that $B(m, n) = \frac{m! \, n!}{(m + n + 1)!}$.
3. Check the values $\tfrac1{30}$ of @ex:ftc-parts-polynomial and $\tfrac1{20}$ of @chk:ftc-parts.
:::

::: exercise exr:ftc-wallis-integrals {level=2}
Let $I_n = \int_0^1 (1 - x^2)^n \, dx$ as in @ex:ftc-parts-recursion.

1. Prove by induction that $I_n = \frac{2^{2n} (n!)^2}{(2n + 1)!}$.
2. Expand $(1 - x^2)^n$ by the binomial theorem and deduce the identity
$$ \sum_{k=0}^{n} \binom{n}{k} \frac{(-1)^k}{2k + 1} = \frac{2^{2n} (n!)^2}{(2n + 1)!} . $$
3. Prove without the formula, by the order property of @thm:integral-properties, that $I_n$ decreases in $n$ and that $I_n \ge \frac{1}{n + 1}$. Use $1 - x^2 \ge 1 - x$ on $[0, 1]$.
:::

::: exercise exr:ftc-functional-equation {level=2}
Find all continuous functions $f$ on $[0, \infty)$ with $f(x) > 0$ for $x > 0$ and
$$ f(x)^2 = 2 \int_0^x f(t) \, dt \qquad\text{for all } x \ge 0 . $$
Show first that $f$ is differentiable on $(0, \infty)$.
:::

::: exercise exr:ftc-log-rules {level=2}
Let $\ell$ be the function of @eq:ftc-log.

1. Prove that $\ell(x^r) = r \, \ell(x)$ for $x > 0$ and each rational number $r$.
2. Prove that $1 - \frac1x \le \ell(x) \le x - 1$ for $x > 0$, with equality only at $x = 1$.
3. Prove that $\ell(x)/x \to 0$ as $x \to \infty$. Use $\ell(x) = 2 \, \ell(\sqrt x)$.
4. Prove that $n \big( 1 - x^{-1/n} \big) \le \ell(x) \le n \big( x^{1/n} - 1 \big)$ for $x > 0$ and $n \ge 1$, and compute the two bounds for $x = 2$ and $n = 10$.
:::

::: exercise exr:ftc-log-two {level=2 compute=true}
1. Run the program of @sec:ftc-logarithm, or write your own, and reproduce the table of lower and upper sums for $\ell(2)$. How large must $n$ be for the gap to be below $10^{-6}$?
2. Prove that the lower sum with $n$ pieces satisfies
$$ \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} = 1 - \frac12 + \frac13 - \frac14 + \dots - \frac{1}{2n} . $$
3. Deduce that the alternating harmonic series $\sum_{k \ge 1} (-1)^{k+1}/k$ of Chapter 4 has the sum $\ell(2)$.
:::

::: exercise exr:ftc-mean-value-link {level=2}
1. Let $f$ be continuous on $[a, b]$. Apply the mean value theorem (@thm:mean-value) to the integral function of $f$ and obtain a point $c$ in the open interval $(a, b)$ with $\int_a^b f = f(c)(b - a)$. Compare with @prop:mean-value-integral.
2. Let $G$ be differentiable on $[a, b]$ with a continuous derivative. Use @thm:ftc-second and @prop:mean-value-integral to prove that $G(b) - G(a) = G'(c)(b - a)$ for some $c \in [a, b]$.
:::

::: exercise exr:ftc-log-characterization {level=2}
Let $h : (0, \infty) \to \mathbb{R}$ satisfy $h(xy) = h(x) + h(y)$ for all $x, y > 0$, and let $h$ be differentiable at 1.

1. Prove that $h(1) = 0$.
2. Prove that $h$ is differentiable at each $x > 0$, with $h'(x) = h'(1)/x$. Write $h(x + k) - h(x) = h(1 + k/x)$.
3. Deduce that $h = h'(1) \, \ell$.
:::

::: exercise exr:ftc-riemann-lebesgue {level=3}
Use the functions $\sin$ and $\cos$ of Chapter 16, with $\cos' = -\sin$ and $|\sin|, |\cos| \le 1$.

1. Let $s$ be a step function on $[a, b]$ (@exr:ri-step-functions). Prove that $\int_a^b s(x) \sin(\lambda x) \, dx \to 0$ as $\lambda \to \infty$.
2. Let $f$ be integrable on $[a, b]$. Prove that $\int_a^b f(x) \sin(\lambda x) \, dx \to 0$ as $\lambda \to \infty$. Take a partition $P$ with $\int_a^b f - L(f, P) < \varepsilon$, and a step function $s \le f$ with $\int_a^b s = L(f, P)$.
:::

::: exercise exr:ftc-young {level=3}
Let $f$ be continuous and strictly increasing on $[0, \infty)$, with $f(0) = 0$ and $f(x) \to \infty$ as $x \to \infty$. Let $f^{-1}$ be its inverse on $[0, \infty)$.

1. Draw the graph of $f$, the rectangle $[0, a] \times [0, b]$, and the regions whose areas are $\int_0^a f$ and $\int_0^b f^{-1}$. Explain with the picture why $ab \le \int_0^a f + \int_0^b f^{-1}$.
2. Let $f$ also be differentiable with a continuous derivative. Prove that $\int_0^a f + \int_0^{f(a)} f^{-1} = a f(a)$ with the substitution $y = f(x)$ and integration by parts.
3. Prove Young's inequality $ab \le \int_0^a f + \int_0^b f^{-1}$ for all $a, b \ge 0$ under the hypothesis of part 2, with equality only for $b = f(a)$.
4. Let $p, q > 1$ with $\frac1p + \frac1q = 1$. Deduce that $ab \le \frac{a^p}{p} + \frac{b^q}{q}$ for $a, b \ge 0$.
:::

::: exercise exr:ftc-taylor-integral {level=3}
Let $f$ be of class $C^{n+1}$ on an open interval that contains $[a, x]$.

1. Prove by induction on $n$, with integration by parts, that
$$ f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (x - a)^k + \frac{1}{n!} \int_a^x (x - t)^n f^{(n+1)}(t) \, dt . $$
2. Let $|f^{(n+1)}| \le M$ on $[a, x]$. Prove that the last term is at most $M (x - a)^{n+1}/(n+1)!$ in absolute value, and compare with the remainder of Chapter 9.
:::

::: exercise exr:ftc-integral-inequality {level=3}
Let $f$ be differentiable on $[0, 1]$ with a continuous derivative, and let $f(0) = 0$.

1. Use @thm:ftc-second and @exr:ri-cauchy-schwarz to prove that $f(x)^2 \le x \int_0^1 f'^2$ for $x \in [0, 1]$.
2. Deduce that $\int_0^1 f^2 \le \frac12 \int_0^1 f'^2$.
3. Compute both sides for $f(x) = x$ and for $f(x) = x(2 - x)$.
:::

::: exercise exr:ftc-volterra {level=4 source=oconnor2013v}
In 1881 Vito Volterra, then a student at Pisa, built a function $V$ on $[0, 1]$ that is differentiable, with a bounded derivative $V'$ that is not integrable. Follow the outline.

1. Build a fat Cantor set $C$. From $[0, 1]$ remove the open middle interval of length $\tfrac14$. From each of the two closed intervals that remain, remove the open middle interval of length $\tfrac1{16}$. At step $k$ remove $2^{k-1}$ open intervals of length $4^{-k}$. Show that the removed intervals have the total length $\tfrac12$, and that $C$ contains no interval.
2. Let $k(x) = x^2 \sin(1/x)$ for $x > 0$ and $k(0) = 0$. On a removed interval $(\alpha, \beta)$, let $\gamma$ be the largest point in $(\alpha, \tfrac{\alpha + \beta}{2}]$ with $k'(\gamma - \alpha) = 0$. Define $V(x) = k(x - \alpha)$ on $(\alpha, \gamma]$, $V(x) = k(\gamma - \alpha)$ on $[\gamma, \alpha + \beta - \gamma]$, and $V(x) = k(\beta - x)$ on $[\alpha + \beta - \gamma, \beta)$. Let $V = 0$ on $C$. Show that $V$ is differentiable on each removed interval, with $|V'| \le 3$.
3. Show that $V'(c) = 0$ at each $c \in C$. Use $|V(x)| \le (x - c)^2$, which holds since the distance from $x$ to the nearest end of its removed interval is at most $|x - c|$.
4. Show that near each point of $C$ there are points where $V'$ is close to 1 and points where $V'$ is close to $-1$. Deduce that $M_k - m_k \ge 1$ on each piece of a partition with a point of $C$ inside it.
5. The pieces that contain no point of $C$ lie in removed intervals, so their total length is at most $\tfrac12$. Deduce that $U(V', P) - L(V', P)$ is at least about $\tfrac12$ for each partition $P$, so $V'$ is not integrable. Compare with @rem:ri-lebesgue.
:::

## Talk about it

- The first form says that differentiation undoes integration, and the second form says that integration undoes differentiation. Discuss with a partner which of the two statements needs which hypothesis, and why the two are not the same theorem.
- Explain to a friend, with @fig:ftc-strip, why the derivative of the area under a graph is the height of the graph. Then explain with @fig:ftc-chain what goes wrong at a jump.
- In the proof of @thm:ftc-second, the mean value theorem picks one tag in each piece. Discuss why this gives an exact equality and not an approximation, and where the proof uses that $G'$ is integrable.
- At school, $\int \frac{dx}{x} = \ln|x| + C$. Discuss with @pit:ftc-not-an-interval what this formula hides, and why @eq:ftc-log starts the integral at 1.
- A small project: write a program that computes lower and upper sums of $1/t$ on $[1, x]$ for many $x$ and plots the midpoints of the brackets against $x$. Then let it check the rule $\ell(ab) = \ell(a) + \ell(b)$ on a grid of values. How small must the gap be for the check to work to six digits?
