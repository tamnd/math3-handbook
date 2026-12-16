---
title: The Lebesgue integral by the method of Riesz
---

The Riemann integral comes from upper and lower step functions that squeeze a function. The integral of this section uses only one side: increasing sequences of step functions, with limits taken almost everywhere. This is the method of Frigyes Riesz. It needs two lemmas about step functions, and both rest on the compactness of $[a, b]$. In this section all functions live on a fixed interval $[a, b]$, and $\varphi_n \uparrow f$ a.e. means that $\varphi_1 \le \varphi_2 \le \dots$ at each point and that $\varphi_n(x) \to f(x)$ for almost every $x$.

## Two lemmas on step functions

::: theorem thm:leb-monotone-lemmas (Monotone sequences of step functions)
Let $(\varphi_n)$ be a sequence of step functions on $[a, b]$.

1. If $\varphi_1 \ge \varphi_2 \ge \dots \ge 0$ and $\varphi_n \to 0$ almost everywhere, then $\int_a^b \varphi_n \to 0$.
2. If $\varphi_1 \le \varphi_2 \le \dots$ and the integrals $\int_a^b \varphi_n$ are bounded above, then $(\varphi_n(x))$ converges to a real number for almost every $x$.
:::

::: proof
For part 1, let $B = \sup \varphi_1$, so that $0 \le \varphi_n \le B$ for all $n$. Let $E$ be the set of points where $\varphi_n(x) \not\to 0$, together with the points of the partitions of all the $\varphi_n$. It is a union of a set of measure zero and a countable set, so it has measure zero. Let $\varepsilon > 0$, and cover $E$ by open intervals $I_1, I_2, \dots$ of total length less than $\varepsilon$.

Let $x \in [a, b] \setminus E$. Some $n_x$ gives $\varphi_{n_x}(x) < \varepsilon$. The point $x$ lies inside an open piece of the partition of $\varphi_{n_x}$, so $\varphi_{n_x} < \varepsilon$ on an open interval $J_x$ around $x$. The sequence decreases, so $\varphi_n < \varepsilon$ on $J_x$ for all $n \ge n_x$. The intervals $I_j$ and $J_x$ form an open cover of $[a, b]$. By @thm:cpt-heine-borel, finitely many of them cover $[a, b]$, say $I_1, \dots, I_p$ and $J_{x_1}, \dots, J_{x_q}$. Let $N$ be the largest of $n_{x_1}, \dots, n_{x_q}$, and let $G = I_1 \cup \dots \cup I_p$. For $n \ge N$ we have $\varphi_n < \varepsilon$ outside $G$ and $\varphi_n \le B$ on $G$. So $\varphi_n \le \varepsilon + B \mathbf 1_G$, and
$$ \int_a^b \varphi_n \le \varepsilon (b - a) + B \varepsilon . $$
This holds for all $n \ge N$, so $\int_a^b \varphi_n \to 0$.

