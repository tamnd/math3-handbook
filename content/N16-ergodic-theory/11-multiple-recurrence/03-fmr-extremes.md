---
title: Two easy cases
---

We have to prove @eq:fmr-positive for each system. We may choose the system: it is enough to treat ergodic systems on standard spaces. For two kinds of ergodic systems the proof is short.

## Reduction to ergodic systems

::: proposition prop:fmr-ergodic-reduction (Ergodic systems are enough)
Let $k \ge 1$. Suppose that @eq:fmr-positive holds for each set of positive measure in each standard invertible ergodic system. Then it holds for each set of positive measure in each system.
:::

::: proof
Let $(X, \mathcal{B}, \mu, T)$ be a system and $\mu(A) > 0$.

*A standard space.* Let $\varphi(x) = \big( 1_A(T^n x) \big)_{n \ge 0}$. This is a measurable map to $Y = \{0, 1\}^{\mathbb{N}}$, and $\varphi(Tx) = \sigma \varphi(x)$ for the shift $\sigma$. So $\sigma$ keeps the measure $\nu = \varphi_* \mu$. Let $C = \{ y : y_0 = 1 \}$. Then $T^{-m}A = \varphi^{-1}(\sigma^{-m}C)$ for each $m \ge 0$. So $\mu(A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A)$ does not change if we replace $A$, $\mu$ and $T$ by $C$, $\nu$ and $\sigma$. The new system is standard.

*An inverse.* By @thm:mps-natural-extension there is a factor map from a standard invertible system to the shift on $(Y, \nu)$. As before, the preimage of $C$ gives the same numbers. So we may suppose that $(X, \mathcal{B}, \mu, T)$ itself is standard and invertible.

*Ergodic parts.* Let $\mu_x$ be the ergodic parts of $\mu$ (@thm:edc-ergodic-decomposition). For almost every $x$ the system $(X, \mathcal{B}, \mu_x, T)$ is standard, invertible and ergodic. Let $a_N(x)$ be the mean in @eq:fmr-positive for the measure $\mu_x$. By hypothesis $\liminf_N a_N(x) > 0$ for almost every $x$ with $\mu_x(A) > 0$. These $x$ form a set of positive measure, since $\int \mu_x(A) \, d\mu(x) = \mu(A) > 0$. By @eq:edc-decomposition the mean for $\mu$ is $\int a_N \, d\mu$. Fatou's lemma (@thm:mct-fatou) gives
$$ \liminf_{N \to \infty} \int a_N \, d\mu \ge \int \liminf_{N \to \infty} a_N \, d\mu > 0 . $$
:::

## The weakly mixing case

Let $T$ be weakly mixing. Then @eq:wmx-szemeredi says that the means in @eq:fmr-positive tend to $\mu(A)^k$. This is the value for $k$ independent events. So the theorem holds here, and the limit is known.

## The compact case

At the other end are functions whose orbit almost returns to its start. Then all the sets $T^{-jn}A$ are near $A$ for one good time $n$. We compare products with the following bound, here and in the proof of @thm:fmr-weak-mixing-extension.

