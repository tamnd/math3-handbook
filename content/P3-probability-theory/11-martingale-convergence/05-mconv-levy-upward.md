---
title: Lévy's upward theorem
---

Let $U$ be uniform on $[0, 1)$, and let $\mathcal{D}_n$ be the σ-algebra of the $2^n$ dyadic intervals $[j 2^{-n}, (j + 1) 2^{-n})$, so that $\mathcal{D}_n$ holds the first $n$ binary digits of $U$. For an integrable $f$, the guess $\mathbb{E}[f(U) \mid \mathcal{D}_n]$ is the average of $f$ on the dyadic interval of length $2^{-n}$ that contains $U$. Take $f(u) = u^2$ and $U = 0.7$. The Go function `DyadicMean` gives these averages:

| $n$ | $0$ | $1$ | $2$ | $4$ | $8$ |
|---|---|---|---|---|---|
| average of $u^2$ | $0.333333$ | $0.583333$ | $0.395833$ | $0.516927$ | $0.491643$ |

They approach $f(0.7) = 0.49$. For $f = 1_{[0, 1/3)}$, the average is $1$ on the intervals inside $[0, \frac13)$ and $0$ on those inside $[\frac13, 1)$. Since $\frac13$ is not a dyadic number, each $u \ne \frac13$ lies in one of these intervals for each large $n$, so the averages tend to $f(u)$. @fig:mconv-levy-upward shows both effects. The guesses form a closed martingale, and the theorem says where it goes.

::: figure fig:mconv-levy-upward {fig=p3-mconv-levy-upward width=1.0 panels=2}
The dyadic averages of $f = 1_{[0, 1/3)}$. (a) $f$ and its averages on $4$, $16$ and $64$ intervals. Only the interval that contains $\frac13$ has a value between $0$ and $1$. (b) $\mathbb{E}[f(U) \mid \mathcal{D}_n]$ against $n$ for twenty uniform points $U$ from numpy seed $4$. Each path reaches $0$ or $1$ and stays there.
:::

::: theorem thm:mconv-levy-upward (Lévy's upward theorem)
Let $X$ be integrable, let $(\mathcal{F}_n)$ be a filtration, and let $\mathcal{F}_\infty = \sigma\big(\bigcup_n \mathcal{F}_n\big)$. Then
$$ \mathbb{E}[X \mid \mathcal{F}_n] \to \mathbb{E}[X \mid \mathcal{F}_\infty] \qquad \text{almost surely and in } L^1 . $$
:::

::: proof
Write $X = X^+ - X^-$, and prove the claim for each part. So let $X \ge 0$. The martingale $X_n = \mathbb{E}[X \mid \mathcal{F}_n]$ is closed by $X$, so by @thm:mconv-ui it converges almost surely and in $L^1$ to a limit $X_\infty$. Each $X_n$ is $\mathcal{F}_\infty$-measurable, so $X_\infty$ is $\mathcal{F}_\infty$-measurable too. Fix $n$ and $A \in \mathcal{F}_n$. As in the proof of @thm:mconv-ui, the convergence in $L^1$ gives
$$ \mathbb{E}[X_\infty ; A] = \mathbb{E}[X_n ; A] = \mathbb{E}[X ; A] . $$
So the finite measures $A \mapsto \mathbb{E}[X_\infty ; A]$ and $A \mapsto \mathbb{E}[X ; A]$ agree on $\bigcup_n \mathcal{F}_n$. This class contains $\Omega$, and it is a π-system, since the $\mathcal{F}_n$ increase. By the π-λ theorem (N6, @thm:salg-pi-lambda), the two measures agree on $\mathcal{F}_\infty$. Hence $X_\infty = \mathbb{E}[X \mid \mathcal{F}_\infty]$.
:::

::: lean thm:mconv-levy-upward
:::

The name **Lévy's upward theorem** refers to the increasing σ-algebras. @sec:mconv-backward treats the decreasing ones. If $X$ is $\mathcal{F}_\infty$-measurable, the limit is $X$ itself: with enough information, the guesses become exact.

::: proposition prop:mconv-dyadic (Dyadic averages converge) {lean="none: this library has not defined the dyadic filtration of the unit interval yet"}
Let $f$ be integrable on $[0, 1)$, and let $f_n(u)$ be the average of $f$ on the dyadic interval of length $2^{-n}$ that contains $u$. Then $f_n(u) \to f(u)$ for almost every $u$, and $\int_0^1 \lvert f_n - f \rvert \, du \to 0$. If $f \in L^2$, then also $\int_0^1 (f_n - f)^2 \, du \to 0$.
:::

::: proof
On $\big([0, 1), \text{Lebesgue}\big)$ with $U(u) = u$, $f_n = \mathbb{E}[f \mid \mathcal{D}_n]$. Each open interval in $[0, 1)$ is a countable union of dyadic intervals, so $\sigma\big(\bigcup_n \mathcal{D}_n\big)$ is the Borel σ-algebra, and $f$ is measurable for it. @thm:mconv-levy-upward gives the first two claims. For $f \in L^2$, $(f_n)$ is bounded in $L^2$ (@sec:mconv-ui), so it converges in $L^2$ by @prop:mconv-lp, and the limit is again $f$.
:::

This is a dyadic form of Lebesgue's differentiation theorem (N6, @thm:ldiff-lebesgue-differentiation), which uses all intervals around $u$ in place of the dyadic ones. It keeps the promise of Chapter 9: the error in the table of the opening of Chapter 9 tends to $0$ for each $X \in L^2$, not only for $X(\omega) = \omega + \frac12 \sin(4\pi\omega)$. The theorem says nothing about the speed. That table shows an error close to $1.3146 \cdot 2^{-k}$ from $k = 4$ on for a smooth $X$, and for $f = 1_{[0, 1/3)}$ the $L^1$ error is at most $2^{-n}$.

Pólya's urn gives a second example. Let $\mathcal{F}_n$ hold the first $n$ draws. The limit $M_\infty$ is $\mathcal{F}_\infty$-measurable, so @thm:mconv-levy-upward gives $\mathbb{E}[g(M_\infty) \mid \mathcal{F}_n] \to g(M_\infty)$ for each bounded measurable $g$. For $g(x) = x$ this is $M_n \to M_\infty$ again. For an indicator $g$, it says that the conditional probability of an event about the limit tends to $0$ or $1$. The next section follows this idea.

::: check chk:mconv-levy-upward
1. Compute $\mathbb{E}[U^2 \mid \mathcal{D}_1]$ as a function of $U$, and check the value $0.583333$ at $U = 0.7$.
2. Let $\mathcal{F}_n = \mathcal{F}_0$ for each $n$. What does @thm:mconv-levy-upward say then?
3. For which $f$ is $f_n = f$ for each $n \ge N$?
:::
