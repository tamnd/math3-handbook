---
title: Triangular systems
---

Substitution is the last step of every direct solver: LU, Cholesky and QR all end with one or two triangular systems. C1 proved that forward substitution is backward stable in the strongest sense (@thm:dls-triangular-backward): the computed $\hat{x}$ satisfies
$$ (T + \Delta T) \hat{x} = b , \qquad \lvert \Delta T \rvert \le \gamma_n \lvert T \rvert , $$ {#eq:bks-triangular-backward}
for a lower triangular $T$, and the same holds for back substitution. In the language of @sec:bks-backward-error, $\omega_{\lvert T \rvert, 0}(\hat{x}) \le \gamma_n$. The change $\Delta T$ is relative to each entry, and $b$ does not change at all.

## The forward error

A componentwise backward error calls for the componentwise condition numbers of Chapter 1 (@def:cond-skeel). With $\Delta b = 0$ the factor 2 of @eq:cond-componentwise-bound disappears.

::: proposition prop:bks-triangular-componentwise (The forward error of substitution) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Let $T$ be an invertible triangular matrix of order $n$, and let $\hat{x}$ be the solution of $Tx = b$ computed by substitution under the standard model. If $\gamma_n \operatorname{cond}(T) < 1$, then
$$ \frac{\lVert x - \hat{x} \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{\gamma_n \operatorname{cond}(T, x)}{1 - \gamma_n \operatorname{cond}(T)} . $$ {#eq:bks-triangular-forward}
:::

::: proof
By @eq:bks-triangular-backward, $T \hat{x} = b - \Delta T \hat{x} = T x - \Delta T \hat{x}$, so $x - \hat{x} = T^{-1} \Delta T \, \hat{x}$. Take moduli entry by entry and use $\lvert \hat{x} \rvert \le \lvert x \rvert + \lvert x - \hat{x} \rvert$:
$$ \lvert x - \hat{x} \rvert \le \gamma_n \lvert T^{-1} \rvert \, \lvert T \rvert \, \lvert x \rvert + \gamma_n \lvert T^{-1} \rvert \, \lvert T \rvert \, \lvert x - \hat{x} \rvert . $$
Take the $\infty$-norm, which is monotone. This gives $\lVert x - \hat{x} \rVert_\infty \le \gamma_n \operatorname{cond}(T, x) \lVert x \rVert_\infty + \gamma_n \operatorname{cond}(T) \lVert x - \hat{x} \rVert_\infty$. Solve for $\lVert x - \hat{x} \rVert_\infty$.
:::

## More accurate than $\kappa$ predicts

The bound @eq:bks-triangular-forward contains $\operatorname{cond}(T, x)$, which can be far below $\kappa_\infty(T)$. Then substitution is far more accurate than the normwise rule $\kappa_\infty(T) u$ predicts. N. Higham showed that this happens often in practice [@higham2002, Chapter 8]. This holds for the triangular factors of some factorizations with pivoting, such as $R$ of QR with column pivoting or the factor of Cholesky with complete pivoting. For them $\operatorname{cond}(T, x)$ is often small even when $\kappa(T)$ is huge.

The test `TestTriangular` shows the effect with lower triangular matrices with independent normal entries. These matrices are badly conditioned, and their condition grows fast with $n$. For each $n$ the test computes $\kappa_\infty(L)$, $\operatorname{cond}(L)$ and $\operatorname{cond}(L, x)$ with an inverse in 512-bit arithmetic, and the relative error of forward substitution in double precision.

| $n$ | $\kappa_\infty(L)$ | $\operatorname{cond}(L)$ | $\operatorname{cond}(L, x)$ | error |
| --- | --- | --- | --- | --- |
| 10 | $1.77 \cdot 10^3$ | 413 | 13.8 | $2.46u$ |
| 20 | $5.19 \cdot 10^{11}$ | $6.92 \cdot 10^9$ | 36.7 | $2.86u$ |
| 40 | $1.81 \cdot 10^{12}$ | $6.58 \cdot 10^{10}$ | 214 | $24.9u$ |
| 60 | $6.89 \cdot 10^{19}$ | $2.50 \cdot 10^{18}$ | 133 | $13.2u$ |

For $n = 60$ the normwise rule predicts no correct digit at all, since $\kappa_\infty(L) u \approx 7600$. Yet the error is $13.2u$, about $10^{-1}$ times $\operatorname{cond}(L, x) u$. For $n \le 40$ the bound @eq:bks-triangular-forward applies, and the test checks it. For $n = 60$ it does not apply, since $\gamma_{60} \operatorname{cond}(L) \approx 1.7 \cdot 10^4$. Its numerator $\gamma_n \operatorname{cond}(L, x) \approx 8 \cdot 10^3 u$ is still an upper estimate of the error in this test.

The lesson goes beyond triangular systems. The normwise condition number describes the worst change of the data. Substitution never makes such a change, since its backward error is componentwise. So the right condition number for it is the componentwise one.

::: check chk:bks-triangular
1. Let $T$ have the rows $(1, 0)$ and $(10^6, 1)$. Compute $\kappa_\infty(T)$, $\operatorname{cond}(T)$, and $\operatorname{cond}(T, x)$ for $x = (1, -10^6)$.
2. Why does @eq:bks-triangular-forward have no factor 2, while @eq:cond-componentwise-bound has one?
3. In the table, for which $n$ does @prop:bks-triangular-componentwise give a bound, and is it satisfied?
:::
