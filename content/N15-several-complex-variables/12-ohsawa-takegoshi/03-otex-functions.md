---
title: Two functions of one variable
---

The proof of @thm:otex-extension solves a $\bar\partial$-equation with two weights, and both are functions of $t = -2 G_D(z_n, 0)$. This number is positive, and it goes to $\infty$ at the slice $z_n = 0$. In this section we choose the two functions. They are made for one identity, which removes every factor from the final estimate.

## The identity

For $t > 0$ let
$$ s(t) = t + e^{-t} - 1 , \qquad h(t) = - \log s(t) , \qquad g(t) = h(t) + \log(1 - e^{-t}) . $$ {#eq:otex-hg}
Since $s(0) = 0$ and $s'(t) = 1 - e^{-t} > 0$, we have $s(t) > 0$ for $t > 0$. So $g = \log(s'/s)$.

::: lemma lem:otex-ode (The identity for h and g) {lean="none: not in Mathlib; the exercise at the end of the chapter proves it in Lean"}
For all $t > 0$ we have $h' < 0$, $h'' > 0$ and $0 < 1 - (g')^2 / h'' < 1$, and
$$ \Bigl( 1 - \frac{g'(t)^2}{h''(t)} \Bigr) \, e^{2 g(t) - h(t) + t} = 1 . $$ {#eq:otex-ode}
Further $e^{h(t) - 2 g(t)} < e^{t}$.
:::

::: proof
We use the two facts $s'' = e^{-t}$ and $s' = 1 - e^{-t}$. From $h = -\log s$ we get $h' = -s'/s < 0$ and
$$ h'' = \frac{(s')^2 - s s''}{s^2} , \qquad (s')^2 - s s'' = 1 - (1 + t) e^{-t} > 0 , $$ {#eq:otex-second}
since $e^t > 1 + t$. From $g = \log s' - \log s$ we get
$$ g' = \frac{s''}{s'} - \frac{s'}{s} = - \frac{(s')^2 - s s''}{s s'} = - h'' \, \frac{s}{s'} . $$
Hence $(g')^2 / h'' = h'' s^2 / (s')^2 = 1 - s s'' / (s')^2$. So the first factor of @eq:otex-ode is $s s'' / (s')^2$. It is positive, and it is less than 1 because $h'' > 0$. The second factor is $\frac{(s')^2}{s^2} \cdot s \cdot e^t = (s')^2 e^t / s$. The product is $s'' e^t = 1$. The last claim is $s / (s')^2 < 1 / s'' = e^t$.
:::

The proof shows how one can find the pair. With $g = \log(s'/s)$ the identity says $s'' = e^{-t}$. Two constants of integration are free, and @exr:otex-constants shows that our choice is the best one.

::: example ex:otex-values (Three values)
At $t = 1$ we have $s = e^{-1}$, so $h(1) = 1$ and $g(1) = 1 + \log(1 - e^{-1}) = 0.5413$. At $t = 4$ the values are $h = -1.1047$ and $g = -1.1232$. At $t = 10$ they are $-2.19723$ and $-2.19728$. For large $t$ both functions are close to $-\log t$, and their difference is about $e^{-t}$.
:::

## The change near the slice

For $t \to \infty$ the function $h$ still decreases, and $h''$ is small. Near the slice we need the opposite: a short interval on which $h''$ is large, and $g$ constant. So we change both functions behind a number $T$. We also choose the cut-off function $\chi$ of the proof there.

::: lemma lem:otex-tail (The tail) {lean="none: not in Mathlib"}
For each $T > 0$ there are functions $h_T, \chi_T \in C^\infty(0, \infty)$ with these properties. We put $g_T = g$ on $(0, T]$ and $g_T = g(T)$ on $[T, \infty)$.

1. $h_T = h$ on $(0, T]$, and $h_T$ is constant on $[T + 1, \infty)$. Everywhere $h_T' \le 0$ and $h_T'' \ge 0$.
2. $h_T(t) \le t + 2 g(T)$ for $t \ge T$.
3. $\chi_T = 0$ on $(0, T]$, $\chi_T = 1$ on $[T + 1, \infty)$ and $0 \le \chi_T \le 1$. At each point with $\chi_T' \ne 0$ we have $h_T'' > 0$ and $t > T$.
4. With the integrand 0 where $\chi_T' = 0$,
$$ \int_T^\infty \frac{\chi_T'(t)^2}{h_T''(t)} \, e^{2 g(T) - h_T(t)} \, dt \le 1 . $$ {#eq:otex-tail}
:::

In @fig:otex-functions the function $h_T$ bends within a short interval and stays constant after it.

::: figure fig:otex-functions {fig=n15-otex-functions width=0.95 panels=2}
Left: $h$ and $g$ on the interval from 0.5 to 8. Right: the change behind $T = 3$. The function $h_T$ leaves $h$ at $T$, bends on an interval of length 0.4 and is constant after it. The function $g_T$ is constant from $T$ on and has a corner there.
:::

::: proof
Let $0 < \eta < 1$. Choose $k \in C^\infty(\mathbb{R})$ with $0 \le k \le 1$, $k = 1$ on $(-\infty, T]$ and $k = 0$ on $[T + \eta, \infty)$. Choose $b \in C^\infty(\mathbb{R})$ with $b > 0$ on $(T, T + \eta)$, $b = 0$ elsewhere and $\int b \, dt = 1$. Put $\mu = \lvert h'(T) \rvert - \int_T^{T + \eta} h'' k \, dt$. Since $h''> 0$, the integral is at most $h'(T + \eta) - h'(T)$, so
$$ \mu \ge \lvert h'(T + \eta) \rvert > 0 . $$ {#eq:otex-mu}
Let $h_T$ be the function with $h_T'' = h'' k + \mu b$ and $h_T = h$ on $(0, T]$. This is possible, since $k = 1$ and $b = 0$ on $(0, T]$, and $h_T$ is smooth. For $t \ge T + \eta$ we get $h_T'(t) = h'(T) + \int_T^{T+\eta} h'' k \, dt + \mu = 0$. Since $h_T'$ increases, it is at most 0 everywhere. This is part 1.

*Part 2.* For $t \ge T$ we have $h_T(t) \le h(T)$. By the last claim of @lem:otex-ode $h(T) < T + 2 g(T) \le t + 2 g(T)$.

*Parts 3 and 4.* Let
$$ q = \mu \int_T^{T + \eta} b \, e^{h_T - 2 g(T)} \, dt , \qquad \chi_T(t) = \frac{\mu}{q} \int_T^t b \, e^{h_T - 2 g(T)} \, d\tau \ \text{ for } t \ge T , $$
and $\chi_T = 0$ on $(0, T]$. This is smooth, and part 3 holds because $h_T'' \ge \mu b > 0$ on $(T, T + \eta)$. In @eq:otex-tail the integrand is
$$ \frac{\mu^2 b^2}{q^2 \, h_T''} \, e^{2 (h_T - 2 g(T))} \, e^{2 g(T) - h_T} \le \frac{\mu b}{q^2} \, e^{h_T - 2 g(T)} , $$
and its integral is at most $1/q$. So we need $q \ge 1$.

*The size of q.* On $[T, T + \eta]$ we have $h_T(t) \ge h(T) - \eta \lvert h'(T) \rvert$, since $\lvert h_T' \rvert \le \lvert h'(T) \rvert$ there. With @eq:otex-mu
$$ q \ge \lvert h'(T + \eta) \rvert \, e^{- \eta \lvert h'(T) \rvert} \, e^{h(T) - 2 g(T)} . $$
For $\eta \to 0$ the right side tends to $\lvert h'(T) \rvert \, e^{h(T) - 2 g(T)}$. At $T$ this is $\frac{s'}{s} \cdot \frac1s \cdot \frac{s^2}{(s')^2} = \frac{1}{s'(T)} = \frac{1}{1 - e^{-T}} > 1$. So $q \ge 1$ for small $\eta$.
:::

The number $1/s'(T)$ is close to 1 for large $T$. So the bound 1 in @eq:otex-tail loses almost nothing, and this is why the constant of the theorem comes out sharp. The choice of $\chi_T$ is almost the best one. By the Cauchy-Schwarz inequality
$$ 1 = \Bigl( \int \chi' \, dt \Bigr)^2 \le \int \frac{(\chi')^2}{h''} \, e^{2 g(T) - h} \, dt \cdot \int h'' \, e^{h - 2 g(T)} \, dt , $$
with equality if $\chi'$ is proportional to $h'' e^{h - 2 g(T)}$. For small $\eta$ the term $\mu b$ has almost the whole integral of $h_T''$ over $(T, T + \eta)$, and our $\chi_T$ is made with this term.

::: check chk:otex-functions
1. Compute $h$ and $g$ at $t = 2$ to four decimals.
2. What are the limits of $h(t)$ and of $s'(t)$ for $t \to 0$? Why is the exact form of $h$ near $t = 0$ not a problem in the proof, where $t \ge t_0 > 0$?
3. Show that $\int_T^\infty e^{-h_T(t)} \, dt = \infty$. Is the same true for $h$?
:::
