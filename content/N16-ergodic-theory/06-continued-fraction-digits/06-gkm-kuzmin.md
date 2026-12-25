---
title: The problem of Gauss
---

Gauss asked another question: if $x$ is random with the uniform law, what is the law of $G^n x$ at one fixed time $n$? For large $n$ it should be near $\mu$. The largest differences over $t$ between $m\{ x : G^n x < t \}$ and $\log_2(1 + t)$ are:

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- |
| largest error | 0.0861 | 0.0305 | 0.0087 | 0.0027 | 0.0008 | 0.0002 |

Each error is about $0.3$ times the one before.

## The operator with the constant function

By @prop:mps-transfer the law of $G^n x$ has the density $\mathcal{L}^n g$, if the law of $x$ has the density $g$. Let $\rho$ be the density of $\mu$. We work with $f = \frac{g}{\rho}$, the density with respect to $\mu$, whose limit should be the constant $1$. So we use the normalized operator $Pf = \frac{1}{\rho} \mathcal{L}(\rho f)$. The preimages of $x$ are $\frac{1}{k + x}$, and this gives
$$ Pf(x) = \sum_{k=1}^\infty \pi_k(x) \, f\Big( \frac{1}{k + x} \Big) , \qquad \pi_k(x) = \frac{1 + x}{(k + x)(k + 1 + x)} . $$ {#eq:gkm-operator}
The weights are positive, and
$$ \pi_1 + \dots + \pi_k = \frac{k}{k + 1 + x} . $$ {#eq:gkm-weights}
This follows by induction. So the sum of all weights is $1$, and $Pf(x)$ is a mean of values of $f$. So $P$ should make $f$ flatter, and we measure this with the derivative. Let $C^1$ be the space of the functions on $[0, 1]$ with a continuous derivative, and $\lVert f \rVert_\infty$ the maximum of $\lvert f \rvert$.

::: lemma lem:gkm-contraction (The operator makes functions flatter)
If $f \in C^1$, then $Pf \in C^1$ and
$$ \lVert (Pf)' \rVert_\infty \le \theta \, \lVert f' \rVert_\infty , \qquad \theta = 2 \zeta(3) - \zeta(2) = 0.7592 , $$ {#eq:gkm-contraction}
where $\zeta(s) = \sum_{k \ge 1} k^{-s}$.
:::

::: proof
*The derivative.* Write $f_k = f(\frac{1}{k + x})$. The derivative of the term $k$ in @eq:gkm-operator is $\pi_k' f_k - \pi_k \frac{f'(1/(k + x))}{(k + x)^2}$. We have $0 < \pi_k \le \frac{2}{k^2}$ and $\lvert \pi_k' \rvert \le \frac{5}{k^2}$. So these derivatives are bounded by a constant times $k^{-2}$. By @cor:fs-termwise we may differentiate under the sum, and the result is continuous.

*The first part.* Let $s_k = \pi_1 + \dots + \pi_k$. By @eq:gkm-weights $s_k' = - \frac{k}{(k + 1 + x)^2}$, and this tends to $0$. Summation by parts gives $\sum_k \pi_k' f_k = \sum_k s_k' (f_k - f_{k+1})$. The points $\frac{1}{k + x}$ and $\frac{1}{k + 1 + x}$ have the distance $\frac{1}{(k + x)(k + 1 + x)}$. So
$$ \Big\lvert \sum_k \pi_k' f_k \Big\rvert \le \lVert f' \rVert_\infty \sum_k \frac{k}{(k + x)(k + 1 + x)^3} . $$
*The second part* is at most $\lVert f' \rVert_\infty \sum_k \pi_k (k + x)^{-2}$. We sum by parts again, with $(k + x)^{-2} - (k + 1 + x)^{-2} = \frac{2k + 1 + 2x}{(k + x)^2 (k + 1 + x)^2}$:
$$ \sum_k \frac{\pi_k}{(k + x)^2} = \sum_k \frac{k \, (2k + 1 + 2x)}{(k + x)^2 (k + 1 + x)^3} . $$
*The maximum.* Each term of the first sum decreases in $x$. So does each term of the second one, since $\frac{2k + 1 + 2x}{k + x} = 2 + \frac{1}{k + x}$ decreases. So both sums are largest at $x = 0$, where $\pi_k = \frac{1}{k(k + 1)}$. They are
$$ \sum_k \frac{1}{(k + 1)^3} = \zeta(3) - 1 \qquad \text{and} \qquad \sum_k \frac{1}{k^3 (k + 1)} = \sum_k \Big( \frac{1}{k^3} - \frac{1}{k^2} + \frac{1}{k(k + 1)} \Big) = \zeta(3) - \zeta(2) + 1 . $$
Together they give $\theta$.
:::

::: theorem thm:gkm-kuzmin (Gauss-Kuzmin theorem)
Let $\nu$ be a probability on $[0, 1)$ with a density $f_0 \in C^1$ with respect to $\mu$. Then for all $n \ge 0$ and all Borel sets $E$
$$ \lvert \nu(G^{-n}E) - \mu(E) \rvert \le \theta^n \, \lVert f_0' \rVert_\infty \, \mu(E) . $$ {#eq:gkm-kuzmin}
For Lebesgue measure this is
$$ \lvert m(G^{-n}E) - \mu(E) \rvert \le \theta^n \log 2 \cdot \mu(E) . $$ {#eq:gkm-kuzmin-m}
:::

::: proof
The image of $\nu$ under $G^n$ has the density $f_n = P^n f_0$ with respect to $\mu$. So $\int f_n \, d\mu = 1$. The function $f_n$ is continuous, so $f_n(z) = 1$ for some $z$. By @lem:gkm-contraction and the mean value theorem $\lvert f_n(x) - 1 \rvert \le \lVert f_n' \rVert_\infty \le \theta^n \lVert f_0' \rVert_\infty$ for each $x$. Integrate this over $E$ against $\mu$. For $\nu = m$ we have $f_0(x) = (1 + x) \log 2$ and $f_0' = \log 2$.
:::

The **Gauss-Kuzmin theorem** gives the limit law of the digits. With $E = I(k)$ the probability of $a_{n+1} = k$ differs from $c_k$ by at most $\theta^n c_k \log 2$. The conclusion is false for the point mass at $[0; 1, 1, 1, \dots]$, which $G$ keeps.

The true factor is smaller than $\theta$. Wirsing proved in 1974 that the error behaves like $(-\lambda)^n$ times a fixed function, with $\lambda = 0.3036630028\dots$ [@wirsing1974]. We do not prove this (@fig:gkm-kuzmin).

::: figure fig:gkm-kuzmin {fig=n16-gkm-kuzmin width=0.75}
The largest error of $m\{ G^n x < t \}$ against $\log_2(1 + t)$ for $n \le 8$, on a logarithmic scale. The solid line has the slope of Wirsing's constant, and the dashed line is the bound $\theta^n \log 2$ of @eq:gkm-kuzmin-m.
:::

## The map is mixing

::: corollary cor:gkm-mixing (Mixing)
The system $([0, 1), \mu, G)$ is mixing.
:::

::: proof
Let $I = I(w)$ be an interval of rank $r$, and let $\nu(E) = \frac{\mu(I \cap E)}{\mu(I)}$. The image $\nu'$ of $\nu$ under $G^r$ has the density $\frac{\rho(\psi_w(t)) \, \lvert \psi_w'(t) \rvert}{\mu(I) \, \rho(t)}$ with respect to $\mu$. This function is in $C^1$. So @thm:gkm-kuzmin gives $\nu'(G^{-n}B) \to \mu(B)$ for each Borel set $B$, that is, $\mu(I \cap G^{-(r + n)}B) \to \mu(I) \, \mu(B)$ as $n \to \infty$. The intervals of all ranks, with $\emptyset$ and up to null sets, form a π-system that generates the Borel sets (@eq:gkm-open). By @lem:wmx-pi-dense the functions $1_I$ have a dense span in $L^2(\mu)$, and @prop:wmx-dense-family gives that $G$ is mixing.
:::

::: check chk:gkm-kuzmin
1. Compute $Pf$ for $f(x) = \frac{1}{1 + x}$ at $x = 0$, and write it with $\zeta(2)$.
2. After how many steps does @eq:gkm-kuzmin-m guarantee an error below $10^{-3}$? Compare with the table.
:::
