---
title: Almost everywhere and the $L^1$ distance
---

Lebesgue's criterion says that an integrable function is continuous except on a set of measure zero. Sets of measure zero do not change integrals, so it pays to have a short name for properties that fail only on such a set. With this name we can also state what goes wrong with limits of step functions.

## Properties that hold almost everywhere

::: definition def:leb-almost-everywhere (Almost everywhere)
A property of the points $x$ of $[a, b]$ holds **almost everywhere**, written a.e., if the set of points where it does not hold has measure zero.
:::

::: lean def:leb-almost-everywhere
:::

For example, Dirichlet's function and Thomae's function are both $0$ almost everywhere, because the rationals have measure zero. Two functions $f$ and $g$ are equal almost everywhere if $\{x : f(x) \ne g(x)\}$ has measure zero. With this language, @thm:leb-criterion says that a bounded function on $[a, b]$ is Riemann integrable if and only if it is continuous almost everywhere.

::: pitfall pit:leb-ae-continuity
The statement that $f$ is continuous almost everywhere is not the statement that $f$ is equal almost everywhere to a continuous function. Dirichlet's function is equal almost everywhere to the function $0$, but it is continuous at no point. The step function $\mathbf 1_{[1/2, 1]}$ on $[0, 1]$ is continuous at each point except $\frac12$, but no continuous function is equal to it almost everywhere.
:::

::: proposition prop:leb-ae-zero-integral (Changes on a set of measure zero)
Let $f$ be Riemann integrable on $[a, b]$, and let $f = 0$ almost everywhere. Then $\int_a^b f = 0$. So two integrable functions that are equal almost everywhere have the same integral.
:::

::: proof
Let $P$ be a partition. Each piece of $P$ has a positive length, so it does not have measure zero (@thm:leb-interval-not-null). So it contains a point where $f = 0$, and the infimum and the supremum of $f$ on the piece satisfy $m_i \le 0 \le M_i$. Then $L(f, P) \le 0 \le U(f, P)$ for each $P$, and the integral, which lies between all lower and upper sums, is $0$. For the second statement, apply the first to $f - g$.
:::

::: lean prop:leb-ae-zero-integral
:::

The hypothesis that $f$ is integrable cannot be dropped: Dirichlet's function is $0$ almost everywhere, and it has no Riemann integral. The Riemann integral sees the sets of measure zero through the integrability of the function, even though it ignores them in the value.

## Step functions and the $L^1$ distance

The functions that the Lebesgue integral is built from are the step functions of N1 (@exr:ri-step-functions).

::: definition def:leb-step-function (Step function on an interval)
A **step function on an interval** $[a, b]$ is a function $\varphi \colon [a, b] \to \mathbb{R}$ with a partition $a = x_0 < \dots < x_m = b$ and numbers $c_1, \dots, c_m$ such that $\varphi(x) = c_i$ for all $x$ in the open piece $(x_{i-1}, x_i)$. The values $\varphi(x_i)$ are arbitrary.
:::

::: lean def:leb-step-function
:::

A step function is integrable, with $\int_a^b \varphi = \sum_i c_i (x_i - x_{i-1})$. Sums, products, the maximum $\varphi \vee \psi$ and the minimum $\varphi \wedge \psi$ of two step functions are step functions: use a common refinement of the two partitions. Two step functions that are equal almost everywhere differ only at finitely many points, since a set of measure zero contains no open piece.

