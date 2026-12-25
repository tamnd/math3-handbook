---
title: Power series are holomorphic
---

A function $f$ on an open set $U \subseteq \mathbb{C}$ is [[complex-differentiable]] at $z \in U$ when the difference quotient $(f(z + h) - f(z))/h$ has a limit as the complex number $h \ne 0$ tends to $0$ (@def:hol-complex-differentiable). It is a [[holomorphic-function]] on $U$ when it is complex differentiable at each point of $U$ (@def:hol-holomorphic). This section proves that the sum of a power series is holomorphic in its disc of convergence. Its derivative is the sum of the series differentiated term by term, as for real power series in N1 (@thm:power-series-differentiable).

## The derived series

The series $\sum_{n \ge 1} n a_n (z - c)^{n-1}$ is the derived series of @eq:cps-power-series. Its radius is the radius of the original series.

::: lemma lem:cps-derived-radius (The derived series has the same radius)
The series $\sum a_n (z - c)^n$, $\sum_{n \ge 1} n a_n (z - c)^{n-1}$ and $\sum_{n \ge 2} n(n - 1) a_n (z - c)^{n-2}$ have the same radius of convergence.
:::

::: proof
Multiplying a series by $z - c$ does not change the set of the points $z \ne c$ where it converges, so the derived series has the radius of $\sum n a_n (z - c)^n$. Since $n^{1/n} = e^{(\ln n)/n} \to 1$, we get
$$ \limsup_{n \to \infty} |n a_n|^{1/n} = \limsup_{n \to \infty} n^{1/n} |a_n|^{1/n} = \limsup_{n \to \infty} |a_n|^{1/n} , $$
and @thm:cps-cauchy-hadamard gives the same radius. The second derived series is the derived series of the first.
:::

::: lean lem:cps-derived-radius
:::

## Term by term differentiation

The proof for real series in N1 used the mean value theorem, which has no form with equality for complex functions. We use the binomial formula in its place.

::: theorem thm:cps-holomorphic (Power series are holomorphic)
Let $f(z) = \sum_{n=0}^{\infty} a_n (z - c)^n$ have the radius of convergence $R > 0$. Then $f$ is holomorphic on the disc $D(c, R)$, and
$$ f'(z) = \sum_{n=1}^{\infty} n a_n (z - c)^{n-1} \qquad \text{for } |z - c| < R . $$ {#eq:cps-derived}
:::

::: proof
Take $c = 0$, and let $g(z)$ be the sum of the derived series, which converges on $D(0, R)$ by @lem:cps-derived-radius. Fix $z$ with $|z| < R$, choose $r$ with $|z| < r < R$, and let $0 < |h| \le r - |z|$. By the binomial formula,
$$ (z + h)^n - z^n - n z^{n-1} h = \sum_{k=2}^{n} \binom{n}{k} z^{n-k} h^k . $$
For $k \ge 2$ we have $\binom{n}{k} = \frac{n(n-1)}{k(k-1)} \binom{n-2}{k-2} \le \frac{n(n-1)}{2} \binom{n-2}{k-2}$. So the modulus of the right side is at most
$$ \frac{n(n-1)}{2} |h|^2 \sum_{j=0}^{n-2} \binom{n-2}{j} |z|^{n-2-j} |h|^{j} = \frac{n(n-1)}{2} |h|^2 \big( |z| + |h| \big)^{n-2} \le \frac{n(n-1)}{2} |h|^2 r^{n-2} . $$
Multiply by $a_n$, add over $n$ and divide by $h$:
$$ \left| \frac{f(z + h) - f(z)}{h} - g(z) \right| \le \frac{|h|}{2} \sum_{n=2}^{\infty} n(n - 1) |a_n| r^{n-2} . $$
The sum on the right is finite, since the second derived series converges absolutely at $r < R$ (@lem:cps-derived-radius). So the left side tends to $0$ as $h \to 0$, and $f'(z) = g(z)$.
:::

::: lean thm:cps-holomorphic
:::

The derived series is again a power series with the radius $R$. So we can apply the theorem again, as often as we like.

::: corollary cor:cps-smooth (All derivatives)
The sum $f$ of a power series with radius $R > 0$ has complex derivatives of all orders on $D(c, R)$, and
$$ f^{(k)}(z) = \sum_{n=k}^{\infty} n(n - 1) \cdots (n - k + 1) \, a_n (z - c)^{n-k} . $$
:::

::: lean cor:cps-smooth
:::

The coefficients are the values of these derivatives at the centre, divided by factorials, and so the sum determines its coefficients.

::: proposition prop:cps-coefficients (The coefficients)
Let $f(z) = \sum a_n (z - c)^n$ have the radius $R > 0$.

1. For each $n$, $a_n = f^{(n)}(c)/n!$.
2. Let $g(z) = \sum b_n (z - c)^n$ have a positive radius. Suppose that $f(z_k) = g(z_k)$ for a sequence of points $z_k \ne c$ with $z_k \to c$. Then $a_n = b_n$ for all $n$.
:::

::: proof
Put $z = c$ in @cor:cps-smooth. All terms with $n > k$ vanish, and the term with $n = k$ is $k! \, a_k$. This proves part 1.

For part 2, let $d_n = a_n - b_n$, and suppose that some $d_n$ is not $0$. Let $m$ be the least such $n$. Near $c$,
$$ f(z) - g(z) = (z - c)^m \, q(z) , \qquad q(z) = \sum_{n=m}^{\infty} d_n (z - c)^{n-m} . $$
The power series $q$ has a positive radius, so it is continuous at $c$, and $q(c) = d_m \ne 0$. So $q(z) \ne 0$ for $z$ near $c$. For $z \ne c$ near $c$ we get $f(z) \ne g(z)$, which contradicts $f(z_k) = g(z_k)$ for large $k$.
:::

::: lean prop:cps-coefficients
:::

Part 2 is stronger than the uniqueness theorem of N1 (@cor:ps-uniqueness). Chapter 4 extends it to regions, as the identity theorem.

::: pitfall pit:cps-real-series
A real power series with radius $R$ is the restriction of a complex power series with the same coefficients, which converges on the disc $D(c, R)$. So the real sum extends to a holomorphic function on the disc. Smoothness on the real line is not enough for such an extension. The real function $e^{-1/x^2}$, with the value $0$ at $0$, is smooth but has no power series at $0$ that equals it. Its extension $e^{-1/z^2}$ is not bounded near $0$, since it equals $e^{1/t^2}$ at $z = it$.
:::

::: check chk:cps-holomorphic
1. Find the sum of $\sum_{n \ge 1} n z^{n-1}$ on $|z| < 1$ by differentiating the geometric series.
2. Let $f(z) = \sum_{n \ge 0} z^{2n}/(2n)!$. Compute $f''(z)$ as a series, and compare it with $f$.
3. Show that $f(z) = \sum_{n \ge 0} z^n/2^n$ satisfies $f^{(5)}(0) = 120/32$ without summing the series.
:::
