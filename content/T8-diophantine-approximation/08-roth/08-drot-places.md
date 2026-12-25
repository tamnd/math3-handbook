---
title: Several places
---

The proof of Roth's theorem used one place, the real absolute value. If the denominators are powers of $2$, the $2$-adic absolute value gives extra information, and the same proof gives a smaller exponent.

## Ridout's theorem

::: theorem thm:drot-ridout (Ridout) {lean="none: rests on Roth's method, which is not in Mathlib"}
Let $\alpha \neq 0$ be a real algebraic number, rational or not. Let $S$ and $T$ be disjoint finite sets of primes, let $0 \leq \mu, \nu \leq 1$, and let $c > 0$ and $\varepsilon > 0$. Consider the pairs of integers $(p, q)$ with $q \geq 1$ and $p/q \neq \alpha$ of the form $p = p^*p'$ and $q = q^*q'$. Here $p'$ and $q'$ are positive integers, the prime factors of $p'$ lie in $S$ and those of $q'$ in $T$. Let $0 < \lvert p^*\rvert \leq c\lvert p\rvert^\mu$ and $0 < q^* \leq cq^\nu$. Only finitely many of these pairs satisfy
$$ \Bigl\lvert\alpha - \frac pq\Bigr\rvert < \frac1{q^{\mu + \nu + \varepsilon}} . $$
:::

This is **Ridout's theorem** [@ridout1957]. With $S = T = \emptyset$ and $\mu = \nu = 1$ it contains Roth's theorem. With $\mu = 1$ and $\nu = 0$ it says: if all prime factors of $q$ lie in $T$, the exponent $2 + \varepsilon$ falls to $1 + \varepsilon$. Less than $1$ is impossible, since $\lvert\alpha - p/q\rvert \leq 1/(2q)$ for the nearest $p$. We do not prove the theorem. The proof is that of Section 8.7 with the absolute values $\lvert P(r)\rvert_\ell$ for $\ell \in S \cup T$ in @prop:drot-index-at-fractions, and the product formula in place of the fact that a nonzero integer is at least $1$.

## Two consequences

::: corollary cor:drot-lacunary (Sums with fast growing exponents) {lean="none: rests on Ridout's theorem"}
Let $c > 1$ be real. Then $\sum_{k\geq1}2^{-\lfloor c^k\rfloor}$ is transcendental.
:::

::: proof
Let $\alpha$ be the sum and $n_k = \lfloor c^k\rfloor$. Then $n_{k+1}/n_k \to c$, and $n_{k+1} - n_k \to \infty$. Fix $\varepsilon$ with $0 < \varepsilon < c - 1$, and choose $K_0$ such that $n_{k+1} > n_k$ for $k \geq K_0$ and $n_{K+1} - 1 > (1 + \varepsilon)n_K$ for $K \geq K_0$. For $K \geq K_0$ let $q = 2^{n_K}$ and $p = q\sum_{k\leq K}2^{-n_k}$, an integer. Then
$$ 0 < \alpha - \frac pq = \sum_{k>K}2^{-n_k} < 2\cdot2^{-n_{K+1}} < 2^{-(1+\varepsilon)n_K} = q^{-1-\varepsilon} . $$
So $p/q \neq \alpha$, and the pairs $(p, q)$ for $K \geq K_0$ are distinct. Take $S = \emptyset$, $T = \{2\}$, $\mu = 1$, $\nu = 0$, the constant $1$, $p^* = p$, $p' = 1$, $q^* = 1$, $q' = q$. If $\alpha$ were algebraic, these infinitely many pairs would contradict @thm:drot-ridout.
:::

Roth's theorem gives this only for $c > 2$, since the error is about $q^{-c}$ (@exr:drot-ten-power). The next result is Mahler's [@mahler1957] (@fig:drot-powers).

::: corollary cor:drot-mahler (Powers of 3/2) {lean="none: rests on Ridout's theorem"}
Let $\lVert x\rVert$ be the distance from $x$ to the nearest integer. For each $\varepsilon > 0$, $\lVert(3/2)^n\rVert > e^{-\varepsilon n}$ for all large $n$.
:::

