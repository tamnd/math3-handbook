---
title: The function $|x|$ and Bernstein's constant
---

## Both bounds

In @sec:chba-rational rational functions approximate $|x|$ with an error below $3 e^{-\sqrt n}$. We can now say precisely how much worse polynomials are.

::: proposition prop:jkbn-absolute (The size of $E_n(|x|)$) {lean="none: Mathlib has no rate of approximation; the proof comes with the Lean file of the volume"}
For all $n \ge 0$
$$ \frac{1}{4\pi (n+1)} \le E_n(|x|) \le \frac{\pi}{2(n+1)} . $$
:::

::: proof
The upper bound is part 3 of @cor:jkbn-jackson-interval, since $|x|$ has the slope $\pm 1$.

*The lower bound.* By part 1 of the same corollary, and by a shift of $\frac\pi2$, $E_n(|x|) = E_n^*(|\cos \theta|) = E_n^*(|\sin \theta|)$. We look for a function $K$ that is orthogonal to $\mathcal{T}_n$ and sees $|\sin \theta|$ well. Let
$$ K(\theta) = \cos \big( (2n+1) \theta \big) \, F_n(\theta) , \qquad F_n(\theta) = \sum_{|l| \le n} \Big( 1 - \frac{|l|}{n+1} \Big) \cos l\theta \ge 0 . $$
Here $F_n$ is the Fejér kernel (@prop:fejr-fejer-formula). Then $K(\theta) = \sum_{|l| \le n} (1 - \frac{|l|}{n+1}) \cos (2n + 1 + l) \theta$, with frequencies from $n + 1$ to $3n + 1$. So $K$ is orthogonal to $\mathcal{T}_n$. For each $T \in \mathcal{T}_n$
$$ \Big| \frac{1}{2\pi} \int_0^{2\pi} |\sin \theta| \, K(\theta) \, d\theta \Big| = \Big| \frac{1}{2\pi} \int_0^{2\pi} \big( |\sin \theta| - T(\theta) \big) K(\theta) \, d\theta \Big| \le \big\lVert |\sin| - T \big\rVert , $$
because $\frac{1}{2\pi} \int |K| \le \frac{1}{2\pi} \int F_n = 1$. So the left side is a lower bound for $E_n^*(|\sin \theta|)$.

*The left side.* The Fourier series converges uniformly (@exr:fser-abs-sine). It is
$$ |\sin \theta| = \frac2\pi - \frac4\pi \sum_{j=1}^\infty \frac{\cos 2j\theta}{4j^2 - 1} . $$ {#eq:jkbn-abs-sine}
The mean of $\cos m\theta \cdot \cos m\theta$ is $\frac12$ for $m \ge 1$. With $m = 2n + 1 + l$, only odd $l$ give an even $m$. So the left side is
$$ \frac2\pi \sum_{|l| \le n, \ l \text{ odd}} \Big( 1 - \frac{|l|}{n+1} \Big) \frac{1}{(2n + 1 + l)^2 - 1} . $$
All terms have the same sign. The function $\frac{1}{x^2 - 1}$ is convex for $x > 1$. So the terms with $l$ and $-l$ together do not grow if we replace $l$ by 0 in the denominator, which becomes $(2n+1)^2 - 1 = 4n(n+1)$. The sum of the numbers $1 - \frac{|l|}{n+1}$ over odd $l$ is $\frac{n+1}{2}$ for odd $n$ and $\frac{n(n+2)}{2(n+1)}$ for even $n$. It is at least $\frac n2$. For $n \ge 1$ we get
$$ E_n(|x|) \ge \frac2\pi \cdot \frac n2 \cdot \frac{1}{4n(n+1)} = \frac{1}{4\pi(n+1)} . $$
For $n = 0$ the error is $\frac12$.
:::

@cor:jkbn-inverse-smooth gives a weaker statement without a computation. If $E_n(|x|)$ were $O(n^{-1-\alpha})$ for some $\alpha > 0$, then $|\cos \theta|$ would have a derivative at $\frac\pi2$, and it has none.

## Bernstein's constant

The proposition leaves a factor $2\pi^2$ between the bounds. The exchange method gives the numbers themselves.

| $n$ | $2$ | $4$ | $8$ | $16$ | $32$ |
| --- | --- | --- | --- | --- | --- |
| $E_n(\lvert x \rvert)$ | $0.125$ | $0.0676209$ | $0.0346897$ | $0.0174681$ | $0.0087499$ |
| $n E_n(\lvert x \rvert)$ | $0.25$ | $0.270484$ | $0.277518$ | $0.279489$ | $0.279998$ |

The second row seems to have a limit. Bernstein proved this in 1914 [@bernstein1914b]:
$$ \beta = \lim_{m \to \infty} 2m \, E_{2m}(|x|) \quad \text{exists, and} \quad 0.278 < \beta < 0.286 . $$
The number $\beta$ is the **Bernstein constant**. We state this and the rest of the section without proofs. For odd $n$ we have $E_n(|x|) = E_{n-1}(|x|)$, so $n E_n(|x|)$ has the same limit.

Bernstein noted that $\frac{1}{2\sqrt\pi} = 0.28209\dots$ lies between his bounds, and called this a curious coincidence. For 70 years it was an open question if $\beta$ is this number. Varga and Carpenter gave the answer in 1985 [@vargacarpenter1985]. They proved
$$ 0.2801685 < \beta < 0.2801734 , $$
so $\beta$ is not $\frac{1}{2\sqrt\pi}$. They also computed $E_{2m}(|x|)$ for $m \le 52$ with about 95 digits. From these numbers they found $\beta = 0.28016949902\dots$ by extrapolation. This value has 50 digits in their paper, but the digits after the bounds are not proved there. @fig:jkbn-absolute shows how near the two candidates are.

::: figure fig:jkbn-absolute {fig=n23-jkbn-absolute width=0.85}
The numbers $n E_n(|x|)$ for even $n$ from 4 to 50 (dots). The solid line is at $\beta = 0.28017$ and the dashed line at $\frac{1}{2\sqrt\pi} = 0.28209$. At $n = 50$ the number is $0.28010$.
:::

Varga and Carpenter write that it is open if $\beta$ can be expressed by known functions and constants. On 2026-12-27 we found no such formula in the literature.

::: check chk:jkbn-absolute
1. Which degree does a polynomial need for $|x|$ with an error of $10^{-3}$? Use $\beta$.
2. Compare this with the bound $3 e^{-\sqrt n}$ of @thm:chba-newman for rational functions.
3. Why does the table have only even $n$?
:::