::: lemma lem:fmr-telescope (Products of near functions)
Let $\rho$ be a probability measure, and let $f_1, \dots, f_k, g_1, \dots, g_k$ be measurable functions with $\lvert f_j \rvert \le 1$ and $\lvert g_j \rvert \le 1$. Then in the norm of $L^2(\rho)$
$$ \Big\lVert \prod_{j=1}^{k} f_j - \prod_{j=1}^{k} g_j \Big\rVert \le \sum_{j=1}^{k} \lVert f_j - g_j \rVert . $$ {#eq:fmr-telescope}
In particular the integrals of the two products differ by at most the right side.
:::

::: proof
The difference of the products is the sum of $g_1 \cdots g_{j-1} \, (f_j - g_j) \, f_{j+1} \cdots f_k$ over $j$, because neighboring terms cancel. In each term the other factors are at most $1$ in absolute value. For the integrals use $\lvert \int h \, d\rho \rvert \le \lVert h \rVert$.
:::

A set in a metric space is *totally bounded* if for each $\varepsilon > 0$ finitely many balls of radius $\varepsilon$ cover it. The orbit of $f$ is the set of the functions $U^n f = f \circ T^n$ with $n \ge 0$.

::: theorem thm:fmr-compact (The compact case)
Let $(X, \mathcal{B}, \mu, T)$ be any system, and let $f : X \to [0, 1]$ be measurable with $\int f \, d\mu > 0$. Suppose that the orbit of $f$ is totally bounded in $L^2(\mu)$. Then for each $k \ge 1$ the set of the $n \ge 1$ with
$$ \int f \cdot U^n f \cdot U^{2n} f \cdots U^{(k-1)n} f \, d\mu > \frac12 \int f^k \, d\mu $$ {#eq:fmr-compact}
is syndetic. So the lower limit of the means of the left side over $0 \le n < N$ is positive.
:::

::: proof
*Good times.* Let $\varepsilon > 0$. Finitely many balls of radius $\frac\varepsilon2$ cover the orbit. Take a point of the orbit in each of them that contains one. This gives $n_1, \dots, n_r \ge 0$ such that each $U^m f$ with $m \ge 0$ has a distance less than $\varepsilon$ from one of the $U^{n_i} f$. Let $L$ be the largest $n_i$. Let $M \ge 1$, and choose $i$ for $m = M + L$. The number $n = M + L - n_i$ is in $[M, M + L]$. Since $U$ is an isometry, $\lVert U^n f - f \rVert = \lVert U^{M + L} f - U^{n_i} f \rVert < \varepsilon$. So among any $L + 1$ consecutive positive integers there is an $n$ with $\lVert U^n f - f \rVert < \varepsilon$.

*Products.* For such an $n$ we have $\lVert U^{jn} f - f \rVert \le \sum_{i<j} \lVert U^{in}(U^n f - f) \rVert \le j \varepsilon$. By @lem:fmr-telescope the left side of @eq:fmr-compact differs from $\int f^k \, d\mu$ by at most $\sum_{j<k} j \varepsilon = \frac{k(k-1)}{2} \varepsilon$. We have $\int f^k \, d\mu \ge ( \int f \, d\mu )^k > 0$ by Hölder's inequality. So $\varepsilon = \frac{1}{k^2} \int f^k \, d\mu$ gives @eq:fmr-compact.

*Means.* The left side of @eq:fmr-compact is never negative. A block of $L + 1$ consecutive positive integers contains a good time, so the lower limit of the means is at least $\frac{1}{2(L+1)} \int f^k \, d\mu$.
:::

Which functions have a totally bounded orbit? Let $f$ be in the closed span $H_d$ of the eigenfunctions, and let $\varepsilon > 0$. There is a finite sum $g = \sum_i c_i e_i$ of eigenfunctions with $\lVert f - g \rVert < \varepsilon$. The orbit of $g$ lies in the set of the functions $\sum_i c_i z_i e_i$ with $\lvert z_i \rvert = 1$, which is compact. So finitely many balls of radius $\varepsilon$ cover the orbit of $g$. The balls of radius $2\varepsilon$ with the same centers cover the orbit of $f$, since $\lVert U^n f - U^n g \rVert < \varepsilon$. Hence @thm:fmr-compact holds for all $f \in H_d$ with values in $[0, 1]$. In particular it proves @eq:fmr-positive for each system with discrete spectrum.

::: example ex:fmr-two-cases (A rotation and a Markov shift)
Let $T$ be the rotation of the circle by an irrational $\alpha$, let $m$ be the length and $A = [0, 0.1)$. Write $\lVert t \rVert$ for the distance of $t$ from the nearest integer. The points $x$, $x + t$ and $x + 2t$ are all in $A$ for a set of $x$ of measure
$$ c(t) = m\big( A \cap (A - t) \cap (A - 2t) \big) = \max(0, \; 0.1 - 2 \lVert t \rVert) . $$ {#eq:fmr-rotation}
The multiples $n\alpha$ are equidistributed (@thm:erg-weyl). So the means of $c(n\alpha)$ tend to
$$ \int_0^1 c(t) \, dt = 2 \int_0^{0.05} (0.1 - 2t) \, dt = 0.005 . $$ {#eq:fmr-rotation-mean}
For a weakly mixing map and a set of measure $0.1$ the limit is $0.1^3 = 0.001$. For two sets in place of three, both limits are $0.01$. So only the triple returns see a difference. @fig:fmr-two-cases shows the numbers for each $n$.
:::

::: figure fig:fmr-two-cases {fig=n16-fmr-two-cases width=0.95 panels=2}
The measure of $A \cap T^{-n}A \cap T^{-2n}A$ for sets of measure $0.1$. Left: the rotation by $\sqrt2 - 1$. Right: a mixing Markov shift with two states. The dashed lines are the limits of the means, $0.005$ and $0.001$.
:::

## The plan of the proof

A general system is neither compact nor weakly mixing. In the skew product $F(x, y) = (x + \alpha, y + x)$ of @ex:kpm-skew the functions of $x$ have totally bounded orbits, and the wave $e^{2\pi i y}$ is orthogonal to each of its images under $F^n$ with $n \ne 0$. But over each fixed $x$ the images of $e^{2\pi i y}$ are multiples of one function. So $F$ is compact relative to its first coordinate. Furstenberg's idea is to build each system in steps that are compact or weakly mixing relative to the step before (@fig:fmr-tower).

::: figure fig:fmr-tower {fig=n16-fmr-tower width=0.8}
The tower. It begins with the factor of one point. As long as the extension from $\mathcal{Y}$ to $\mathcal{B}$ is not weakly mixing, there is a compact extension $\mathcal{Z}$ of $\mathcal{Y}$. At a limit step we take the σ-algebra that the chain generates.
:::

From now on let the system be standard, invertible and ergodic. We work with invariant σ-algebras $\mathcal{Y} \subseteq \mathcal{B}$ in place of factor maps (@thm:edc-factors). Call $\mathcal{Y}$ *good* for the moment if @eq:fmr-positive holds for each $A \in \mathcal{Y}$ of positive measure and each $k$. The proof has six steps.

1. The trivial σ-algebra is good.
2. The union of a chain of good σ-algebras generates a good one (@lem:fmr-chain).
3. If $\mathcal{B}$ is a weakly mixing extension of a good $\mathcal{Y}$, then $\mathcal{B}$ is good (@thm:fmr-weak-mixing-extension).
4. A compact extension of a good $\mathcal{Y}$ is good (@thm:fmr-compact-extension).
5. If $\mathcal{B}$ is not a weakly mixing extension of $\mathcal{Y}$, then there is a larger $\mathcal{Z}$ that is a compact extension of $\mathcal{Y}$ (@thm:fmr-dichotomy).
6. By Zorn's lemma there is a maximal good σ-algebra. By steps 3, 4 and 5 it is $\mathcal{B}$.

Before we do this, we treat three terms. There one compact factor is enough.

::: check chk:fmr-extremes
1. Let $T$ be the identity. What are the means in @eq:fmr-positive?
2. In @ex:fmr-two-cases replace $0.1$ by $\delta \le \frac13$. What is the limit for the rotation?
3. Let $T$ be a cycle of $q$ points of equal weight, and let $A$ be one point. Compute the limit in @eq:fmr-positive for all $k \ge 2$.
:::
