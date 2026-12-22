---
title: Poles and meromorphic functions
---

At a pole the principal part is a polynomial in $1/(z - a)$. Its degree measures how fast the function grows near the point.

## The order of a pole

::: definition def:laur-order (Order of a pole)
Let $f$ have a pole at $a$. The **order of a pole** of $f$ at $a$ is the largest $m \ge 1$ with $c_{-m} \ne 0$ in @eq:laur-punctured. A pole of order $1$ is a **simple pole**, and a pole of order $2$ is a double pole.
:::

::: lean def:laur-order
:::

::: theorem thm:laur-pole-order (Poles and their orders)
Let $a$ be an isolated singularity of $f$, holomorphic on $D'(a, r)$, and let $m \ge 1$.

1. The point $a$ is a pole of order $m$ exactly when $f(z) = g(z)/(z - a)^m$ on $D'(a, r)$ for a function $g$ holomorphic on $D(a, r)$ with $g(a) \ne 0$.
2. The point $a$ is a pole exactly when $|f(z)| \to \infty$ as $z \to a$.
:::

::: proof
1. If $a$ is a pole of order $m$, then $f(z) = \sum_{n \ge -m} c_n (z - a)^n$. Put $g(z) = \sum_{n \ge -m} c_n (z - a)^{n + m}$, a power series that converges on $D(a, r)$ with $g(a) = c_{-m} \ne 0$. Conversely, the Taylor series $g(z) = \sum_{k \ge 0} b_k (z - a)^k$ with $b_0 = g(a) \neq 0$ gives the Laurent series $\sum_k b_k (z - a)^{k - m}$ of $f$. Its lowest power is $(z - a)^{-m}$.

2. If $a$ is a pole of order $m$, part 1 gives $s > 0$ with $|g(z)| \ge |g(a)|/2$ on $D(a, s)$, by continuity. Then $|f(z)| \ge \frac{|g(a)|}{2 |z - a|^m} \to \infty$. Conversely, let $|f(z)| \to \infty$. Then $|f| \ge 1$ on some $D'(a, s)$, so $h = 1/f$ is holomorphic there with $|h| \le 1$. By @thm:laur-riemann-removable it extends to $D(a, s)$, with $h(a) = 0$ since $h(z) \to 0$. The function $h$ has no other zeros, so it is not identically $0$. By @prop:cif-factor, $h(z) = (z - a)^m k(z)$ with $m \ge 1$, $k$ holomorphic on $D(a, s)$ and $k(a) \ne 0$. Since $h$ has no zeros on $D'(a, s)$, neither has $k$, so $1/k$ is holomorphic on $D(a, s)$. Then $f = (1/k)/(z - a)^m$, and part 1 shows that $a$ is a pole of order $m$.
:::

::: lean thm:laur-pole-order
:::

The proof of part 2 also shows how poles of $f$ and zeros of $1/f$ match.

::: proposition prop:laur-reciprocal (Poles and zeros of the reciprocal)
Let $m \ge 1$. If $f$ has a pole of order $m$ at $a$, then $1/f$ has a removable singularity at $a$, and its extension has a zero of order $m$ there. If $h$ is holomorphic near $a$ and has a zero of order $m$ at $a$, then $1/h$ has a pole of order $m$ at $a$.
:::

::: proof
If $f = g/(z - a)^m$ as in @thm:laur-pole-order, then $1/f = (z - a)^m/g$ near $a$, where $g \ne 0$. The derivatives of $(z - a)^m/g$ at $a$ of order below $m$ vanish, and the $m$th is $m!/g(a) \ne 0$. For the second statement write $h = (z - a)^m k$ by @prop:cif-factor, and apply part 1 of @thm:laur-pole-order with $g = 1/k$.
:::

::: lean prop:laur-reciprocal
:::

@fig:laur-pole shows the growth for two orders. Along a ray into a pole of order $m$, $|f(z)|$ behaves like $|c_{-m}|/|z - a|^m$, so on a log scale its graph is close to a line of slope $-m$.

