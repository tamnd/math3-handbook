---
title: Nonnegative functions
---

A function such as $f(x) = x$ on $[0, 1]$ takes infinitely many values, so it is not simple. But many simple functions lie below it, and their integrals are lower estimates of the area under $f$. In @fig:lint-sup three of them rise to fill the area. The integral of $f$ is the best of these lower estimates.

::: figure fig:lint-sup {fig=n6-lint-sup width=0.8}
The function $f(x) = 1 + \sin(3x)/2 + x/4$ on $[0, 3]$ and the staircases $\varphi_1 \le \varphi_2 \le \varphi_3$ of @thm:mfn-simple-approx below it, drawn darker as $n$ grows. Each staircase fills more of the area under $f$. Their integrals are about $2.77$, $4.07$ and $4.27$, and the area under $f$ is about $4.44$.
:::

## The definition

::: definition def:lint-nonnegative (Integral of a nonnegative function)
Let $f : X \to [0, \infty]$ be measurable on a measure space $(X, \mathcal{A}, \mu)$. The **integral with respect to μ** of $f$ is
$$ \int f \, d\mu = \sup \Big\{ \int \varphi \, d\mu : \varphi \text{ simple}, \ 0 \le \varphi \le f \Big\} \in [0, \infty] . $$
:::

We also write $\int_X f \, d\mu$ or $\int f(x) \, d\mu(x)$, and for Lebesgue measure $\int f \, dm$ or $\int f(x) \, dx$. If $f$ is simple, the supremum is attained at $\varphi = f$, by part 3 of @prop:lint-well-defined, so the two definitions agree. Two rules follow at once. If $0 \le f \le g$, then each simple $\varphi \le f$ is also below $g$, so $\int f \, d\mu \le \int g \, d\mu$. For a constant $c > 0$, the simple functions below $cf$ are the functions $c\varphi$ with $\varphi \le f$, so $\int cf \, d\mu = c \int f \, d\mu$.

The definition is not easy to use as it stands: the supremum runs over a large family. The next theorem says that one sequence is enough.

## The main lemma

::: theorem thm:lint-simple-increasing (Increasing simple functions reach the integral)
Let $\varphi_1 \le \varphi_2 \le \dots$ be simple functions with $\varphi_n \ge 0$, and let $\varphi_n(x) \to f(x)$ for each $x \in X$. Then
$$ \int \varphi_n \, d\mu \uparrow \int f \, d\mu . $$
:::

::: proof
The function $f$ is measurable by @thm:mfn-limits. The integrals $\int \varphi_n$ increase and are at most $\int f$, so they have a limit $L \le \int f$.

For the other direction, fix a simple $\psi$ with $0 \le \psi \le f$ and a number $t \in (0, 1)$. Let $E_n = \{x : \varphi_n(x) \ge t \psi(x)\}$. These sets are measurable, and they increase with $n$, since the $\varphi_n$ increase. Their union is $X$. Indeed, if $\psi(x) = 0$ then $x \in E_1$. If $\psi(x) > 0$ then $t \psi(x) < \psi(x) \le f(x)$, and $\varphi_n(x) \to f(x)$, so $\varphi_n(x) \ge t \psi(x)$ for large $n$.

Since $\varphi_n \ge t \psi \mathbf{1}_{E_n}$, parts 2 and 3 of @prop:lint-well-defined give
$$ \int \varphi_n \, d\mu \ge t \int \psi \mathbf{1}_{E_n} \, d\mu = t \, \nu(E_n) , $$
where $\nu(E) = \int \psi \mathbf{1}_E \, d\mu$ is the measure of @sec:lint-simple. By the continuity of $\nu$ (@thm:salg-continuity), $\nu(E_n) \to \nu(X) = \int \psi \, d\mu$. So $L \ge t \int \psi \, d\mu$. Let $t \to 1$, and then take the supremum over $\psi$: $L \ge \int f \, d\mu$.
:::

The number $t < 1$ matters. Without it the sets $\{\varphi_n \ge \psi\}$ need not grow to $X$: for $\varphi_n = (1 - \frac1n) \mathbf{1}_{[0, 1]}$ and $\psi = \mathbf{1}_{[0, 1]}$ each of these sets misses $[0, 1]$.

With the staircases of @thm:mfn-simple-approx the theorem gives a recipe. For $f(x) = x$ on $[0, 1]$ the staircase $\varphi_n$ has the value $k 2^{-n}$ on $[k 2^{-n}, (k + 1) 2^{-n})$ for $0 \le k < 2^n$, so
$$ \int \varphi_n \, dm = \sum_{k=0}^{2^n - 1} \frac{k}{2^n} \cdot \frac{1}{2^n} = \frac{(2^n - 1) 2^n}{2 \cdot 4^n} = \frac{1 - 2^{-n}}{2} \to \frac12 . $$
So $\int_{[0, 1]} x \, dx = \frac12$, as in N1, and the sums approach it from below, as the theorem says.

## Additivity

The supremum in @def:lint-nonnegative does not show at once that the integral of a sum is the sum of the integrals. The main lemma does.

::: theorem thm:lint-additive (Additivity)
Let $f, g : X \to [0, \infty]$ be measurable. Then $\int (f + g) \, d\mu = \int f \, d\mu + \int g \, d\mu$.
:::

::: proof
Let $\varphi_n$ and $\psi_n$ be the staircases of $f$ and $g$ from @thm:mfn-simple-approx. The simple functions $\varphi_n + \psi_n$ increase and tend to $f + g$ at each point. By @thm:lint-simple-increasing three times and part 2 of @prop:lint-well-defined,
$$ \int (f + g) \, d\mu = \lim_n \int (\varphi_n + \psi_n) \, d\mu = \lim_n \int \varphi_n \, d\mu + \lim_n \int \psi_n \, d\mu = \int f \, d\mu + \int g \, d\mu . $$
:::

By induction the integral of a finite sum of nonnegative measurable functions is the sum of their integrals. Chapter 6 passes from finite sums to series and from staircases to any increasing sequence. That is the monotone convergence theorem, and its proof starts from @thm:lint-simple-increasing.

::: check chk:lint-nonnegative
1. Compute $\int \varphi_n \, dm$ for the staircases of $f(x) = 2x$ on $[0, 1]$, and the limit.
2. Let $f \ge 0$ be measurable with $\int f \, d\mu = 0$, and let $g$ be measurable with $0 \le g \le f$. Find $\int g \, d\mu$.
3. Let $\varphi_n = \mathbf{1}_{[0, n]}$ on $\mathbb{R}$. What does @thm:lint-simple-increasing say about $\int \mathbf{1}_{[0, \infty)} \, dm$?
:::
