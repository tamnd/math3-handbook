---
title: A dictionary
---

The coefficients of a point mass keep their size, and those of Lebesgue measure are $0$ from $n = 1$ on. By a theorem of Wiener the means of $\lvert \hat\sigma(n) \rvert^2$ see the point masses and nothing else. A point $x$ with $\sigma(\{x\}) > 0$ is an *atom* of $\sigma$. A finite measure has at most countably many atoms.

::: theorem thm:kpm-wiener (Wiener)
Let $\sigma$ be a finite Borel measure on $\mathbb{T}$.

1. For each $a \in \mathbb{T}$ we have $\frac1N \sum_{n=0}^{N-1} e^{-2\pi i n a} \, \hat\sigma(n) \to \sigma(\{a\})$.
2. $\frac1N \sum_{n=0}^{N-1} \lvert \hat\sigma(n) \rvert^2 \to \sum_x \sigma(\{x\})^2$, with the sum over the atoms of $\sigma$.
:::

::: proof
Let $D_N(t) = \frac1N \sum_{n<N} e^{2\pi i n t}$. Then $\lvert D_N \rvert \le 1$ and $D_N(0) = 1$. For $t \ne 0$ in $\mathbb{T}$ the geometric sum gives $\lvert D_N(t) \rvert \le \frac{2}{N \lvert 1 - e^{2\pi i t} \rvert} \to 0$. So $D_N$ tends to $1_{\{0\}}$ at each point.

1. The mean in part 1 is $\int D_N(x - a) \, d\sigma(x)$. By dominated convergence it tends to $\sigma(\{a\})$.
2. By @thm:fub-fubini $\lvert \hat\sigma(n) \rvert^2 = \int \int e^{2\pi i n(x - y)} \, d\sigma(x) \, d\sigma(y)$. So the mean is the integral of $D_N(x - y)$ for $\sigma \times \sigma$. By dominated convergence it tends to the measure of the diagonal, which is $\int \sigma(\{y\}) \, d\sigma(y) = \sum_y \sigma(\{y\})^2$.
:::

So $\sigma$ has no atoms exactly if the means of $\lvert \hat\sigma(n) \rvert^2$ tend to $0$. By @lem:wmx-density-one this says that $\hat\sigma(n) \to 0$ in density.

::: example ex:kpm-wiener (Two atoms and a density)
Let $\sigma = 0.3 \, \delta_{0.2} + 0.2 \, \delta_{\sqrt2 - 1} + 0.5 \, \rho$, where $\rho$ has the coefficients $0.9^{\lvert n \rvert}$. Then $\hat\sigma(n) = 0.3 e^{0.4 \pi i n} + 0.2 e^{2\pi i n(\sqrt2 - 1)} + 0.5 \cdot 0.9^{\lvert n \rvert}$. The means of $\lvert \hat\sigma(n) \rvert^2$ tend to $0.3^2 + 0.2^2 = 0.13$ (@fig:kpm-atoms).
:::

::: figure fig:kpm-atoms {fig=n16-kpm-atoms width=0.9}
The numbers $\lvert \hat\sigma(n) \rvert^2$ of @ex:kpm-wiener (gray points) and their means over $0 \le n < N$ (line). The dashed line has the height $0.13$.
:::

## Properties of the system

::: proposition prop:kpm-dictionary (The dictionary)
Let a system be given, invertible or not, standard or not. For $a \in \mathbb{T}$ let $P_a$ be the projection of $L^2(\mu)$ onto the closed subspace $\{ h : Uh = e^{2\pi i a} h \}$.

1. For all $f \in L^2(\mu)$ we have $\sigma_f(\{a\}) = \lVert P_a f \rVert^2$. So $e^{2\pi i a}$ is an eigenvalue exactly if some $\sigma_f$ has an atom at $a$.
2. $T$ is ergodic exactly if $\sigma_f(\{0\}) = \big\lvert \int f \, d\mu \big\rvert^2$ for all $f \in L^2(\mu)$.
3. $T$ is weakly mixing exactly if $\sigma_f$ has no atoms for each $f \in L^2(\mu)$ with $\int f \, d\mu = 0$.
4. $T$ is mixing exactly if $\hat\sigma_f(n) \to 0$ as $n \to \infty$ for each $f \in L^2(\mu)$ with $\int f \, d\mu = 0$.
:::