::: proof
Let $n \geq 1$ and let $k \geq 1$ be an integer nearest to $(3/2)^n$. Put $p = 2^nk$ and $q = 3^n$. Then
$$ \Bigl\lvert1 - \frac pq\Bigr\rvert = \frac{2^n}{3^n}\Bigl\lvert\Bigl(\frac32\Bigr)^n - k\Bigr\rvert = \Bigl(\frac23\Bigr)^n\Bigl\lVert\Bigl(\frac32\Bigr)^n\Bigr\rVert , $$
and $p \neq q$, since $p$ is even and $q$ is odd. Take $\alpha = 1$, $S = \{2\}$, $T = \{3\}$, $p' = 2^n$, $p^* = k$, $q' = q$, $q^* = 1$, $\nu = 0$ and $\mu = \log(3/2)/\log3$, so that $q^\mu = (3/2)^n$. Then $k \leq (3/2)^n + \frac12 \leq 2q^\mu$, and $p \geq 2^n((3/2)^n - \frac12) \geq q/2$ gives $q^\mu \leq 2p^\mu$. So $0 < p^* \leq 4p^\mu$. Let $\varepsilon' = \varepsilon/\log3$. If $\lVert(3/2)^n\rVert \leq e^{-\varepsilon n} = 3^{-\varepsilon'n}$, then $\lvert1 - p/q\rvert \leq (2/3)^n3^{-\varepsilon'n} = q^{-\mu-\varepsilon'}$, and @thm:drot-ridout with $c = 4$ and $\varepsilon'/2$ in place of $\varepsilon$ allows only finitely many such $n$.
:::

::: figure fig:drot-powers {fig=t8-drot-powers width=0.9}
The distance $\lVert(3/2)^n\rVert$ for $1 \leq n \leq 200$ on a logarithmic scale, with the curves $(3/4)^n$ and $2^{-n}$. The smallest value is $0.0045$ at $n = 163$. The points fall below $(3/4)^n$ only for $n = 1, 2, 3, 4, 7$.
:::

The corollary is not effective: it does not say from which $n$ on the bound holds.

::: remark rem:drot-waring (Waring's problem)
Let $g(k)$ be the number of @sec:sqs-three-waring: the least $s$ such that each positive integer is a sum of $s$ $k$-th powers. Let $N = 2^k\lfloor(3/2)^k\rfloor - 1$. Since $N < 3^k$, only $1$ and $2^k$ can be used, and so $g(k) \geq 2^k + \lfloor(3/2)^k\rfloor - 2$. It is known that equality holds whenever the fractional part of $(3/2)^k$ is at most $1 - (3/4)^k$ [@hardy2008, Chapter 21]. By @cor:drot-mahler with $\varepsilon < \log\frac43$, this condition holds for all large $k$. A computation confirms it for $2 \leq k \leq 200$.
:::

## Lang's theorem

Let $K$ be a number field. For each place $v$ of $K$ let $\lvert\cdot\rvert_v$ be the absolute value that extends the usual one on $\mathbb{Q}$, raised to the power $[K_v : \mathbb{Q}_v]/[K : \mathbb{Q}]$. Then the product of all $\lvert x\rvert_v$ is $1$ for $x \in K^\times$. The absolute height is $H(x) = \prod_v\max(1, \lvert x\rvert_v)$.

::: theorem thm:drot-lang (Lang) {lean="none: rests on Roth's method, which is not in Mathlib"}
Let $S$ be a finite set of places of $K$, and for each $v \in S$ let $\alpha_v \in K_v$ be algebraic over $K$. For each $\varepsilon > 0$ only finitely many $x \in K$ satisfy
$$ \prod_{v\in S}\min\bigl(1, \lvert x - \alpha_v\rvert_v\bigr) < H(x)^{-2-\varepsilon} . $$
:::

We do not prove this theorem either [@lang1960; @bombierigubler2006, Chapter 6]. For $K = \mathbb{Q}$, $S = \{\infty\}$ and $x = p/q$ in lowest terms with $q \geq \lvert p\rvert$, we have $H(x) = q$, and the theorem is Roth's. Three lines of the proof change. Siegel's lemma is used over $K$ (@cor:dgsc-siegel-number-field). The product formula replaces the fact that a nonzero integer is at least $1$. Gauss's lemma is applied at each place, with heights of polynomials.

::: check chk:drot-places
1. Which $\mu$, $\nu$, $S$ and $T$ give Roth's theorem from @thm:drot-ridout, and which give the exponent $1 + \varepsilon$ for denominators $10^n$?
2. Check the inequality of @cor:drot-mahler for $\varepsilon = \frac1{10}$ at $n = 163$, the lowest point of @fig:drot-powers.
3. For which $c$ does Roth's theorem prove @cor:drot-lacunary without Ridout's?
:::
