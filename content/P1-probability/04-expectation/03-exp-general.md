---
title: The general definition
---

At a bus stop, half of the time a bus is already there when you arrive, and you wait 0 minutes. Otherwise you wait a time uniform on $[0, 10]$. The waiting time $W$ has $\mathbb{P}(W = 0) = \frac12$, so it has no density. It takes uncountably many values, so it is not discrete either. Its distribution function has a jump at 0 and a ramp on $[0, 10]$. The answer $\frac12 \cdot 0 + \frac12 \cdot 5 = 2.5$ minutes is natural, but neither of our two definitions gives it.

We need one definition for all random variables. The idea is the one of the bus in @sec:exp-densities: round the variable down to a grid, take the finite weighted mean, and let the grid become finer. Henri Lebesgue built the integral on this idea in 1902 [@lebesgue1902], and Andrey Kolmogorov used it in 1933 to define the expectation on each probability space [@kolmogorov1933].

## Rounding down

For $n = 1, 2, 3, \ldots$ and a real number $x \ge 0$ put
$$ \psi_n(x) = \min\big(n, \ 2^{-n} \lfloor 2^n x \rfloor\big) . $$
So $\psi_n$ rounds $x$ down to the grid of step $2^{-n}$, and it cuts the result off at $n$. The function $\psi_n$ takes the finitely many values $0, 2^{-n}, 2 \cdot 2^{-n}, \ldots, n$. Three facts follow from the definition.

1. $0 \le \psi_n(x) \le x$.
2. $\psi_n(x) \le \psi_{n+1}(x)$, since $\lfloor 2^{n+1} x \rfloor \ge 2 \lfloor 2^n x \rfloor$.
3. $\psi_n(x) \to x$: for $n \ge x$ the cut does not apply, and $0 \le x - \psi_n(x) < 2^{-n}$.

Let $X \ge 0$ be a random variable. Then $X_n = \psi_n(X)$ is a random variable with finitely many values. The event $\{X_n = n\}$ is $\{X \ge n\}$, and for $v = k 2^{-n} < n$ the event $\{X_n = v\}$ is $\{v \le X < v + 2^{-n}\}$. So $\mathbb{E}[X_n]$ is a finite sum, by @def:expectation-discrete. By the three facts, the variables $X_n$ increase with $n$ and tend to $X$ at each outcome, and the means $\mathbb{E}[X_n]$ increase with $n$.

## The definition

::: definition def:expectation-general (Expectation of a random variable)
Let $X \ge 0$ be a random variable on a probability space. Its expectation is the limit
$$ \mathbb{E}[X] = \lim_{n \to \infty} \mathbb{E}[\psi_n(X)] \in [0, \infty] $$
of an increasing sequence. Now let $X$ be any random variable, and put $X^+ = \max(X, 0)$ and $X^- = \max(-X, 0)$, so that $X = X^+ - X^-$ and $|X| = X^+ + X^-$. We call $X$ **integrable** when $\mathbb{E}[|X|] < \infty$. Then $\mathbb{E}[X^+]$ and $\mathbb{E}[X^-]$ are finite, and the expectation of $X$ is
$$ \mathbb{E}[X] = \mathbb{E}[X^+] - \mathbb{E}[X^-] . $$
:::

::: lean def:expectation-general
:::

The expectation of $X$ is the integral of $X$ over $\Omega$ with respect to $\mathbb{P}$, and it is also written $\int_\Omega X \, d\mathbb{P}$. Each $\mathbb{E}[\psi_n(X)]$ uses only the probabilities $\mathbb{P}(a \le X < b)$ and $\mathbb{P}(X \ge n)$. So the expectation depends only on the distribution of $X$: two random variables with the same distribution have the same expectation, or both have none.

Why the powers of 2, and why from below? Any other way to round down, with grids that become finer, gives the same limit. This is the first part of the next theorem, and its proof needs the measure theory of N6. The second part says that the new definition does not change the old answers, and we prove it now.

::: theorem thm:exp-general-agrees (The general expectation extends the two cases)
1. Let $X \ge 0$ be a random variable, and let $Y_1 \le Y_2 \le \cdots$ be random variables with finitely many values that tend to $X$ at each outcome, with $Y_n \ge 0$. Then $\mathbb{E}[Y_n] \to \mathbb{E}[X]$. (Proof in N6.)
2. A discrete random variable is integrable exactly when it has an expectation in the sense of @def:expectation-discrete, and the two expectations are equal.
3. A random variable with a density is integrable exactly when it has an expectation in the sense of @def:expectation-density, and the two expectations are equal.
:::

::: proof
We prove parts 2 and 3. In each case we first show that $\mathbb{E}[X^+]$ is the sum or the integral over the positive values. The same proof for $-X$ gives $\mathbb{E}[X^-]$, and the claims follow by addition and subtraction.

