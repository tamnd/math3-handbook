---
title: The completion problem
---

This section states the problem, shows that low rank is not enough, and states when the nuclear norm finds the hidden entries exactly.

## Sampling

::: definition def:mcp-sampling (Sampling operator)
Let $\Omega \subseteq \{1, \dots, m\} \times \{1, \dots, n\}$ be a set of positions. The **sampling operator** $P_\Omega$ keeps the entries in $\Omega$ and sets the others to zero: $P_\Omega(A)_{ij} = A_{ij}$ for $(i, j) \in \Omega$ and $0$ otherwise. Its complement is $P_{\Omega^\perp} = I - P_\Omega$. In the Bernoulli model each position is in $\Omega$ independently with probability $q$.
:::

::: lean def:mcp-sampling
:::

$P_\Omega$ is the orthogonal projection of $\mathbb{R}^{m \times n}$ onto the matrices that vanish off $\Omega$: $P_\Omega^2 = P_\Omega$ and $\langle P_\Omega(A), B \rangle = \langle A, P_\Omega(B) \rangle$. The masks of @sec:mcp-opening follow the Bernoulli model with $q = f$.

Given $P_\Omega(M)$ for an unknown $M$ of low rank, the natural problem asks for the matrix of least rank that agrees with the samples. The rank is not convex, and this problem is hard in general. Its convex relaxation is
$$ \text{minimize } \lVert Z \rVert_* \quad \text{subject to} \quad P_\Omega(Z) = P_\Omega(M) . $$ {#eq:mcp-nuclear-min}

## Matrices that cannot be completed

::: proposition prop:mcp-unrecoverable (Unrecoverable matrices)
Let $\Omega$ follow the Bernoulli model with $q < 1$ in $\mathbb{R}^{m \times n}$.

1. For $M = e_1 e_1^{\mathsf T}$, with probability $1 - q$ we have $P_\Omega(M) = P_\Omega(0)$. On this event no rule that maps the samples to a matrix returns both $M$ for $M$ and $0$ for $0$.
2. If $\Omega$ has no position in row $i$ and row $i$ of $M$ is not zero, the matrix $M'$ that doubles row $i$ of $M$ has $M' \ne M$, $\operatorname{rank} M' = \operatorname{rank} M$ and $P_\Omega(M') = P_\Omega(M)$. Row $i$ is empty with probability $(1 - q)^n$.
:::

::: lean prop:mcp-unrecoverable
:::

The proof is @exr:mcp-unrecoverable. Part 1 says that a matrix whose mass sits in a few entries needs almost all entries. Part 2 says that each row and each column must hold a sample. By the union bound, all $m$ rows hold one with probability at least $1 - m (1 - q)^n \ge 1 - m e^{-q n}$, and this asks for $q n$ of the order $\log m$. So about $n \log n$ samples are needed even for rank one, as in the collection of coupons.

@fig:mcp-coherent shows both kinds of matrix of rank one on the $10 \times 10$ mask of seed 12 at $f = \frac12$. It observes 47 entries, and not entry $(1, 1)$. The matrix $e_1 e_1^{\mathsf T}$ looks like zero. The matrix $x y^{\mathsf T}$ with entries $\pm 1$ has a sample in each row and column. Its samples fix the products $x_i y_j$, and along a chain of samples they fix each sign of $x$ and $y$ up to one common sign, which does not change $x y^{\mathsf T}$.

::: figure fig:mcp-coherent {fig=c5-mcp-coherent width=0.9}
Two $10 \times 10$ matrices of rank one, with dots on the 47 observed entries. (a) $e_1 e_1^{\mathsf T}$, whose only nonzero entry is hidden. (b) $x y^{\mathsf T}$ with entries $+1$ (blue) and $-1$ (orange), signs drawn with seed 7.
:::

## Incoherence

The difference between the two matrices is how far their row and column spaces are from the coordinate vectors.

