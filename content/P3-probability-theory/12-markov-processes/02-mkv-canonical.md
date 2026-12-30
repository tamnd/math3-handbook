---
title: The canonical chain
---

The AR(1) chain was built from a sequence of independent normal variables. Given only a kernel $P$ and an initial law $\mu$, is there a chain? Its law on the paths is forced. If $(X_n)$ is a chain with the kernel $P$ and the initial law $\mu$, then by part 3 of @prop:mkv-kernel-compose and the tower rule,
$$ \mathbb{P}(X_0 \in B_0, \ldots, X_n \in B_n) = \int_{B_0} \mu(dx_0) \int_{B_1} P(x_0, dx_1) \cdots \int_{B_n} P(x_{n-1}, dx_n) . $$ {#eq:mkv-fdd}
For $n = 1$ the right side is $\mathbb{E}[\mathbf{1}_{B_0}(X_0) P(X_0, B_1)]$, and each further step adds one integral in the same way.

::: definition def:mkv-canonical (Canonical chain)
Let $\Omega = E^{\mathbb{N}}$ with the product σ-algebra, let $X_n(\omega) = \omega_n$ be the coordinates, and let $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$. The **canonical chain** with the kernel $P$ and the initial law $\mu$ is the sequence $(X_n)$ under a probability $\mathbb{P}_\mu$ on $\Omega$ that satisfies @eq:mkv-fdd for all $n$ and $B_0, \ldots, B_n \in \mathcal{E}$. We write $\mathbb{P}_x$ for $\mathbb{P}_{\delta_x}$, and $\mathbb{E}_\mu$ and $\mathbb{E}_x$ for the means.
:::

::: lean def:mkv-canonical
:::

The sets $\{X_0 \in B_0, \ldots, X_n \in B_n\}$ form a π-system that generates the product σ-algebra. So there is at most one such $\mathbb{P}_\mu$ (@thm:pspace-law-unique), and each chain with the kernel $P$ and the initial law $\mu$ has the law $\mathbb{P}_\mu$ on $E^{\mathbb{N}}$. The existence is the next theorem.

::: theorem thm:mkv-ionescu-tulcea (Ionescu-Tulcea theorem)
Let $(E, \mathcal{E})$ be a measurable space, $\mu$ a law on $E$, and $P$ a Markov kernel on $E$. Then there is exactly one probability $\mathbb{P}_\mu$ on $E^{\mathbb{N}}$ that satisfies @eq:mkv-fdd. The same holds when the kernel of step $n$ depends on the whole past, as a probability kernel $P_n$ from $E^{n+1}$ to $E$.
:::

::: lean thm:mkv-ionescu-tulcea
:::

This is the **Ionescu-Tulcea theorem**. We prove it only for a countable set $S$. Number the states, so that $S \subseteq \mathbb{N} \subseteq \mathbb{R}$. Let $\nu_{n+1}$ be the law on $\mathbb{R}^{n+1}$ that gives the point $(x_0, \ldots, x_n)$ of $S^{n+1}$ the mass $\mu(x_0) P(x_0, x_1) \cdots P(x_{n-1}, x_n)$. Since each row of $P$ sums to $1$, $\nu_{n+2}(B \times \mathbb{R}) = \nu_{n+1}(B)$. Kolmogorov's extension theorem (@thm:indep-kolmogorov-extension) gives a probability on $\mathbb{R}^{\mathbb{N}}$ with these laws, and it lives on $S^{\mathbb{N}}$. For a general $E$ there is no topology, so the compact sets of Kolmogorov's proof are not available. Ionescu Tulcea's proof uses the kernels in their place, and it needs no condition on $E$ [@ionescutulcea1949].

The shift $\theta \colon \Omega \to \Omega$ is $\theta(\omega_0, \omega_1, \ldots) = (\omega_1, \omega_2, \ldots)$, and $\theta_n$ is $\theta$ applied $n$ times. So $X_k \circ \theta_n = X_{n+k}$, and $F \circ \theta_n$ is the variable $F$ computed on the path from time $n$ on. For a bounded measurable $F$ on $\Omega$, the map $x \mapsto \mathbb{E}_x[F]$ is measurable. This holds for $F = \mathbf{1}_{\{X_0 \in B_0, \ldots, X_k \in B_k\}}$ by @eq:mkv-fdd and part 1 of @prop:mkv-kernel-compose, the π-λ theorem (N6, @thm:salg-pi-lambda) extends it to all indicators of measurable sets, and simple functions with monotone convergence extend it to all $F$.

The Markov property now reads as a statement about conditional laws: given $\mathcal{F}_n$, the future path $X \circ \theta_n$ has the law $\mathbb{P}_{X_n}$. In symbols, for each bounded measurable $F$,
$$ \mathbb{E}_\mu[F \circ \theta_n \mid \mathcal{F}_n] = \mathbb{E}_{X_n}[F] \quad \text{almost surely} . $$ {#eq:mkv-simple-markov}
For $F = \mathbf{1}_{\{X_0 \in B_0, \ldots, X_k \in B_k\}}$ and $A = \{X_0 \in A_0, \ldots, X_n \in A_n\}$, both $\mathbb{E}_\mu[F \circ \theta_n ; A]$ and $\mathbb{E}_\mu[\mathbb{E}_{X_n}[F] ; A]$ are given by @eq:mkv-fdd with $n + k + 1$ integrals. The π-λ theorem extends the equality to all $A \in \mathcal{F}_n$ and all indicators $F$, and simple functions with monotone convergence extend it to all bounded measurable $F$.

::: check chk:mkv-canonical
1. Write @eq:mkv-fdd for $n = 2$ on a finite set as a sum.
2. For the canonical chain, write the event that $X_n \in B$ for some $n \ge 5$ as $\theta_5^{-1}(C)$ for a set $C$ of paths.
3. In the countable case, why does the law of the extension theorem give the probability $1$ to $S^{\mathbb{N}}$?
:::
