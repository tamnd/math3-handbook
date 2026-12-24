---
title: Measures of irrationality
---

An irrational number is not equal to any fraction. How far from each fraction is it at least? An answer with explicit constants says how many decimals we must compute to tell the number apart from the fractions with a given denominator.

::: definition def:dliu-irrationality-measure (Measure of irrationality)
Let $\xi$ be irrational. A **measure of irrationality** of $\xi$ with the exponent $\nu$ is a lower bound
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert > \frac{c}{q^{\nu}} \qquad\text{for all integers } p \text{ and } q \geq 1 , $$ {#eq:dliu-measure}
with a constant $c > 0$ that depends only on $\xi$ and $\nu$.
:::

The word measure has nothing to do with Lebesgue measure here. The bound is a function of $q$, and it measures how well fractions can do. If a proof lets us compute $c$, we call the measure effective. A bound for all $q \geq q_0$ is enough: finitely many $q$ remain, and for each of them $\lvert\xi - p/q\rvert$ has a least value greater than $0$. So a smaller $c$ covers them.

Chapter 2 defined the irrationality exponent $\mu(\xi)$ as the least upper bound of the $\nu$ for which $0 < \lvert\xi - p/q\rvert < q^{-\nu}$ has infinitely many solutions in lowest terms (@def:dcfr-irrationality-exponent). The two notions fit together.

::: proposition prop:dliu-measure-exponent (Measures and the exponent) {lean="none: Mathlib has LiouvilleWith, but no irrationality exponent"}
Let $\xi$ be irrational.

1. If $\xi$ has a measure of irrationality with the exponent $\nu$, then $\mu(\xi) \leq \nu$.
2. For each $\nu > \mu(\xi)$ there is a measure of irrationality with the exponent $\nu$.
3. $\xi$ is a Liouville number exactly if $\mu(\xi) = \infty$, that is, if it has no measure of irrationality.
:::

::: proof
(1) Suppose that $\mu(\xi) > \nu$, and choose $\nu'$ with $\nu < \nu' < \mu(\xi)$. For infinitely many $p/q$ the error is less than $q^{-\nu'}$. For each $q$ there are finitely many such $p$, so $q$ is unbounded among them. But $c q^{-\nu} < q^{-\nu'}$ fails when $q^{\nu'-\nu} \geq 1/c$.

(2) We have $\nu > \mu(\xi) \geq 2$. Only finitely many fractions in lowest terms have an error less than $q^{-\nu}$. Let $c_0 > 0$ be the least of $1$ and the values $q^{\nu}\lvert\xi - p/q\rvert$ for these fractions. Then $\lvert\xi - p/q\rvert \geq c_0q^{-\nu}$ for each fraction in lowest terms. For a multiple $(kp)/(kq)$ the left side is the same and the right side is smaller. Take $c = c_0/2$.

(3) If $\mu(\xi) = \infty$, then for each $n$ infinitely many fractions have an error less than $q^{-n}$, and one of them has $q \geq 2$. So $\xi$ is a Liouville number. Conversely, let $\xi$ be a Liouville number, and suppose that @eq:dliu-measure holds with some $c$ and $\nu$. For each $n > \nu$ there is a fraction with $q \geq 2$ and $c q^{-\nu} < q^{-n}$. So $2^{n-\nu} \leq q^{n-\nu} < 1/c$ for all $n > \nu$, which is false. Hence $\xi$ has no measure, and $\mu(\xi) = \infty$ by (2).
:::

A rational number $\xi = a/b$ has $\mu(\xi) = 1$ and satisfies $\lvert\xi - p/q\rvert \geq \frac{1}{bq}$ for all $p/q \neq \xi$. But it has no measure of irrationality, because the error is $0$ for $p/q = \xi$.

For $e$ every exponent above $2$ is possible. For a real algebraic irrational number of degree $d$, Liouville's theorem gives the exponent $d$ and a constant that can be computed.

## From a sequence of fractions to a measure

How can we find a measure for a number whose partial quotients we do not know? The next lemma is the main tool. It needs one sequence of good fractions. Their errors must not be too large, and also not too small. In the lemma $o(1)$ stands for a sequence that tends to $0$.

::: lemma lem:dliu-sequence (A measure from one sequence) {lean="none: not in Mathlib"}
Let $\xi$ be real, and let $0 < r < 1 < R$. Let $a_n$ and $b_n \neq 0$ be integers for $n \geq 1$ with
$$ \lvert b_n\xi - a_n\rvert = r^{n(1+o(1))}, \qquad \lvert b_n\rvert \leq R^{n(1+o(1))} \qquad (n \to \infty) . $$
Then $\xi$ is irrational, and
$$ \mu(\xi) \leq 1 + \frac{\log R}{\log(1/r)} . $$
:::

The plan of the proof: given $p/q$, take the first $n$ for which the form $b_n\xi - a_n$ is smaller than $\frac{1}{2q}$. If $a_n/b_n \neq p/q$, then the distance of these two fractions keeps $\xi$ away from $p/q$. If they are equal, then the lower bound of the form does it.

::: proof
Write $l_n = b_n\xi - a_n$. First $\xi$ is irrational: if $\xi = a/b$ with $b \geq 1$, then $bl_n = ab_n - ba_n$ is an integer. It is not $0$ for large $n$, but it tends to $0$, a contradiction.

Let $0 < \varepsilon < \frac12$. This choice comes first, and all constants below may depend on $\varepsilon$. There is $n_0$ such that for all $n \geq n_0$
$$ r^{n(1+\varepsilon)} \leq \lvert l_n\rvert \leq r^{n(1-\varepsilon)}, \qquad \lvert b_n\rvert \leq R^{n(1+\varepsilon)} . $$ {#eq:dliu-two-sided}
In particular $l_n \neq 0$ for $n \geq n_0$.

Now let $p/q$ be a fraction with $2q > r^{-n_0(1-\varepsilon)}$. Let $n$ be the least integer with $r^{n(1-\varepsilon)} \leq \frac{1}{2q}$. Then $n > n_0$, and $\lvert l_n\rvert \leq \frac{1}{2q}$. Since $n - 1$ does not satisfy the condition,
$$ r^{(n-1)(1-\varepsilon)} > \frac{1}{2q} . $$ {#eq:dliu-least-n}

We show that
$$ \lvert b_n\rvert\Bigl\lvert\xi - \frac pq\Bigr\rvert \geq r^{n(1+\varepsilon)} . $$ {#eq:dliu-both-cases}
*Case 1:* $a_nq \neq b_np$. Then $\bigl\lvert b_n\frac pq - a_n\bigr\rvert \geq \frac1q$, and
$$ \lvert b_n\rvert\Bigl\lvert\xi - \frac pq\Bigr\rvert = \Bigl\lvert l_n - \Bigl(b_n\frac pq - a_n\Bigr)\Bigr\rvert \geq \frac1q - \frac{1}{2q} = \frac{1}{2q} \geq r^{n(1-\varepsilon)} \geq r^{n(1+\varepsilon)} . $$
*Case 2:* $a_nq = b_np$. Then $\xi - \frac pq = l_n/b_n$, and @eq:dliu-both-cases is the lower bound of $\lvert l_n\rvert$.

Put $\kappa = \log R/\log(1/r)$, so that $R = r^{-\kappa}$. By @eq:dliu-both-cases and @eq:dliu-two-sided,
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert \geq r^{n(1+\varepsilon)}R^{-n(1+\varepsilon)} = r^{n(1+\kappa)(1+\varepsilon)} . $$
By @eq:dliu-least-n, $r^n > r\,(2q)^{-1/(1-\varepsilon)}$. Hence
$$ \Bigl\lvert\xi - \frac pq\Bigr\rvert > \frac{c}{q^{\nu}}, \qquad \nu = (1+\kappa)\frac{1+\varepsilon}{1-\varepsilon} , $$
for all large $q$, with $c > 0$ that depends on $r$, $R$ and $\varepsilon$. By @prop:dliu-measure-exponent, $\mu(\xi) \leq \nu$. This holds for each $\varepsilon \in (0, \frac12)$, and $\nu \to 1 + \kappa$ for $\varepsilon \to 0$.
:::

The upper and the lower bound of $\lvert l_n\rvert$ have the same base $r$. If the lower bound has a smaller base, Case 2 becomes worse, and the exponent grows (@exr:dliu-two-bases).

::: example ex:dliu-root-two (The square root of two)
Let $l_n = (\sqrt2 - 1)^n$. The powers of $\sqrt2 - 1$ have the form $b_n\sqrt2 - a_n$ with integers, and $\lvert b_n\rvert \leq (1+\sqrt2)^n$. Here $r = \sqrt2 - 1$ and $R = 1 + \sqrt2 = 1/r$. The lemma gives $\mu(\sqrt2) \leq 2$, and so $\mu(\sqrt2) = 2$.
:::

This is the best case: the denominators grow as fast as the forms shrink. In @sec:dliu-zeta-two the fractions have $R = 1/r$ at first, but their numerators are not integers. The common denominators multiply $r$ and $R$ by the same factor greater than $1$, and this loss moves the exponent from $2$ to $24.7$.

::: pitfall pit:dliu-form-or-fraction
The base $r$ belongs to the form $\lvert b_n\xi - a_n\rvert$, not to the error $\lvert\xi - a_n/b_n\rvert$ of the fraction. For $\sqrt2$ the error of the fraction is about $(3 - 2\sqrt2)^n$. With $r = 3 - 2\sqrt2$ the lemma would give $\frac32$, which is less than $2$ and false.
:::

::: check chk:dliu-measure
1. Which $n$ does the proof of @lem:dliu-sequence take for a given $q$, and why is $l_n \neq 0$ there?
2. Let $r = \frac1{10}$ and $R = 1000$. Which bound for $\mu(\xi)$ follows?
3. Find a $c$ for which $\lvert\sqrt2 - p/q\rvert > c/q^2$ holds for all $p$ and $q \geq 1$. (Multiply by $\lvert\sqrt2 + p/q\rvert$.)
:::
