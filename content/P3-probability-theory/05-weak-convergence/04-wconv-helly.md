---
title: Helly's selection theorem
---

A bounded sequence of real numbers has a convergent subsequence. Is there a similar statement for laws? A law on $\mathbb{R}$ is given by its distribution function, a nondecreasing function with values in $[0, 1]$. This section shows that a sequence of such functions always has a subsequence that converges at all but countably many points. The limit is nondecreasing, but it need not be a distribution function: some mass can escape to $\pm\infty$.

## Mass that escapes

::: example ex:wconv-escape (Two ways to lose mass)
Let $\mu_n = \delta_n$, the point mass at $n$. Its distribution function $F_n$ is $0$ before $n$ and $1$ from $n$ on. For each fixed $x$, $F_n(x) = 0$ as soon as $n > x$, so $F_n(x) \to 0$. The whole mass moves to $+\infty$.

Let $\mu_n$ be the normal law $N(0, n)$, with $F_n(x) = \Phi(x / \sqrt{n})$. For each fixed $x$, $F_n(x) \to \Phi(0) = \frac12$. At $x = 1$ and $n = 100$ the value is already $\Phi(0.1) = 0.5398$. Half of the mass moves to $+\infty$ and half to $-\infty$.
:::

@fig:wconv-escape draws the distribution functions of both sequences.

::: figure fig:wconv-escape {fig=p3-wconv-escape width=1.0 panels=2}
(a) The distribution functions of $\delta_n$ for $n = 1$, $2$ and $4$: steps that move to the right, with the limit $0$ at each $x$. (b) The distribution functions of $N(0, n)$ for $n = 1$, $10$ and $100$: they flatten toward the line at the height $\frac12$ (dashed).
:::

::: proposition prop:wconv-escape (A sequence with no convergent subsequence)
Neither the laws $\delta_n$ nor the laws $N(0, n)$ have a weakly convergent subsequence.
:::

::: proof
Suppose that a subsequence of $\delta_n$ converges weakly to a law $\mu$ with the distribution function $F$. By @prop:wconv-cdf, $F(x) = \lim_k F_{n_k}(x) = 0$ at each continuity point $x$ of $F$. The continuity points are dense, and $F$ is right continuous and nondecreasing, so $F = 0$ everywhere. This contradicts $F(x) \to 1$ as $x \to \infty$. For $N(0, n)$ the same argument gives $F = \frac12$ at each continuity point, and so everywhere, which again contradicts $F(x) \to 1$.
:::

::: lean prop:wconv-escape
:::

## The selection theorem

The limit in @ex:wconv-escape exists at each point, but it is not a distribution function. Call a function $G : \mathbb{R} \to [0, 1]$ a *defective distribution function* if it is nondecreasing and right continuous. It has the form $G(x) = G(-\infty) + \nu((-\infty, x])$ for a measure $\nu$, that is $\nu((a, b]) = G(b) - G(a)$, with the total mass $\nu(\mathbb{R}) = G(\infty) - G(-\infty) \le 1$, where $G(\pm\infty)$ are the limits at $\pm\infty$. The mass $1 - \nu(\mathbb{R})$ is the mass that has escaped.

**Helly's selection theorem** says that every sequence of distribution functions has a subsequence that converges to such a function.

::: theorem thm:wconv-helly (Helly's selection theorem)
Let $F_1, F_2, \ldots$ be distribution functions on $\mathbb{R}$. There are a subsequence $F_{n_k}$ and a defective distribution function $G$ such that $F_{n_k}(x) \to G(x)$ at each point $x$ where $G$ is continuous.
:::

::: proof
Step 1: the rationals. List the rational numbers as $q_1, q_2, \ldots$. The numbers $F_n(q_1)$ lie in $[0, 1]$, so by the theorem of Bolzano and Weierstrass a subsequence $F_{n}$, $n \in N_1$, converges at $q_1$. Inside $N_1$ choose an infinite set $N_2$ along which $F_n(q_2)$ converges, and so on. Let $n_k$ be the $k$-th element of $N_k$. For each $j$, the sequence $(n_k)_{k \ge j}$ lies in $N_j$, so $F_{n_k}(q_j)$ converges. Call its limit $H(q_j)$. Since each $F_n$ is nondecreasing, $H$ is nondecreasing on the rationals, with values in $[0, 1]$.

Step 2: the limit function. Let
$$ G(x) = \inf \{ H(q) : q \text{ rational}, \; q > x \} . $$
Then $G$ is nondecreasing, with values in $[0, 1]$. It is right continuous: given $x$ and $\varepsilon > 0$, choose a rational $q > x$ with $H(q) < G(x) + \varepsilon$. For $x \le y < q$ we get $G(x) \le G(y) \le H(q) < G(x) + \varepsilon$.

Step 3: convergence at continuity points. Let $G$ be continuous at $x$, and let $\varepsilon > 0$. Choose a rational $q > x$ with $H(q) < G(x) + \varepsilon$. Then
$$ \limsup_k F_{n_k}(x) \le \lim_k F_{n_k}(q) = H(q) < G(x) + \varepsilon . $$
By continuity, choose $y < x$ with $G(y) > G(x) - \varepsilon$, and a rational $r$ with $y < r < x$. Then $H(r) \ge G(y)$ by the definition of $G(y)$, so
$$ \liminf_k F_{n_k}(x) \ge \lim_k F_{n_k}(r) = H(r) \ge G(y) > G(x) - \varepsilon . $$
Since $\varepsilon$ was arbitrary, $F_{n_k}(x) \to G(x)$.
:::

::: lean thm:wconv-helly
:::

The choice of $n_k$ in Step 1 is the diagonal argument. It is the same argument as in the proof of the theorem of Arzelà and Ascoli in N3 (@thm:asc-arzela-ascoli). Here the monotonicity of each $F_n$ replaces the equicontinuity, and it passes the convergence from the rationals to all continuity points.

::: example ex:wconv-helly-sine (Centres that wander)
Let $\mu_n = N(m_n, 1)$ with $m_n = 2 \sin n$. The centres $m_n$ fill the interval $[-2, 2]$ densely, so $F_n(x) = \Phi(x - m_n)$ has no limit. The figure program picks $n_1 = 1$ and then each next $n$ whose distance $2 - m_n$ to $2$ is less than half the distance for the one before. It finds $n_k = 1, 8, 33, 366, 15609$ for the first five, with $m_8 = 1.97872$ and $m_{33} = 1.99982$. Along the full such subsequence, $F_{n_k}(x) \to \Phi(x - 2)$ at each $x$. Here the limit is a distribution function, since the centres stay bounded.
:::

@fig:wconv-helly draws the first ten distribution functions of the sequence, and a subsequence that converges.

::: figure fig:wconv-helly {fig=p3-wconv-helly width=1.0 panels=2}
(a) The distribution functions of $N(2 \sin n, 1)$ for $n = 1, \ldots, 10$: the sequence has no limit. (b) A subsequence whose centres tend to $2$, with the limit $\Phi(x - 2)$ (dashed).
:::

When does the limit $G$ of a subsequence keep all the mass? In @ex:wconv-helly-sine the laws stay in a bounded region, and in @ex:wconv-escape they do not. The next section turns this into a condition, tightness, and proves that it is exactly what we need.

::: check chk:wconv-helly
1. Let $\mu_n$ be the uniform law on $[-n, n]$. Find the limit $G(x)$ of the distribution functions. How much mass escapes?
2. Let $\mu_n = \delta_{(-1)^n n}$. Find two subsequences with different defective limits.
3. Where does the proof of @thm:wconv-helly use that $G$ is continuous at $x$?
:::