Part 2. Let $X$ have the values $x \in S$ and the probability mass function $p_X$. The value $\psi_n(X^+) = v$ occurs when $X$ takes one of the values $x$ with $\psi_n(x^+) = v$. By countable additivity, and since a sum of nonnegative terms can be grouped in any manner,
$$ \mathbb{E}[\psi_n(X^+)] = \sum_{x \in S} \psi_n(x^+) \, p_X(x) . $$
Each term is at most $x^+ p_X(x)$, so $\mathbb{E}[\psi_n(X^+)] \le \sum_x x^+ p_X(x)$. Conversely, let $E \subseteq S$ be finite. Then $\mathbb{E}[\psi_n(X^+)] \ge \sum_{x \in E} \psi_n(x^+) \, p_X(x)$, and this finite sum tends to $\sum_{x \in E} x^+ p_X(x)$. So $\mathbb{E}[X^+] \ge \sum_{x \in E} x^+ p_X(x)$ for each finite $E$, and therefore for the supremum over $E$. So $\mathbb{E}[X^+] = \sum_{x \in S} x^+ p_X(x)$, in $[0, \infty]$.

Part 3. Let $X$ have the density $f$. For $v = k 2^{-n} < n$ we have $\mathbb{P}(\psi_n(X^+) = v) = \int_v^{v + 2^{-n}} f$, except at $v = 0$, where the event also contains $\{X < 0\}$. But there the value is $v = 0$, so this part adds nothing to the mean. Also $\mathbb{P}(\psi_n(X^+) = n) = \int_n^\infty f$. Since $\psi_n$ is constant on each piece,
$$ \mathbb{E}[\psi_n(X^+)] = \int_0^\infty \psi_n(x) f(x) \, dx . $$
From $\psi_n(x) \le x$ we get $\mathbb{E}[\psi_n(X^+)] \le \int_0^\infty x f(x) \, dx$. From $\psi_n(x) > x - 2^{-n}$ on $[0, n)$ we get
$$ \mathbb{E}[\psi_n(X^+)] \ge \int_0^n \psi_n(x) f(x) \, dx \ge \int_0^n x f(x) \, dx - 2^{-n} . $$
As $n \to \infty$, the right side tends to $\int_0^\infty x f(x) \, dx$, finite or infinite. So $\mathbb{E}[X^+] = \int_0^\infty x f(x) \, dx$.
:::

::: lean thm:exp-general-agrees
:::

From now on, $\mathbb{E}[X]$ means the expectation of @def:expectation-general. We compute it with a sum when $X$ is discrete and with an integral when $X$ has a density. For a theorem that holds for all random variables, we give the proof in these two cases, and we mark where the general proof waits for N6.

## Examples

::: example ex:exp-general-uniform (A worked example: the uniform law from the definition)
Let $X$ be uniform on $[0, 1]$. For $n \ge 1$ the cut at $n$ does not apply, and $\psi_n(X) = k 2^{-n}$ when $X \in [k 2^{-n}, (k + 1) 2^{-n})$, an event of probability $2^{-n}$. So
$$ \mathbb{E}[\psi_n(X)] = \sum_{k=0}^{2^n - 1} k 2^{-n} \cdot 2^{-n} = 2^{-2n} \cdot \frac{(2^n - 1) 2^n}{2} = \frac{1 - 2^{-n}}{2} \to \frac12 . $$
The sums approach $\frac12$ from below, as @thm:exp-general-agrees says they must.
:::

::: example ex:exp-general-bus (The bus stop)
For the waiting time $W$ of the opening, $\psi_n(W) = v$ happens when a bus is there and $v = 0$, or when no bus is there and the uniform waiting time rounds down to $v$. So $\mathbb{E}[\psi_n(W)] = \frac12 \cdot 0 + \frac12 \, \mathbb{E}[\psi_n(U)]$, where $U$ is uniform on $[0, 10]$. As $n \to \infty$ this tends to $\frac12 \cdot 5 = 2.5$ minutes, the natural answer.
:::

A non-example: a random variable $X$ with the Cauchy law of @sec:exp-densities is not integrable. Part 3 of @thm:exp-general-agrees gives $\mathbb{E}[X^+] = \mathbb{E}[X^-] = \infty$. The difference $\infty - \infty$ has no meaning, and $X$ has no expectation.

::: pitfall pit:exp-integrable-both (Integrable needs both parts)
For $X \ge 0$, "integrable" and "$\mathbb{E}[X] < \infty$" mean the same. For a variable with both signs, it is not enough that some limit of integrals is finite: the symmetric integrals of the Cauchy law tend to 0. Integrability asks for $\mathbb{E}[X^+] < \infty$ and $\mathbb{E}[X^-] < \infty$, which is the same as $\mathbb{E}[|X|] < \infty$.
:::

::: check chk:exp-general
1. Compute $\psi_1(x)$, $\psi_2(x)$ and $\psi_3(x)$ for $x = 1.7$.
2. A random variable has $\mathbb{E}[X^+] = 3$ and $\mathbb{E}[X^-] = \infty$. Is it integrable? Does it have an expectation?
3. A waiting time $W$ is 0 with the probability $\frac13$, and otherwise it is exponential with the rate 1. Guess $\mathbb{E}[W]$ as in @ex:exp-general-bus.
:::
