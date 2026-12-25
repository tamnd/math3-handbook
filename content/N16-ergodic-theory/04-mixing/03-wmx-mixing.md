---
title: Mixing
---

::: definition def:wmx-mixing (Mixing system)
A system is a **mixing system** if for all $A, B \in \mathcal{B}$
$$ \mu(A \cap T^{-n}B) \to \mu(A)\mu(B) \qquad \text{as } n \to \infty . $$ {#eq:wmx-mixing}
We also say that $T$ is mixing, or strongly mixing.
:::

A mixing system is ergodic, by form 4 of @prop:wmx-cesaro. If $\mu(A) > 0$, then @eq:wmx-mixing says $\mu(T^{-n}B \cap A) / \mu(A) \to \mu(B)$: a cloud of points that starts in $A$ has the share $\mu(B)$ in $B$ after a long time, whatever $A$ is.

Mixing also has a topological form. Let $X$ be a compact metric space, let $T$ be continuous and mixing, and let each nonempty open set have positive measure. For open $V, W$, not empty, $\mu(V \cap T^{-n}W) \to \mu(V)\mu(W) > 0$. So $V$ meets $T^{-n}W$ for all large $n$, and $T$ is [[topologically-mixing|topologically mixing]].

## Which sets to test

::: proposition prop:wmx-dense-family (Mixing on a dense family)
For each system the following are equivalent.

1. The system is mixing.
2. For all $f, g \in L^2$ we have $\langle U^n f, g \rangle \to \int f \, d\mu \int \overline{g} \, d\mu$.
3. The limit of 2 holds for all $f, g$ in some family whose linear span is dense in $L^2$.
:::

The proof is @exr:wmx-dense-family. It is the step from 3 to 2 of @prop:wmx-cesaro without the mean. So it is enough to test cylinders, rectangles or waves. The next test uses one set at a time.

::: proposition prop:wmx-renyi (Rényi)
Let $A \in \mathcal{B}$ and $\mu(A \cap T^{-n}A) \to \mu(A)^2$. Then $\mu(C \cap T^{-n}A) \to \mu(C)\mu(A)$ for each $C \in \mathcal{B}$. So a system is mixing if $\mu(A \cap T^{-n}A) \to \mu(A)^2$ for each $A \in \mathcal{B}$. The map need not be invertible.
:::

::: proof
Let $f = 1_A - \mu(A)$. Then $\int f \, d\mu = 0$ and $\langle U^n f, f \rangle = \mu(A \cap T^{-n}A) - \mu(A)^2 \to 0$. Let $G$ be the set of all $g \in L^2$ with $\langle U^n f, g \rangle \to 0$. It is a linear space. It is closed, since $\lvert \langle U^n f, g \rangle - \langle U^n f, g' \rangle \rvert \le \lVert f \rVert \lVert g - g' \rVert$ for all $n$.

The constants are in $G$, because $\int U^n f \, d\mu = 0$. Each $U^j f$ is in $G$: the operator $U$ keeps inner products, so $\langle U^n f, U^j f \rangle = \langle U^{n-j} f, f \rangle \to 0$ for $n \ge j$. Let $H$ be the closed span of the constants and all $U^j f$ with $j \ge 0$. Then $H \subseteq G$. If $g$ is orthogonal to $H$, then $\langle U^n f, g \rangle = 0$ for all $n$, so $g \in G$. By @thm:hilb-decomposition each vector is a sum of one from $H$ and one from $H^\perp$, so $G = L^2$. For $g = 1_C$ this is the claim.
:::

## Shifts and toral maps

::: theorem thm:wmx-mixing-examples (Mixing in the examples)
1. A Markov shift of $P$ and $\pi$, one-sided or two-sided, is mixing exactly if the matrix $P_S$ of @thm:wmx-markov is primitive. So each Bernoulli shift is mixing.
2. A toral map $Tx = Mx$ with $\det M \ne 0$ is mixing exactly if it is ergodic.
3. No translation of $\mathbb{T}^d$ is mixing.
:::

::: proof
1. We may assume $P_S = P$, as before. Let $P^m$ have positive entries only. Its transpose has columns that add to $1$, so by @thm:perron-positive the rows of $P^{mq}$ tend to $\pi$ as $q \to \infty$. Then the rows of $P^{mq+r} = P^r P^{mq}$ tend to $\pi$ for $r = 0, \dots, m - 1$, because the rows of $P^r$ add to $1$. So $(P^n)_{ij} \to \pi_j$, and @eq:wmx-markov-correlation gives $\mu([u] \cap \sigma^{-n}[v]) \to \mu[u] \mu[v]$. In the two-sided shift the sets $\sigma^s[u]$ and $\sigma^t[v]$ have the same limit. @lem:wmx-pi-dense and @prop:wmx-dense-family finish this half. Conversely, let the shift be mixing. Then $\pi_i (P^n)_{ij} = \mu([i] \cap \sigma^{-n}[j]) \to \pi_i \pi_j > 0$ for each of the finitely many pairs, so for large $n$ all entries of $P^n$ are positive. In a Bernoulli shift all entries of $P_S$ are positive.
2. Let $T$ be ergodic and $B = M^{\mathsf T}$. By the proof of @thm:wmx-toral the points $k, Bk, B^2k, \dots$ are all different for $k \ne 0$. So $\langle U^n e_k, e_l \rangle = \langle e_{B^n k}, e_l \rangle$ is $1$ for at most one $n$ and $0$ for all others, and it tends to $0 = \int e_k \, dm \int \overline{e_l} \, dm$. For $k = 0$ the two sides agree. Now use @prop:wmx-dense-family.
3. For $k \ne 0$ the number $\langle U^n e_k, e_k \rangle = e^{2 \pi i n \, k \cdot \alpha}$ has the modulus $1$ for each $n$, but $\int e_k \, dm = 0$.
:::

::: example ex:wmx-markov (The error of a Markov shift)
Take the matrix with rows $(0.9, 0.1)$ and $(0.5, 0.5)$ of @ex:mps-markov, with $\pi = (\frac56, \frac16)$. Its eigenvalues are $1$ and $0.4$. The matrix $\Pi$ with both rows equal to $\pi$ satisfies $P\Pi = \Pi P = \Pi^2 = \Pi$, and $P - \Pi = 0.4 \, (1 - \Pi)$. So $P^n = \Pi + 0.4^n (1 - \Pi)$, and
$$ \mu([0] \cap \sigma^{-n}[0]) = \pi_0 (P^n)_{00} = \tfrac56 \left( \tfrac56 + \tfrac16 \, 0.4^n \right) = \tfrac{25}{36} + \tfrac{5}{36} \, 0.4^n . $$ {#eq:wmx-markov-error}
The error is a constant times $0.4^n$, on a logarithmic scale a line with the slope $\log 0.4$ (@fig:wmx-markov-error). After $25$ steps it is about $1.6 \cdot 10^{-11}$.
:::

::: figure fig:wmx-markov-error {fig=n16-wmx-markov-error width=0.8}
The error $\mu([0] \cap \sigma^{-n}[0]) - \mu[0]^2$ of @ex:wmx-markov on a logarithmic scale. The dots come from the powers of $P$ in floating point. They leave the line when the error reaches the rounding error near $10^{-15}$.
:::

::: example ex:wmx-brownian (Increments of Brownian motion)
Let $C$ be the space of the continuous paths $w : [0, \infty) \to \mathbb{R}$ with the Wiener measure $\mathbb{W}$ (@def:brown-wiener-measure), and let $(Tw)(t) = w(t + 1) - w(1)$. By @thm:brown-invariance the path $Tw$ is a Brownian motion again, and it is independent of $w$ on $[0, 1]$. So $T$ keeps $\mathbb{W}$. The pieces $\xi_n(s) = w(n + s) - w(n)$ of the path, with $0 \le s \le 1$ and $n \ge 0$, are independent and have the same law, and $T$ sends $(\xi_0, \xi_1, \dots)$ to $(\xi_1, \xi_2, \dots)$. This is a Bernoulli shift whose symbols are paths.

It is mixing. Let $A$ and $B$ depend on the path on $[0, N]$ only. For $n \ge N$ the set $T^{-n}B$ depends on the increments after the time $n$, so it is independent of $A$. The sets of this kind, for all $N$, form a π-system that generates the σ-algebra of $C$.
:::

::: check chk:wmx-mixing
1. Let $\mu(A) = 0$ or $\mu(A) = 1$. Check @eq:wmx-mixing for this $A$ and each $B$.
2. Is the identity map of a system ever mixing?
3. Find $\mu([0] \cap \sigma^{-n}[1])$ for the Markov shift of @ex:wmx-markov, and its limit.
:::
