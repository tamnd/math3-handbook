---
title: The Dirichlet form
---

In this section $P$ is an irreducible transition matrix on a finite set $S$ with the stationary law $\pi$, and
$$
Q(x, y) = \pi(x) P(x, y) \qquad (x, y \in S)
$$
is the flow from $x$ to $y$ in the stationary state, as in @def:mixt-conductance. If $P$ is reversible (@prop:detailed-balance-stationary), then $Q(x, y) = Q(y, x)$. For $f : S \to \mathbb{R}$ we write $\pi(f) = \sum_x \pi(x) f(x)$ and $\operatorname{Var}_\pi(f) = \pi(f^2) - \pi(f)^2$.

::: definition def:canp-dirichlet-form (Dirichlet form of a chain) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, as a quadratic form on functions on a Fintype with Matrix.rowStochastic"}
The **Dirichlet form of a chain** $P$ with the stationary law $\pi$ is the map that sends $f : S \to \mathbb{R}$ to
$$
\mathcal{E}(f) = \frac12 \sum_{x, y \in S} Q(x, y) \big(f(x) - f(y)\big)^2 .
$$
:::

P4 Chapter 4 met this sum in @eq:mixt-dirichlet, where it also equals $\langle (I - P) f, f \rangle_\pi$. This is the Dirichlet form of a chain, not the Dirichlet form of a boundary problem. It measures how much $f$ changes along one step of the chain in the stationary state. The variance has the same shape, with the pairs of independent draws from $\pi$ in place of the steps:
$$
\operatorname{Var}_\pi(f) = \frac12 \sum_{x, y \in S} \pi(x) \pi(y) \big(f(x) - f(y)\big)^2 .
$$ {#eq:canp-variance}
To see this, expand the square: the terms $f(x)^2$ and $f(y)^2$ give $\pi(f^2)$ each, and the cross terms give $-2\pi(f)^2$. Both sides stay the same if we add a constant to $f$, and both vanish for constant $f$.

::: proposition prop:canp-variational (The gap as a minimum) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from Matrix.IsHermitian.eigenvalues and the Rayleigh quotient"}
Let $P$ be irreducible and reversible on a finite set $S$ with $|S| \ge 2$, and let $\gamma = 1 - \lambda_2$ be its spectral gap (@def:mixt-spectral-gap). Then
$$
\gamma = \min \Big\{ \frac{\mathcal{E}(f)}{\operatorname{Var}_\pi(f)} : f : S \to \mathbb{R} \text{ not constant} \Big\} .
$$
:::

::: proof
Let $N = |S|$, and let $D$ be the diagonal matrix with the entries $\sqrt{\pi(x)}$. The matrix $A = D P D^{-1}$ is symmetric by detailed balance, as in @eq:mixt-symmetrized. By the spectral theorem (@thm:spectral-real) it has real eigenvalues $\lambda_1 \ge \dots \ge \lambda_N$ and an orthonormal basis $q_1, \dots, q_N$ of eigenvectors. These are the eigenvalues of $P$, since $A$ and $P$ are similar. The vector $q_1$ with the entries $\sqrt{\pi(x)}$ has $A q_1 = q_1$, and $\lambda_1 = 1$ is simple by @lem:mixt-eigenvalues-range.

Let $f$ be not constant, and let $g = f - \pi(f)$. Then $\mathcal{E}(g) = \mathcal{E}(f)$, $\operatorname{Var}_\pi(g) = \operatorname{Var}_\pi(f) = \pi(g^2)$ and $\pi(g) = 0$. Put $h = Dg$, the vector with the entries $\sqrt{\pi(x)} \, g(x)$. Then $h^{\mathsf T} q_1 = \pi(g) = 0$ and $h^{\mathsf T} h = \pi(g^2)$. By @eq:mixt-dirichlet,
$$
\mathcal{E}(g) = \langle (I - P) g, g \rangle_\pi = h^{\mathsf T} (I - A) h .
$$
So the ratio of the proposition is the Rayleigh quotient of $I - A$ at $h$ (@thm:rayleigh), taken over the vectors $h \ne 0$ orthogonal to $q_1$. Write $h = \sum_{j \ge 2} c_j q_j$. Then
$$
h^{\mathsf T} (I - A) h = \sum_{j = 2}^{N} (1 - \lambda_j) c_j^2
    \ge (1 - \lambda_2) \sum_{j = 2}^{N} c_j^2 = \gamma \, h^{\mathsf T} h .
$$
So the ratio is at least $\gamma$ for every $f$ that is not constant. For $f = D^{-1} q_2$, the vector $h$ is $q_2$, and the ratio equals $1 - \lambda_2 = \gamma$. This $f$ is not constant, since $q_2$ is orthogonal to $q_1$.
:::

So a lower bound on the gap is an upper bound on the variance by the Dirichlet form, $\operatorname{Var}_\pi(f) \le C \, \mathcal{E}(f)$ for all $f$, with $\gamma \ge 1/C$. @sec:canp-paths proves inequalities of this kind by routes.

## From the gap to the mixing time

For the mixing time we need the absolute gap $\gamma_*$, and an eigenvalue near $-1$ can make it small. Laziness removes this problem. Let $P$ be lazy (@def:mixt-lazy), irreducible and reversible. Then $P(x, x) > 0$, so $P$ is aperiodic, and no eigenvalue of $P$ is negative by @lem:mixt-eigenvalues-range. So $\gamma_* = \gamma$ and $t_{\mathrm{rel}} = 1/\gamma$. Let $\pi_{\min} = \min_x \pi(x)$. For $0 < \varepsilon < \frac12$, @thm:mixt-spectral-bounds with the natural logarithm gives
$$
t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil \frac{1}{\gamma} \ln \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil .
$$ {#eq:canp-lazy-mixing}
If $P$ is reversible but not lazy, we run its lazy version $\frac12 (P + I)$ instead. It has the same stationary law, its flows are $\frac12 Q$, so its Dirichlet form is $\frac12 \mathcal{E}$, and its gap is $\frac12 \gamma$ by @prop:canp-variational. All chains from @sec:canp-monomer-dimer on are lazy from the start.

::: example ex:canp-c4 (The walk on the square)
Take the lazy walk on the cycle $C_4$ with the vertices $0, 1, 2, 3$: stay with probability $\frac12$, and move to each neighbour with probability $\frac14$. Then $\pi(x) = \frac14$ and $Q(x, y) = \frac{1}{16}$ for neighbours $x, y$. Each edge appears twice in the sum of @def:canp-dirichlet-form, so
$$
\mathcal{E}(f) = \frac{1}{16} \sum_{xy \text{ an edge}} \big(f(x) - f(y)\big)^2 .
$$
For $f = (1, 0, -1, 0)$, each of the $4$ edges gives $1$, so $\mathcal{E}(f) = \frac14$, while $\pi(f) = 0$ and $\operatorname{Var}_\pi(f) = \frac12$. The ratio is $\frac12$. For the alternating $f = (1, -1, 1, -1)$ each edge gives $4$, so $\mathcal{E}(f) = 1 = \operatorname{Var}_\pi(f)$, and the ratio is $1$. The eigenvalues of this chain are $1, \frac12, \frac12, 0$ (@prop:mixt-eigenvalues), so $\gamma = \frac12$, and the first $f$ reaches the minimum of @prop:canp-variational. The program `TestDirichletExamples` checks these numbers with exact fractions.
:::

::: pitfall pit:canp-not-lazy (A large gap is not enough)
The walk on $C_4$ that always moves to a random neighbour has the eigenvalues $1, 0, 0, -1$. Its gap is $\gamma = 1$, but $\gamma_* = 0$, and the walk never mixes: it changes the parity of its position at every step. @prop:canp-variational bounds $\gamma$, not $\gamma_*$. So a bound on the mixing time from the Dirichlet form needs a lazy chain, or at least a bound on the smallest eigenvalue.
:::

::: check chk:canp-dirichlet

1. For the lazy walk on $C_4$, find $\mathcal{E}(f)$ and $\operatorname{Var}_\pi(f)$ for $f = (1, 1, 0, 0)$, and check that their ratio is at least $\frac12$.
2. A lazy reversible chain has $\gamma = \frac{1}{100}$ and $\pi_{\min} = 2^{-20}$. What does @eq:canp-lazy-mixing give for $t_{\mathrm{mix}}(\frac14)$?
:::