::: definition def:mcp-incoherence (Coherence)
Let $\mathcal{U}$ be a subspace of $\mathbb{R}^n$ of dimension $r \ge 1$, with the orthogonal projection $P_{\mathcal U}$. Its coherence is
$$ \mu(\mathcal{U}) = \frac{n}{r} \max_{1 \le i \le n} \lVert P_{\mathcal U} e_i \rVert^2 . $$
It satisfies $1 \le \mu(\mathcal{U}) \le n / r$. A subspace with small coherence is **incoherent**, and a small coherence of the row and column spaces of a matrix is called **incoherence**.
:::

::: lean def:mcp-incoherence
:::

The bounds hold because $\sum_i \lVert P_{\mathcal U} e_i \rVert^2 = \operatorname{tr} P_{\mathcal U} = r$, so the largest term is at least $r / n$, and $\lVert P_{\mathcal U} e_i \rVert \le 1$. The span of $e_1$ has the largest coherence $n$. The span of $(1, \dots, 1)$, which holds the columns of $x y^{\mathsf T}$, has the smallest coherence 1.

## The recovery theorem

The next theorem is the form given by Recht of the result of Candès and Recht. We state it without proof. In it $M$ has the compact SVD $U \Sigma V^{\mathsf T}$, and $\lVert A \rVert_\infty$ is the largest $|A_{ij}|$.

::: theorem thm:mcp-recovery (Exact recovery) {lean="none: the proof uses the noncommutative Bernstein inequality and the golfing scheme, and Mathlib has no concentration inequalities for random matrices"}
Let $M \in \mathbb{R}^{n_1 \times n_2}$ have rank $r$, with $n_1 \le n_2$. Suppose that its column space and its row space have coherence at most $\mu_0$, and that $\lVert U V^{\mathsf T} \rVert_\infty \le \mu_1 \sqrt{r / (n_1 n_2)}$. Let $\Omega$ hold $m$ positions chosen uniformly at random. If, for some $\beta > 1$,
$$ m \ge 32 \max(\mu_1^2, \mu_0) \, r (n_1 + n_2) \, \beta \log^2 (2 n_2) , $$
then $M$ is the unique solution of @eq:mcp-nuclear-min with probability at least $1 - 6 \log(n_2) (n_1 + n_2)^{2 - 2\beta} - n_2^{2 - 2\sqrt\beta}$ [@recht2011].
:::

The count of samples is $r (n_1 + n_2)$, the order of the degrees of freedom, times $\log^2 n_2$ and the coherences. Part 2 of @prop:mcp-unrecoverable shows that one factor $\log n_2$ cannot be removed. Candès and Tao showed that for $n_1 = n_2 = n$ of the order of $\mu_0 n r \log n$ samples are necessary, so the theorem is close to the best possible [@candes2010]. The theorem samples $m$ positions uniformly, and our masks keep each position independently with the probability $q$. If $q$ is a little above $m / (n_1 n_2)$, for example $q n_1 n_2 \ge 2 m$, the masks hold at least $m$ positions with high probability. Then the theorem holds for them with a slightly smaller probability [@candes2010].

@fig:mcp-phase tests the theorem on simulated $30 \times 30$ matrices $A B^{\mathsf T}$ of rank $r$, with $A$ and $B$ of standard normal entries drawn with the seed $1000 r + t$ and masks of the seed $2000 r + t$, for the trials $t = 0, \dots, 4$. Soft-impute of @sec:mcp-soft-impute with a small last penalty approximates @eq:mcp-nuclear-min. A matrix of rank 1 is recovered in all five trials from $f = 0.5$. A matrix of rank 6 is recovered in all five only at $f = 0.9$. The border lies to the right of the count of the degrees of freedom, as the theorem says.

::: figure fig:mcp-phase {fig=c5-mcp-phase width=0.95}
Simulated recovery of $30 \times 30$ matrices of rank $r$ at the fraction observed $f$: the number of five trials with relative error below $10^{-3}$. The dashed curve is $r (2n - r) / n^2$, the fraction of the degrees of freedom.
:::

::: check chk:mcp-problem
1. Find the coherence of the span of $e_1 + e_2$ in $\mathbb{R}^4$.
2. A $100 \times 100$ mask has $q = 0.05$. Bound the probability that some row is empty.
3. Why does the theorem need a condition on both the row space and the column space?
:::
