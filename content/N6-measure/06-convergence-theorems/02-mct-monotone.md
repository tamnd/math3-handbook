---
title: The monotone convergence theorem
---

Start with an example in which the functions increase. Let $f(x) = x^{-1/2}$ on $(0, 1]$, and cut it off at the height $n$: $f_n = \min(f, n)$. @fig:mct-monotone shows $f_1, \dots, f_4$ rising to fill the area under $f$.

::: figure fig:mct-monotone {fig=n6-mct-monotone width=0.8}
The function $f(x) = x^{-1/2}$ on $(0, 1]$ (dashed) and its cut-offs $f_n = \min(f, n)$ for $n = 1, 2, 3, 4$. The cut-off $f_n$ has the flat top $n$ on $(0, n^{-2})$ and agrees with $f$ on $[n^{-2}, 1]$. Its area is $2 - \frac1n$, and the areas rise to $2$, the area under $f$.
:::

The flat top of $f_n$ has area $n \cdot n^{-2} = \frac1n$, and the rest has area $\int_{n^{-2}}^{1} x^{-1/2} \, dx = 2 - \frac2n$. So $\int f_n = 2 - \frac1n$. The limit $2$ is the improper Riemann integral of $f$, and the theorem below says that it is also $\int f \, dm$.

## The theorem

::: theorem thm:mct-monotone (Monotone convergence theorem)
Let $f_1, f_2, \dots$ be measurable functions $X \to [0, \infty]$ with $f_1 \le f_2 \le \cdots$, and let $f = \lim_n f_n$. Then
$$ \int f \, d\mu = \lim_{n \to \infty} \int f_n \, d\mu . $$ {#eq:mct-monotone}
:::

This is the **monotone convergence theorem**. The limit $f$ exists at every point, as the limit of an increasing sequence in $[0, \infty]$, and it is measurable by @thm:mfn-limits. Both sides of @eq:mct-monotone may be $\infty$.

::: proof
Since $f_n \le f_{n + 1} \le f$, the integrals $\int f_n$ increase and are at most $\int f$. So $L = \lim_n \int f_n$ exists in $[0, \infty]$, and $L \le \int f$.

For the other inequality we build simple functions under the $f_n$. By @thm:mfn-simple-approx, each $f_n$ has staircases $\varphi_{n, 1} \le \varphi_{n, 2} \le \cdots$, simple functions with $0 \le \varphi_{n, k} \le f_n$ and $\varphi_{n, k} \to f_n$ as $k \to \infty$. Put
$$ \psi_k = \max(\varphi_{1, k}, \varphi_{2, k}, \dots, \varphi_{k, k}). $$
Each $\psi_k$ is a simple function, and $\psi_k \le \psi_{k + 1}$, since each $\varphi_{n, k} \le \varphi_{n, k + 1}$. For $n \le k$ we have $\varphi_{n, k} \le f_n \le f_k$, so $\psi_k \le f_k \le f$. Now fix $n$. For $k \ge n$, $\psi_k \ge \varphi_{n, k}$, so $\lim_k \psi_k \ge f_n$. This holds for every $n$, so $\lim_k \psi_k \ge f$, and with $\psi_k \le f$ we get $\psi_k \to f$.

So the simple functions $\psi_k$ increase to $f$. By @thm:lint-simple-increasing, $\int \psi_k \to \int f$. Since $\int \psi_k \le \int f_k \le L$, we get $\int f \le L$.
:::

The theorem needs only that the $f_n$ increase; they may increase by any amount. If the $f_n$ increase only almost everywhere, set all of them to $0$ on the null set where the order fails. By @prop:lint-zero-ae no integral changes, so @eq:mct-monotone still holds for any measurable $f$ with $f = \lim_n f_n$ almost everywhere.

The sequences of @sec:mct-escape do not increase, and the theorem does not apply to them. A decreasing sequence can also lose mass: $\mathbf{1}_{[n, \infty)}$ decreases to $0$, but every integral is $\infty$ (@exr:mct-decreasing).

## Series of nonnegative functions

The partial sums of a series with nonnegative terms increase, so the theorem integrates such series term by term.

::: proposition prop:mct-series
Let $g_1, g_2, \dots$ be measurable functions $X \to [0, \infty]$. Then
$$ \int \sum_{k=1}^{\infty} g_k \, d\mu = \sum_{k=1}^{\infty} \int g_k \, d\mu . $$ {#eq:mct-series}
:::

::: proof
The partial sums $S_n = g_1 + \dots + g_n$ are measurable and increase to $\sum_k g_k$. By @thm:lint-additive, $\int S_n = \sum_{k \le n} \int g_k$. Let $n \to \infty$ and use @thm:mct-monotone.
:::

::: example ex:mct-series-geometric
On $[0, 1)$, $\sum_{k=0}^{\infty} x^k = \frac{1}{1 - x}$. The terms are nonnegative and $\int_0^1 x^k \, dx = \frac1{k + 1}$, so @eq:mct-series gives $\int_{[0, 1)} \frac{dx}{1 - x} = \sum_k \frac1{k + 1} = \infty$. The theorem also computes integrals that are infinite.
:::

## Measures with a density

::: proposition prop:mct-density-measure
Let $g : X \to [0, \infty]$ be measurable, and put
$$ \nu(A) = \int_A g \, d\mu \qquad (A \in \mathcal{A}). $$
Then $\nu$ is a measure on $\mathcal{A}$, with $\nu(A) = 0$ whenever $\mu(A) = 0$, and for every measurable $f : X \to [0, \infty]$
$$ \int f \, d\nu = \int f g \, d\mu . $$ {#eq:mct-density}
:::

::: proof
$\nu(\varnothing) = 0$. If $A_1, A_2, \dots$ are disjoint with union $A$, then $g \mathbf{1}_A = \sum_k g \mathbf{1}_{A_k}$, and @prop:mct-series gives $\nu(A) = \sum_k \nu(A_k)$. If $\mu(A) = 0$, then $g \mathbf{1}_A = 0$ almost everywhere, so $\nu(A) = 0$ by @prop:lint-zero-ae.

For $f = \mathbf{1}_A$, @eq:mct-density is the definition of $\nu$. Both sides are linear in $f$ (@thm:lint-additive), so it holds for simple $f \ge 0$. For a general $f$, take its staircases $\varphi_k \uparrow f$. Then $\varphi_k g \uparrow f g$, and @thm:mct-monotone applied on both sides gives @eq:mct-density.
:::

We say that $\nu$ is the **measure with density** $g$ with respect to $\mu$, and write $\nu = g \cdot \mu$. For example, $g(x) = e^{-x}$ on $[0, \infty)$ gives the exponential law of P1, and $\nu([0, t]) = 1 - e^{-t}$. Chapter 9 asks which measures have a density, and the answer is the theorem of Radon and Nikodym.

::: check chk:mct-monotone
1. Find $\int_0^1 \min(x^{-1/3}, n) \, dx$ and its limit.
2. Where does the proof of @thm:mct-monotone use that each $\varphi_{n, k} \le \varphi_{n, k + 1}$?
3. Let $\nu = g \cdot m$ with $g = 2 \cdot \mathbf{1}_{[0, 1]}$. Find $\nu([\frac12, 3])$ and $\int x \, d\nu$.
:::
