---
title: The mean ergodic theorem
---

The operator $U_T f = f \circ T$ of $L^2(\mu)$ is linear and keeps the norm, and $A_N f = \frac1N \sum_{n<N} U_T^n f$. Convergence in $L^2$ needs no more than this. Let $H$ be a Hilbert space and let $U : H \to H$ be linear with $\lVert Uf \rVert \le \lVert f \rVert$ for all $f$. We call such a $U$ a contraction of $H$ and write $A_N f = \frac1N \sum_{n=0}^{N-1} U^n f$ here too.

Two kinds of vectors are easy. If $Uf = f$, then $A_N f = f$. If $f = g - Ug$, the sum telescopes, and
$$ A_N f = \frac{g - U^N g}{N} , \qquad \lVert A_N f \rVert \le \frac{2 \lVert g \rVert}{N} . $$ {#eq:bkh-telescope}
The proof shows that these vectors fill $H$, up to limits. For this we need the adjoint $U^*$, which satisfies $\langle Uf, g \rangle = \langle f, U^*g \rangle$.

::: lemma lem:bkh-fixed (Fixed vectors of a contraction)
For a contraction $U$ of $H$ and $f \in H$ we have $Uf = f$ exactly if $U^*f = f$.
:::

::: proof
The adjoint has the same norm, so it is a contraction. Let $Uf = f$. Then
$$ \lVert U^*f - f \rVert^2 = \lVert U^*f \rVert^2 - 2 \operatorname{Re} \langle f, U^*f \rangle + \lVert f \rVert^2 \le 2 \lVert f \rVert^2 - 2 \operatorname{Re} \langle Uf, f \rangle = 0 . $$
Since $U^{**} = U$, the same argument for $U^*$ gives the converse.
:::

::: theorem thm:bkh-von-neumann (Mean ergodic theorem)
Let $U$ be a contraction of a Hilbert space $H$, and let $P$ be the orthogonal projection onto the closed subspace $H^U = \{ f : Uf = f \}$. Then $\lVert A_N f - Pf \rVert \to 0$ for each $f \in H$. The convergence is uniform in the starting time: for all $M \ge 0$ and $N \ge 1$,
$$ \Big\lVert \frac1N \sum_{n=M}^{M+N-1} U^n f - Pf \Big\rVert \le \lVert A_N f - Pf \rVert . $$ {#eq:bkh-uniform}
:::

This is von Neumann's **mean ergodic theorem**.

::: proof
Let $R = \{ g - Ug : g \in H \}$. A vector $f$ is orthogonal to $R$ exactly if $\langle g - Ug, f \rangle = \langle g, f - U^*f \rangle = 0$ for all $g$, that is, if $U^*f = f$. By @lem:bkh-fixed this means $Uf = f$. So $R^\perp = H^U$, and $(H^U)^\perp = \overline{R}$ by @prop:hilb-perp-perp.

By @thm:hilb-decomposition we can write $f = Pf + h$ with $h \in \overline{R}$. Then $A_N f - Pf = A_N h$. Let $\varepsilon > 0$ and choose $r \in R$ with $\lVert h - r \rVert \le \varepsilon$. The operator $A_N$ is a mean of contractions, so $\lVert A_N h \rVert \le \varepsilon + \lVert A_N r \rVert$, and $A_N r \to 0$ by @eq:bkh-telescope. So $\limsup_N \lVert A_N h \rVert \le \varepsilon$ for each $\varepsilon > 0$.

The vector in @eq:bkh-uniform is $U^M(A_N f - Pf)$, and $U^M$ is a contraction.
:::

@fig:bkh-mean shows the splitting for a rotation of $\mathbb{R}^3$.

::: figure fig:bkh-mean {fig=n16-bkh-mean width=0.9}
A rotation $U$ of $\mathbb{R}^3$ about the axis $H^U$. The orbit of $f$ stays on a circle. The averages $A_N f$ move from $f$ to the projection $Pf$ on the axis.
:::

For a system and $U = U_T$ the fixed vectors are the invariant functions in $L^2$. By @lem:bkh-invariant they are the functions of $L^2(X, \mathcal{I}, \mu)$, and the projection onto this space is the conditional expectation (@thm:cexp-l2-projection). So $A_N f \to \mathbb{E}[f \mid \mathcal{I}]$ in $L^2$ for each $f \in L^2$. The map need not be invertible, since $U_T$ is a contraction in any case.

::: corollary cor:bkh-lp (Mean ergodic theorem in $L^p$)
Let $1 \le p < \infty$ and $f \in L^p(\mu)$. Then $\lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_p \to 0$. In an ergodic system the limit is $\int f \, d\mu$.
:::

The proof cuts $f$ off at a height $K$ and uses the case $p = 2$ for the bounded part. It is @exr:bkh-lp, with a solution. The statement is false for $p = \infty$: for the doubling map, $f = 1_{[1/2, 1)}$ and each $N$ the function $A_N f$ is $0$ on the interval $[0, 2^{-N})$ of positive measure, so $\lVert A_N f - \frac12 \rVert_\infty = \frac12$.

## Sums that stay bounded

The sum in @eq:bkh-telescope does not grow with $N$. In $L^2$ this happens for no other functions.

::: definition def:bkh-coboundary (Coboundary)
A **coboundary of a system** is a function $f$ with $f = h \circ T - h$ almost everywhere for a measurable function $h$. We say that $f$ is a coboundary in $L^2$ if there is such an $h$ in $L^2(\mu)$.
:::

If $f = h \circ T - h$, then $S_N f = h \circ T^N - h$.

::: proposition prop:bkh-coboundary (Bounded sums in $L^2$)
Let $f \in L^2(\mu)$. The norms $\lVert S_N f \rVert_2$ with $N \ge 1$ are bounded exactly if $f$ is a coboundary in $L^2$.
:::

::: proof
If $f = h \circ T - h$ with $h \in L^2$, then $\lVert S_N f \rVert_2 \le 2 \lVert h \rVert_2$.

Conversely, let $\lVert S_N f \rVert_2 \le C$ for all $N$, and write $U = U_T$. Let $H_0$ be the closure of the span of $f, Uf, U^2f, \dots$. It is a separable Hilbert space, and $U H_0 \subseteq H_0$. The means $G_N = \frac1N \sum_{n=1}^{N} S_n f$ lie in $H_0$ and have norms at most $C$.

The maps $u \mapsto \langle u, G_N \rangle$ are a bounded sequence in the dual space of $H_0$. Since $H_0$ is separable, @prop:wtop-sequential gives a subsequence $(N_j)$ and a bounded linear functional $\varphi$ with $\langle u, G_{N_j} \rangle \to \varphi(u)$ for each $u \in H_0$. By @thm:hilb-riesz-frechet there is a $g \in H_0$ with $\varphi(u) = \langle u, g \rangle$. Let $V$ be the restriction of $U$ to $H_0$, with its adjoint $V^*$ on $H_0$. Then
$$ \langle u, U G_{N_j} \rangle = \langle V^*u, G_{N_j} \rangle \to \langle V^*u, g \rangle = \langle u, Ug \rangle . $$
So $\langle u, G_{N_j} - U G_{N_j} \rangle \to \langle u, g - Ug \rangle$ for each $u \in H_0$. On the other hand $U S_n f = S_{n+1} f - f$, and therefore
$$ G_N - U G_N = \frac1N \sum_{n=1}^{N} \big( S_n f - S_{n+1} f + f \big) = f - \frac{S_{N+1} f - f}{N} . $$
The last term has a norm of at most $\frac{C + \lVert f \rVert_2}{N}$, so $G_N - U G_N \to f$ in norm. The two limits agree: $f = g - Ug$. Take $h = -g$.
:::

::: example ex:bkh-interval (An interval that a rotation counts well)
Let $R_\alpha$ be the rotation by an irrational $\alpha \in (0, 1)$ and $h(x) = x$ for $x \in [0, 1)$. The step from $x$ to $R_\alpha x$ adds $\alpha$, and it also subtracts $1$ if $x \ge 1 - \alpha$. So $h \circ R_\alpha - h = \alpha - 1_{[1 - \alpha, 1)}$. Let $J = [a, a + \alpha)$ be a half-open interval of length $\alpha$ on the circle. It is $[1 - \alpha, 1)$ moved by a rotation. So the visits to $J$ satisfy
$$ \lvert S_N 1_J(x) - N\alpha \rvert < 1 \qquad \text{for all } x \text{ and all } N , $$ {#eq:bkh-interval}
since the left side is $\lvert h(x') - h(R_\alpha^N x') \rvert$ for a point $x'$.
:::

For an interval of another length the sums can behave in another way. Let $\alpha = \frac{\sqrt5 - 1}{2}$ and start at $x = 0$. The table gives the largest value of $\lvert S_n 1_J(0) - n \, m(J) \rvert$ for $n \le N$, where $J = [0, \ell)$.

| $\ell$ | $N = 10^2$ | $N = 10^4$ | $N = 10^6$ |
| --- | --- | --- | --- |
| $\alpha$ | $0.6099$ | $0.6180$ | $0.6180$ |
| $\frac12$ | $1.5$ | $2$ | $3$ |

A finite table cannot show that the second row is unbounded. It shows that the two rows differ.

::: check chk:bkh-mean
1. Let $U$ be the shift $U(x_0, x_1, \dots) = (0, x_0, x_1, \dots)$ on $\ell^2$. Find $H^U$ and the limit of $A_N f$.
2. Where does the proof of @lem:bkh-fixed use that $U$ is a contraction? Test the matrix with the rows $(1, 1)$ and $(0, 1)$.
3. Is $e_k$ with $k \ne 0$ a coboundary in $L^2$ for the rotation $R_\alpha$ with irrational $\alpha$?
:::
