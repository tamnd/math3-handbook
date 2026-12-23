---
title: Three terms
---

For three terms the averages do not see the whole system. They see only the Kronecker factor, that is, the part that the eigenfunctions generate. On this factor each orbit is totally bounded, so @thm:fmr-compact applies.

::: theorem thm:fmr-roth (Triple returns)
Let $(X, \mathcal{B}, \mu, T)$ be ergodic. The map need not be invertible, and the space need not be standard. Let $\mathcal{K}$ be the σ-algebra of the Kronecker factor.

1. For bounded measurable $f$ and $g$
$$ \frac1N \sum_{n=0}^{N-1} \Big( U^n f \cdot U^{2n} g - U^n \mathbb{E}[f \mid \mathcal{K}] \cdot U^{2n} \mathbb{E}[g \mid \mathcal{K}] \Big) \to 0 \quad \text{in } L^2(\mu) . $$ {#eq:fmr-characteristic}
2. If $\mu(A) > 0$, then @eq:fmr-positive holds for $k = 3$.
:::

::: proof
*Part 1, reduction.* Write $f' = \mathbb{E}[f \mid \mathcal{K}]$ and $g' = \mathbb{E}[g \mid \mathcal{K}]$. These functions are bounded, and
$$ U^n f \, U^{2n} g - U^n f' \, U^{2n} g' = U^n(f - f') \, U^{2n} g + U^n f' \, U^{2n}(g - g') . $$
The conditional expectation is the orthogonal projection to $L^2(X, \mathcal{K}, \mu)$ (@thm:cexp-l2-projection). This space is $H_d$ (@lem:kpm-algebra), and $H_c$ is its orthogonal complement. So $f - f'$ and $g - g'$ are in $H_c$. It is enough to prove: if $f$ and $g$ are bounded and one of them is in $H_c$, then the means of $u_n = U^n f \cdot U^{2n} g$ tend to $0$ in $L^2(\mu)$.

*Differences.* Let $h \ge 0$. All factors of $u_{n+h} \overline{u_n}$ contain $U^n$, and $T^n$ keeps the integral. So
$$ \langle u_{n+h}, u_n \rangle = \int \big( U^h f \cdot \overline{f} \big) \cdot U^n \big( U^{2h} g \cdot \overline{g} \big) \, d\mu . $$ {#eq:fmr-roth-differences}
Since $T$ is ergodic, the mean ergodic theorem (@thm:bkh-von-neumann) says that the means over $n$ tend to the product of the integrals. This product is $\langle U^h f, f \rangle \, \langle U^{2h} g, g \rangle$. So the number $\gamma_h$ of @lem:wmx-van-der-corput is its absolute value.

*Means over the differences.* Let $f \in H_c$. Then $\gamma_h \le \lVert g \rVert^2 \, \lvert \langle U^h f, f \rangle \rvert$. By @prop:kpm-splitting the numbers $\langle U^h f, f \rangle$ tend to $0$ in density, so the means of their absolute values tend to $0$ (@lem:wmx-density-one). Let $g \in H_c$ instead, and let $b_m = \lvert \langle U^m g, g \rangle \rvert$. Then $\gamma_h \le \lVert f \rVert^2 \, b_{2h}$. The numbers $b_m$ are not negative, so
$$ \frac1H \sum_{h=0}^{H-1} b_{2h} \le 2 \cdot \frac{1}{2H} \sum_{m=0}^{2H-1} b_m \to 0 . $$ {#eq:fmr-double-times}
In both cases @lem:wmx-van-der-corput gives the claim.

*Part 2.* Let $f = \mathbb{E}[1_A \mid \mathcal{K}]$. Then $0 \le f \le 1$ and $\int f \, d\mu = \mu(A) > 0$. We take the scalar product of @eq:fmr-characteristic for the pair $1_A, 1_A$ with the function $1_A$. The difference of the means of $\mu(A \cap T^{-n}A \cap T^{-2n}A)$ and of $\int 1_A \, U^n f \, U^{2n} f \, d\mu$ tends to $0$. The function $U^n f \, U^{2n} f$ is $\mathcal{K}$-measurable, since $T^{-1}\mathcal{K} \subseteq \mathcal{K}$. So the last integral is $\int f \, U^n f \, U^{2n} f \, d\mu$. We have $f \in H_d$, so the orbit of $f$ is totally bounded. By @thm:fmr-compact the lower limit of the means is positive.
:::

::: corollary cor:fmr-roth-integers (Roth's theorem)
Let $E \subseteq \mathbb{Z}$ with $d^*(E) > 0$. Then $E$ contains three numbers $a, a + n, a + 2n$ with $n \ge 1$.
:::

::: proof
Part 2 of @thm:fmr-roth holds for ergodic systems. By @prop:fmr-ergodic-reduction it holds for all systems. We saw after @eq:fmr-positive that this is enough.
:::

The proof of Roth's theorem is complete. A reader who wants only three terms can go on with @sec:fmr-after.

## The limit is an area

::: example ex:fmr-area (The area for an interval)
Take an irrational rotation of the circle and $A = [0, 0.1)$. By @eq:fmr-rotation-mean the means tend to $\int_0^1 c(t) \, dt$. This is the area of the set of the pairs $(x, t)$ with $x$, $x + t$ and $x + 2t$ in $A$. So the limit counts all progressions of three terms in $A$. The set is a parallelogram with the corners $(0, 0)$, $(0, 0.05)$, $(0.1, 0)$ and $(0.1, -0.05)$, as in @fig:fmr-kronecker. Its area is $0.1 \cdot 0.05 = 0.005$.
:::

::: figure fig:fmr-kronecker {fig=n16-fmr-kronecker width=0.95 panels=2}
The pairs $(x, t)$ of @ex:fmr-area. Left: the parallelogram. For each $t$ the width of the row is $c(t)$. Right: the first $200$ values of $t = n\alpha$ modulo $1$ with $\alpha = \sqrt2 - 1$, and the width $c(t)$ for each of them.
:::

## Why this is not enough for four terms

::: example ex:fmr-four-terms (Four terms see more than the Kronecker factor)
Let $\alpha$ be irrational and $F(x, y) = (x + \alpha, y + x)$ on the torus. By induction
$$ F^n(x, y) = \Big( x + n\alpha, \; y + nx + \frac{n(n-1)}{2} \alpha \Big) . $$ {#eq:fmr-skew-powers}
Let $f(x, y) = e^{2\pi i y}$. By @ex:kpm-skew $f \in H_c$, so $\mathbb{E}[f \mid \mathcal{K}] = 0$. For fixed $(x, y)$ the second coordinate $q(n)$ of $F^n(x, y)$ is a polynomial of degree $2$ in $n$, before we reduce modulo $1$. So its third differences are $0$, that is, $q(0) - 3q(n) + 3q(2n) - q(3n) = 0$. Hence for all $n$
$$ f \cdot U^n \big( \overline{f}^{\,3} \big) \cdot U^{2n} \big( f^3 \big) \cdot U^{3n} \overline{f} = 1 . $$ {#eq:fmr-four-terms}
The means of this product are $1$. But all four functions $f$, $\overline{f}^{\,3}$, $f^3$ and $\overline{f}$ have the projection $0$ to the Kronecker factor. So @eq:fmr-characteristic has no analogue for three functions and the times $n, 2n, 3n$.
:::

Host and Kra found a larger factor that has the role of $\mathcal{K}$ for each length (@sec:fmr-after). Furstenberg's proof takes another way. It shows that the property @eq:fmr-positive climbs from each factor to a larger one, until it reaches the whole system.

::: check chk:fmr-roth
1. Where does the proof of part 1 use that $T$ is ergodic?
2. Let $T$ be weakly mixing. What is $\mathcal{K}$, and what does part 1 say?
3. Verify $q(0) - 3q(n) + 3q(2n) - q(3n) = 0$ for $q(n) = n(n-1)$.
:::