For integrable functions $f$ and $g$ on $[a, b]$, let
$$ d_1(f, g) = \int_a^b |f - g| . $$ {#eq:leb-d1}
This is the distance of @prop:cmpl-l1-incomplete, now on the set $\mathcal R[a, b]$ of all Riemann integrable functions. It is symmetric and satisfies the triangle inequality, but $d_1(f, g) = 0$ does not force $f = g$. By @prop:leb-ae-zero-integral, $d_1(f, g) = 0$ when $f = g$ almost everywhere. The converse holds too (@exr:leb-zero-integral). So $d_1$ is a metric on the classes of functions that are equal almost everywhere.

The space $C[0, 1]$ is not complete for $d_1$. Its limits lead out of $C[0, 1]$, but the limit in the proof of @prop:cmpl-l1-incomplete is a step function, which is still integrable. The fat Cantor set shows that the integrable functions themselves are not complete.

::: proposition prop:leb-l1-not-complete (The Riemann integrable functions are not complete)
Let $\varphi_k = \mathbf 1_{S_k}$, where $S_k$ are the stages of the fat Cantor set. Then $(\varphi_k)$ is a Cauchy sequence for $d_1$ on $[0, 1]$, and there is no Riemann integrable function $g$ with $d_1(\varphi_k, g) \to 0$.
:::

::: proof
For $l > k$ we have $\varphi_l \le \varphi_k$, so by @eq:leb-fat-length
$$ d_1(\varphi_k, \varphi_l) = \int_0^1 (\varphi_k - \varphi_l) = 2^{-k-1} - 2^{-l-1} < 2^{-k-1} . $$
So the sequence is a Cauchy sequence.

Suppose that $g$ is integrable and that $d_1(\varphi_k, g) \to 0$. Let $I$ be one of the open intervals removed in the construction of $S$, and let $[c, d] \subseteq I$. For large $k$ the function $\varphi_k$ is $0$ on $I$, so $\int_c^d |g| \le d_1(\varphi_k, g) \to 0$. Then $g = 0$ at each point of $(c, d)$ where $g$ is continuous: if $g(x) \ne 0$ at such a point, then $|g| > |g(x)|/2$ on an interval around $x$, and $\int_c^d |g| > 0$. So $g = 0$ at each point of $[0, 1] \setminus S$ where $g$ is continuous.

Now let $x \in S$ be a point where $g$ is continuous. Each interval around $x$ meets a removed interval, because $S$ contains no interval. A removed interval does not have measure zero, so it contains points where $g$ is continuous, and $g = 0$ at those points. So $g(x)$ is a limit of zeros, and $g(x) = 0$.

So $g = 0$ at each point where $g$ is continuous, which is almost everywhere by @thm:leb-criterion. The function $|g|$ is integrable and $0$ almost everywhere, so $\int_0^1 |g| = 0$ by @prop:leb-ae-zero-integral. Then
$$ d_1(\varphi_k, g) \ge \int_0^1 \varphi_k - \int_0^1 |g| = \frac12 + 2^{-k-1} \ge \frac12 $$
for each $k$, which contradicts $d_1(\varphi_k, g) \to 0$.
:::

@fig:leb-l1-not-complete shows the sequence. The natural limit is $\mathbf 1_S$, and its integral should be $\lim \int \varphi_k = \frac12$. This function is not Riemann integrable (@prop:leb-fat-cantor). The Lebesgue integral of the next section fills in such limits, in the same way as the real numbers fill in the limits of Cauchy sequences of rationals.

::: figure fig:leb-l1-not-complete {fig=n3-leb-l1-not-complete width=0.85}
(a) The step function $\varphi_2 = \mathbf 1_{S_2}$ and, shaded, the region between $\varphi_2$ and $\varphi_3$. Its area $d_1(\varphi_2, \varphi_3) = 2^{-3} - 2^{-4}$ is the length removed at stage $3$. (b) The integrals $\int_0^1 \varphi_k = \frac12 + 2^{-k-1}$ for $k = 0, \dots, 8$. They decrease to $\frac12$, but no Riemann integrable function has the integral $\frac12$ as a limit in the distance $d_1$.
:::

::: check chk:leb-almost-everywhere
1. Is the function $x \mapsto \sin(1/x)$, with the value $0$ at $0$, equal almost everywhere to a continuous function on $[0, 1]$?
2. Let $\varphi$ be a step function with $\varphi \ge 0$ and $\int_a^b \varphi = 0$. Show that $\varphi = 0$ except at finitely many points.
3. Compute $d_1(\varphi_0, \varphi_k)$ for the sequence of @prop:leb-l1-not-complete.
:::