For part 2, replace $\varphi_n$ by $\varphi_n - \varphi_1$. Then $\varphi_n \ge 0$, and $\int_a^b \varphi_n \le M$ for some $M > 0$ and all $n$. The sequence $(\varphi_n(x))$ increases, so it converges unless it tends to $\infty$. Let $E$ be the set of the points where it tends to $\infty$, and let $\varepsilon > 0$. Let $E_n$ be the set where $\varphi_n > M / \varepsilon$. It is a union of finitely many intervals, some of them single points, and its total length $|E_n|$ satisfies
$$ \frac{M}{\varepsilon} |E_n| \le \int_a^b \varphi_n \le M , $$ {#eq:leb-chebyshev}
so $|E_n| \le \varepsilon$. The sets $E_n$ increase with $n$, and $E$ lies in their union. The union is the union of $E_1$ and the differences $E_{n+1} \setminus E_n$. Each of these is again a union of finitely many intervals, and the lengths of all these intervals add up to $\lim |E_n| \le \varepsilon$. Enlarge the $j$-th of these intervals to an open interval with $\varepsilon / 2^j$ more length. These open intervals cover $E$, with a total length of at most $2 \varepsilon$. So $E$ has measure zero.
:::

The bound @eq:leb-chebyshev is Chebyshev's inequality for step functions: a nonnegative function with a small integral is large only on a short set.

## Upper functions

::: definition def:leb-upper-function (Upper function)
A function $f \colon [a, b] \to \mathbb{R}$ is an **upper function** if there are step functions $\varphi_n$ with $\varphi_n \uparrow f$ almost everywhere and with bounded integrals $\int_a^b \varphi_n$. Its integral is
$$ \int_a^b f = \lim_{n \to \infty} \int_a^b \varphi_n . $$ {#eq:leb-upper-integral}
:::

The integrals $\int_a^b \varphi_n$ increase and are bounded, so the limit exists. By part 2 of @thm:leb-monotone-lemmas, an increasing sequence of step functions with bounded integrals always has a limit almost everywhere, so upper functions are plentiful. Each step function is an upper function, with the constant sequence. Each function that is $0$ almost everywhere is an upper function with the integral $0$, with $\varphi_n = 0$.

::: theorem thm:leb-well-defined (The integral of an upper function is well defined)
Let $\varphi_n \uparrow f$ and $\psi_n \uparrow g$ almost everywhere, with step functions $\varphi_n$ and $\psi_n$ that have bounded integrals. If $f \le g$ almost everywhere, then $\lim \int_a^b \varphi_n \le \lim \int_a^b \psi_n$. In particular, the integral @eq:leb-upper-integral does not depend on the choice of the sequence $(\varphi_n)$.
:::

::: proof
Fix $k$. For each $n$ let $\chi_n = \max(\varphi_k - \psi_n, 0)$. This is a step function, $\chi_n \ge 0$, and $\chi_n$ decreases as $n$ grows. Almost everywhere we have $\varphi_k \le f \le g$ and $\psi_n \to g$, so $\chi_n \to \max(\varphi_k - g, 0) = 0$ almost everywhere. By part 1 of @thm:leb-monotone-lemmas, $\int_a^b \chi_n \to 0$. Since $\varphi_k \le \psi_n + \chi_n$,
$$ \int_a^b \varphi_k \le \int_a^b \psi_n + \int_a^b \chi_n \le \lim_{m \to \infty} \int_a^b \psi_m + \int_a^b \chi_n , $$
and $n \to \infty$ gives $\int_a^b \varphi_k \le \lim_m \int_a^b \psi_m$. Now let $k \to \infty$. If $f$ and $g$ are two names for the same upper function, the inequality holds in both directions, so the two limits are equal.
:::

If $f$ and $g$ are upper functions, then so are $f + g$, $c f$ for a constant $c \ge 0$, $\max(f, g)$ and $\min(f, g)$: apply the same operation to the step functions. The integral is additive, and $f \le g$ almost everywhere gives $\int_a^b f \le \int_a^b g$. But $-f$ need not be an upper function (@exr:leb-upper-not-symmetric). The upper functions are closed under sums but not under differences, so we take differences.

## Lebesgue integrable functions

::: definition def:leb-integrable (Lebesgue integrable function)
A function $f \colon [a, b] \to \mathbb{R}$ is **Lebesgue integrable** if there are upper functions $u$ and $v$ with $f = u - v$ almost everywhere.
:::

::: definition def:leb-integral (Lebesgue integral)
The **Lebesgue integral** of a Lebesgue integrable function $f = u - v$ is $\int_a^b f = \int_a^b u - \int_a^b v$.
:::

The value does not depend on $u$ and $v$. If $u - v = u' - v'$ almost everywhere, then $u + v' = u' + v$ almost everywhere, and these are upper functions with equal integrals by @thm:leb-well-defined. Additivity of the integral of upper functions then gives $\int u - \int v = \int u' - \int v'$. In the same way, the Lebesgue integrable functions form a vector space, the integral is linear, and $f \ge 0$ almost everywhere gives $\int_a^b f \ge 0$. With $f = u - v$, the function $|f|$ is equal almost everywhere to $\max(u, v) - \min(u, v)$, so $|f|$ is Lebesgue integrable too. Two functions that are equal almost everywhere have the same Lebesgue integral.

::: theorem thm:leb-riemann-agree (The two integrals agree)
Each Riemann integrable function $f$ on $[a, b]$ is an upper function, and so it is Lebesgue integrable. Its Lebesgue integral equals its Riemann integral.
:::

::: proof
Let $P_n$ be the partition of $[a, b]$ into $2^n$ equal pieces. Each $P_{n+1}$ refines $P_n$. Let $s_n(x)$ be the infimum of $f$ on the piece of $P_n$ whose interior contains $x$, and let $s_n(x) = f(x)$ at the points of $P_n$. Then $s_n$ is a step function with $s_n \le f$ and $\int_a^b s_n = L(f, P_n)$. A piece of $P_{n+1}$ lies inside a piece of $P_n$, and the infimum over a smaller set is larger. So $s_n \le s_{n+1}$, also at the points of the partitions.

Let $x$ be a point where $f$ is continuous and that is not a point of any $P_n$. Let $\varepsilon > 0$, and choose $\delta > 0$ with $f(y) > f(x) - \varepsilon$ for $|y - x| < \delta$. When $(b - a)/2^n < \delta$, the piece of $P_n$ that contains $x$ lies inside $(x - \delta, x + \delta)$, so $f(x) - \varepsilon \le s_n(x) \le f(x)$. So $s_n(x) \to f(x)$. By @thm:leb-criterion, the points where this may fail form a set of measure zero together with a countable set. So $s_n \uparrow f$ almost everywhere.

The integrals $L(f, P_n)$ are bounded by $U(f, P_0)$, so $f$ is an upper function. The mesh of $P_n$ tends to $0$, so $U(f, P_n) - L(f, P_n) \to 0$ by @thm:riemann-sums-converge, and @cor:ri-sequence-of-partitions gives $L(f, P_n) \to \int_a^b f$. This limit is the Lebesgue integral of $f$ by @eq:leb-upper-integral.
:::

So the notation $\int_a^b f$ is safe: when both integrals exist, they are equal. The new integral reaches further.

::: example ex:leb-unbounded (An unbounded function)
Let $f(x) = x^{-1/2}$ for $0 < x \le 1$ and $f(0) = 0$. It is unbounded, so it has no Riemann integral on $[0, 1]$. Let $s_n$ be the step function that is equal to the infimum $(k/2^n)^{-1/2}$ of $f$ on the piece $((k-1)/2^n, k/2^n)$ for $k = 1, \dots, 2^n$, and $f(x)$ at the points $x = k/2^n$ and at $x = 0$. As in the proof of @thm:leb-riemann-agree, $s_n \le s_{n+1}$. Also $s_n(x) \to f(x)$ at each $x > 0$, because $f$ is continuous on $(0, 1]$. The integrals are
$$ \int_0^1 s_n = 2^{-n/2} \sum_{k=1}^{2^n} k^{-1/2} . $$
For $n = 1, \dots, 6$ they are $1.2071$, $1.3922$, $1.5455$, $1.6660$, $1.7574$ and $1.8253$. From $k^{-1/2} \le \int_{k-1}^{k} t^{-1/2} \, dt$ and $k^{-1/2} \ge \int_{k}^{k+1} t^{-1/2} \, dt$ we get
$$ 2 \big( \sqrt{1 + 2^{-n}} - 2^{-n/2} \big) \le \int_0^1 s_n \le 2 . $$
So $f$ is an upper function, and its Lebesgue integral is $2$. This is also the value of the improper Riemann integral of N1.
:::

@fig:leb-upper-functions shows the first step functions of this example. The fat Cantor set gives a second example. Let $G = [0, 1] \setminus S$ be the union of the removed open intervals, and let $G_k$ be the union of those removed in the first $k$ stages. The step functions $\mathbf 1_{G_k}$ increase to $\mathbf 1_G$ at each point, with integrals $\frac12 - 2^{-k-1}$. So $\mathbf 1_G$ is an upper function with the integral $\frac12$. Then $\mathbf 1_S = 1 - \mathbf 1_G$ is Lebesgue integrable, with the integral $\frac12$. This is the value that @prop:leb-l1-not-complete asked for, and it is the limit of the integrals of the $\mathbf 1_{S_k}$. Dirichlet's function is $0$ almost everywhere, so its Lebesgue integral is $0$.

::: figure fig:leb-upper-functions {fig=n3-leb-upper-functions width=0.85}
The function $x^{-1/2}$ on $(0, 1]$ and the step functions $s_2$ and $s_3$ below it, with $4$ and $8$ pieces. They increase to the function, and their integrals $1.3922$ and $1.5455$ increase to $2$. Near $0$ the steps grow without bound, but the area under them stays below $2$.
:::

::: check chk:leb-riesz-integral
1. Show that the indicator function of the rationals in $[0, 1]$ is an upper function. What is its integral?
2. Let $f$ be an upper function and $\varphi$ a step function. Is $f - \varphi$ an upper function?
3. In @ex:leb-unbounded, the step function $s_n$ takes the value $f(x)$ at the points $x = k/2^n$. What goes wrong with the order $s_n \le s_{n+1}$ if it takes the value $0$ there?
:::
