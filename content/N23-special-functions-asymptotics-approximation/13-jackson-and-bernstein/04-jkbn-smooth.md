---
title: More derivatives
---

## The periodic case

One derivative gives a factor of the size $\frac1n$. With @eq:jkbn-favard-step each further derivative gives another one.

::: theorem thm:jkbn-smooth (Smooth periodic functions) {lean="none: Mathlib has no rate of approximation; the proof comes with the Lean file of the volume"}
Let $r \ge 1$, and let $f$ have the period $2\pi$. Suppose that $f^{(r-1)}$ is absolutely continuous and that $f^{(r)}$ is bounded. Then for all $n \ge 0$
$$ E_n^*(f) \le \Big( \frac{\pi}{2(n+1)} \Big)^r \, \lVert f^{(r)} \rVert . $$
:::

::: proof
Let $q = \frac{\pi}{2(n+1)}$. The derivatives $f', \dots, f^{(r-1)}$ are continuous. So @eq:jkbn-favard-step gives
$$ E_n^*(f) \le q \, E_n^*(f') \le \dots \le q^{r-1} \, E_n^*(f^{(r-1)}) , $$
and $E_n^*(f^{(r-1)}) \le q \, \lVert f^{(r)} \rVert$ by part 1 of @thm:jkbn-favard.
:::

The power of $n + 1$ is right, but for $r \ge 2$ the constant $(\frac\pi2)^r$ is not the best. The best one is the number of Favard, Akhiezer and Krein
$$ K_r = \frac4\pi \sum_{j=0}^\infty \frac{(-1)^{j(r+1)}}{(2j+1)^{r+1}} , \qquad K_1 = \frac\pi2 , \quad K_2 = \frac{\pi^2}{8} , \quad K_3 = \frac{\pi^3}{24} . $$
This is stated without a proof; see [@devorelorentz1993, Chapter 7]. All $K_r$ are less than $\frac\pi2$ for $r \ge 2$, and $K_r \to \frac4\pi$. For $r = 3$ the theorem has $3.88$ in place of $K_3 = 1.29$. We need only the power of $n$ here.

## The interval

On $[-1, 1]$ one can integrate a polynomial without trouble. The price is that the degree falls by 1 in each step.

::: theorem thm:jkbn-smooth-interval (Smooth functions on an interval) {lean="none: Mathlib has no rate of approximation; the proof comes with the Lean file of the volume"}
Let $r \ge 1$, and let $f$ be a function on $[-1, 1]$ such that $f^{(r-1)}$ is absolutely continuous and $f^{(r)}$ is bounded. Then for all $n \ge r - 1$
$$ E_n(f) \le \Big( \frac\pi2 \Big)^r \, \frac{\lVert f^{(r)} \rVert}{(n+1) \, n \cdots (n - r + 2)} . $$
:::

::: proof
For $r = 1$ this is part 3 of @cor:jkbn-jackson-interval. Let $r \ge 2$, so $n \ge 1$ and $f'$ is continuous. Let $p \in \mathcal{P}_{n-1}$ be the best approximation of $f'$, and let $P$ be a polynomial with $P' = p$. Then $P \in \mathcal{P}_n$, so
$$ E_n(f) = E_n(f - P) \le \frac{\pi}{2(n+1)} \, \lVert f' - p \rVert = \frac{\pi}{2(n+1)} \, E_{n-1}(f') . $$
We use this $r - 1$ times. The last step is $E_{n-r+1}(f^{(r-1)}) \le \frac{\pi}{2(n-r+2)} \, \lVert f^{(r)} \rVert$. Its degree $n - r + 1$ is not negative.
:::

::: example ex:jkbn-cube (The function $|x|^3$)
Let $f(x) = |x|^3$. Then $f''(x) = 6|x|$ is absolutely continuous and $f''' = \pm 6$. The theorem with $r = 3$ gives $E_n(f) \le (\frac\pi2)^3 \frac{6}{(n+1) n (n-1)}$.

| $n$ | $4$ | $10$ | $20$ | $32$ |
| --- | --- | --- | --- | --- |
| $E_n(f)$ | $8.883 \cdot 10^{-3}$ | $5.852 \cdot 10^{-4}$ | $7.369 \cdot 10^{-5}$ | $1.802 \cdot 10^{-5}$ |
| bound | $3.876 \cdot 10^{-1}$ | $2.349 \cdot 10^{-2}$ | $2.914 \cdot 10^{-3}$ | $7.105 \cdot 10^{-4}$ |

Both rows fall like $n^{-3}$. The numbers $n^3 E_n(f)$ are $0.569$, $0.585$, $0.590$ and $0.590$. With $r = 1$ or $r = 2$ the theorem gives only the rates $n^{-1}$ and $n^{-2}$.
:::

If $f$ has derivatives of all orders, then $n^r E_n(f) \to 0$ for each $r$. In @sec:jkbn-inverse we show that the converse holds for periodic functions.

::: check chk:jkbn-smooth
1. Let $f$ have the period $2\pi$ with $|f''| \le 1$. How large must $n$ be so that $E_n^*(f) \le 10^{-4}$ is certain?
2. Which $r$ can one use for $f(x) = |x|^5$ on $[-1, 1]$?
3. Why does the denominator in @thm:jkbn-smooth-interval have different factors, while the one in @thm:jkbn-smooth is a power?
:::