::: figure fig:laur-pole {fig=n5-laur-pole width=0.6}
The values $\log_{10} |f(t e^{i\pi/4})|$ against $\log_{10} t$ for $10^{-3} \le t \le 1$. The function $1/\sin z$ has a simple pole at $0$ and gives a line of slope $-1$. The function $1/(1 - \cos z)$ has a double pole at $0$ and gives a line of slope $-2$, shifted up by $\log_{10} 2 = 0.301$.
:::

## Zeros and poles of quotients

Most poles arise from zeros of a denominator. Let $g$ and $h$ be holomorphic near $a$, not identically $0$, with zeros of orders $j \ge 0$ and $k \ge 0$ at $a$ (order $0$ means no zero). By @prop:cif-factor, $g = (z - a)^j g_1$ and $h = (z - a)^k h_1$ with $g_1(a) \ne 0$ and $h_1(a) \ne 0$. So near $a$
$$ \frac{g(z)}{h(z)} = (z - a)^{j - k} \, \frac{g_1(z)}{h_1(z)} , $$ {#eq:laur-quotient}
and $g_1/h_1$ is holomorphic near $a$ and nonzero at $a$. If $j \ge k$, the quotient has a removable singularity, with a zero of order $j - k$. If $j < k$, it has a pole of order $k - j$.

::: example ex:laur-quotients (Orders from the formula)
1. The function $\sin z$ has simple zeros at $k\pi$, since its derivative $\cos k\pi = \pm 1$ is not $0$. So $1/\sin z$ has simple poles at the points $k\pi$, and no other singularities.
2. At $0$, the function $1 - \cos z = z^2/2 - z^4/24 + \cdots$ has a zero of order $2$, so $(1 - \cos z)/z^5$ has a pole of order $3$. The series gives its principal part $\frac{1}{2z^3} - \frac{1}{24 z}$.
3. The function $\sin z / z^3$ has a pole of order $2$ at $0$, not $3$, since the numerator has a simple zero there.
:::

If $f$ has a simple pole at $a$ and $f = g/h$ with $g(a) \ne 0$ and $h$ with a simple zero at $a$, then
$$ c_{-1} = \lim_{z \to a} (z - a) f(z) = \frac{g(a)}{h'(a)} . $$ {#eq:laur-simple-pole}
Chapter 6 uses this formula many times.

## Meromorphic functions

::: definition def:laur-meromorphic (Meromorphic function)
Let $U$ be open. A function $f$ is **meromorphic** on $U$ when there is a set $P \subseteq U$ without limit points in $U$ such that $f$ is holomorphic on $U \setminus P$ and has a pole at each point of $P$.
:::

::: lean def:laur-meromorphic
:::

The set $U \setminus P$ is open, since $P$ has no limit points in $U$. Each holomorphic function is meromorphic, with $P$ empty. By @eq:laur-quotient, if $g$ and $h$ are holomorphic on a region $U$ and $h$ is not identically $0$, then $g/h$ is meromorphic on $U$, after we remove its removable singularities. Its poles lie among the zeros of $h$, which have no limit point in $U$ by @prop:cif-zeros-isolated. Rational functions, $\tan z = \sin z/\cos z$ and $\cot z$ are meromorphic on $\mathbb{C}$. Sums, products and derivatives of meromorphic functions are meromorphic, after we remove the removable singularities.

::: pitfall pit:laur-meromorphic-limit (Poles must not accumulate)
The function $1/\sin(1/z)$ has poles at the points $1/(k\pi)$, which tend to $0$. It is meromorphic on $\mathbb{C} \setminus \{0\}$, but not on $\mathbb{C}$. The point $0$ is not an isolated singularity at all, so none of the three types applies to it.
:::

::: check chk:laur-poles
1. Find the order of the pole at $0$ of $\frac{1}{z^2 \sin z}$ and of $\frac{e^z - 1}{z^4}$.
2. Find $c_{-1}$ of $\frac{z}{z^4 - 1}$ at $z = i$ with @eq:laur-simple-pole.
3. Where are the poles of $\frac{1}{e^z - 1}$, and what are their orders?
:::