::: proof
1. The operator $V = e^{-2\pi i a} U$ is a contraction, and its fixed vectors are the $h$ with $Uh = e^{2\pi i a}h$. By @thm:bkh-von-neumann $\frac1N \sum_{n<N} V^n f \to P_a f$. The inner product with $f$ gives $\frac1N \sum_{n<N} e^{-2\pi i n a} \, \hat\sigma_f(n) \to \langle P_a f, f \rangle = \lVert P_a f \rVert^2$. By @thm:kpm-wiener the limit is $\sigma_f(\{a\})$.
2. If $T$ is ergodic, then $P_0 f$ is the constant $\int f \, d\mu$. Conversely let $f \in L^2(\mu)$ be invariant, and subtract a constant so that $\int f \, d\mu = 0$. Then $\lVert f \rVert^2 = \lVert P_0 f \rVert^2 = \sigma_f(\{0\}) = 0$. So each invariant function in $L^2$ is constant, and $T$ is ergodic by @thm:mps-ergodic-forms.
3. Let $T$ be weakly mixing and $\int f \, d\mu = 0$. By @thm:wmx-eigenfunctions each $P_a f$ is a constant $c$. Since $U1 = 1$, this is possible with $c \ne 0$ only for $a = 0$. But $\langle P_0 f, 1 \rangle = \langle f, 1 \rangle = 0$, so $c = 0$ there too, and $\sigma_f$ has no atoms. Now let $T$ not be weakly mixing, and let $h$ be an eigenfunction that is not constant. If its eigenvalue is not $1$, then $h$ is orthogonal to the constants, and $\sigma_h$ is a point mass. If it is $1$, take $h - \int h \, d\mu$.
4. If $T$ is mixing, then $\langle U^n f, f \rangle \to 0$ by @prop:wmx-dense-family. Conversely, let $A \in \mathcal{B}$ and $f = 1_A - \mu(A)$. Then $\hat\sigma_f(n) = \mu(A \cap T^{-n}A) - \mu(A)^2 \to 0$ for each $A$, and $T$ is mixing by @prop:wmx-renyi.
:::

Part 1 and @thm:kpm-wiener give a second proof that $\langle U^n f, f \rangle \to 0$ in density, as in @eq:wmx-weak-functions, if each eigenfunction is constant and $\int f \, d\mu = 0$. The proof of @thm:wmx-eigenfunctions used a compact operator. Here the mean ergodic theorem does the work.

::: example ex:kpm-dictionary (Six systems)
- *Irrational rotation.* For $f = e_1$ the measure is $\delta_\alpha$. It has no atom at $0$. The atom at $\alpha$ shows that the rotation is not weakly mixing.
- *Doubling map, two-sided Bernoulli shifts and cat map.* By @ex:kpm-first-measures $\sigma_f = m$ for some functions $f$. @sec:kpm-lebesgue finds a density for each $f$ with $\int f \, d\mu = 0$.
- *Markov shift.* The measure of @ex:kpm-markov has a density, and the shift is mixing.
- *Chacon's map.* It is weakly mixing and not mixing (@thm:wmx-chacon). For a level $A$ of tower $1$ and $f = 1_A - m(A)$ the measure $\sigma_f$ has no atoms. But the proof of that theorem gives $\hat\sigma_f(h_n) \ge \frac{2}{27} - \frac{4}{81} = \frac{2}{81}$ at all heights $h_n$ with $n \ge 1$, so its coefficients do not tend to $0$.
:::

If $\sigma_f$ has a density, then $\hat\sigma_f(n) \to 0$ (@exr:kpm-riemann-lebesgue). So a system is mixing if $\sigma_f$ has a density for each $f$ with the integral $0$. For unitary operators in general the converse is false (@exr:kpm-wiener-wintner).

::: check chk:kpm-dictionary
1. A measure on $\mathbb{T}$ has $\lvert \hat\sigma(n) \rvert = 1$ for all $n$. What can you say about it?
2. Let $T$ be the rotation by $\frac14$ and $f = 1_{[0, 1/4)}$. Find $\sigma_f(\{0\})$. Is it $\big( \int f \, dm \big)^2$?
3. Why does part 2 of @prop:kpm-dictionary need all $f$, and not one?
:::
