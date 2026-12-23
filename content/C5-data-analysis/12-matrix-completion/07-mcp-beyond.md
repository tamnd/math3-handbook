---
title: Beyond completion
---

The nuclear norm also separates a matrix of low rank from gross errors. This section states that result and names the methods and volumes that go further.

## Low rank plus sparse

A sensor that fails or a pixel that saturates gives an entry that is wrong by a large amount. One such entry can turn the principal components far, as @sec:eym-beyond showed. Suppose that $M = L_0 + S_0$, with $L_0$ of low rank and $S_0$ sparse, and that we know neither the positions nor the values of the errors. **Robust principal component analysis**, or **robust PCA**, recovers $L_0$ and $S_0$ from $M$. Principal component pursuit solves
$$ \text{minimize } \lVert L \rVert_* + \lambda \lVert S \rVert_1 \quad \text{subject to} \quad L + S = M , $$ {#eq:mcp-pcp}
where $\lVert S \rVert_1 = \sum_{ij} |S_{ij}|$. The two norms are the convex stand-ins for the rank and for the number of nonzero entries.

The problem asks more than completion: completion knows which entries are missing, and here the wrong entries are unknown. A matrix that is both of low rank and sparse, such as $e_1 e_1^{\mathsf T}$, can be split in two ways, so incoherence is needed again. The next result is due to Candès, Li, Ma and Wright. We state it without proof.

::: proposition prop:mcp-rpca (Exact recovery by principal component pursuit) {lean="none: the proof of Candes, Li, Ma and Wright builds a dual certificate by golfing with concentration inequalities for random matrices, which Mathlib does not have"}
Let $L_0 \in \mathbb{R}^{n \times n}$ have rank $r$ and the compact SVD $U \Sigma V^{\mathsf T}$, with column and row spaces of coherence at most $\mu$ and $\lVert U V^{\mathsf T} \rVert_\infty \le \sqrt{\mu r} / n$. Let the support of $S_0$ be chosen uniformly among the sets of $s$ positions, with signs fixed in advance or random. There are constants $c, \rho_r, \rho_s > 0$ such that, if $r \le \rho_r n \mu^{-1} (\log n)^{-2}$ and $s \le \rho_s n^2$, then with probability at least $1 - c n^{-10}$ the unique solution of @eq:mcp-pcp with $\lambda = 1 / \sqrt n$ is $(L_0, S_0)$ [@candes2011].
:::

The value of $\lambda$ needs no tuning, and a constant fraction of the entries may be wrong. The problem is solved by the alternating direction method of @def:prox-admm. With the multiplier $W$ and a step $\rho > 0$, one round is
$$ L \leftarrow \mathcal{D}_{1/\rho}(M - S + W / \rho) , \qquad S \leftarrow S_{\lambda / \rho}(M - L + W / \rho) , \qquad W \leftarrow W + \rho (M - L - S) , $$
with the singular values thresholded for $L$ and the entries for $S$. The function `RPCA` of the package `complete` uses $\rho = n^2 / (4 \lVert M \rVert_1)$ and stops when $\lVert M - L - S \rVert_F \le 10^{-7} \lVert M \rVert_F$.

@fig:mcp-rpca shows a simulated example. $L_0 = A B^{\mathsf T}$ is $30 \times 30$ of rank 2, with $A$ and $B$ of standard normal entries of the seed 21. Each entry of $S_0$ is $\pm 10$ with probability $0.1$, by the uniform numbers of the seed 22, and 86 entries are wrong. After 41 rounds both parts have relative errors below $10^{-6}$, $L$ has rank 2, and $S$ has the support of $S_0$. With the probability $0.15$, 143 entries are wrong. The method still finds both parts to relative errors below $10^{-5}$, but it needs 629 rounds.

::: figure fig:mcp-rpca {fig=c5-mcp-rpca width=0.95}
Simulated robust PCA: $M = L_0 + S_0$ with $L_0$ of rank 2 and 86 entries of $S_0$ equal to $\pm 10$, and the parts $L$ and $S$ of principal component pursuit. Blue is positive and orange negative.
:::

## Other directions

The masks of this chapter hide entries completely at random. The ratings of a film service do not, since users rate the films that they expect to like. The ratings are then missing not at random in the sense of @def:dmx-missing-mechanisms, and the uniform model of @thm:mcp-recovery does not hold. A model of the chance that an entry is observed can weight the samples and correct part of the bias.

Nonnegative matrix factorization writes a matrix with nonnegative entries as $W H$ with $W \ge 0$ and $H \ge 0$ entrywise. On images the columns of $W$ are parts, such as strokes, and not signed patterns as in principal components. The constraint makes the problem harder, and no convex relaxation of this chapter applies.

The volume Mathematics of Machine Learning treats factorizations as models that learn, and asks when gradient descent on $U V^{\mathsf T}$ prefers solutions of low nuclear norm with no penalty. The volume Randomized Numerical Linear Algebra replaces the full SVD in each step of soft-impute by the randomized SVD of @prop:svdc-randomized [@halko2011]. That method needs only products with $P_\Omega(Y) + P_{\Omega^\perp}(Z) = P_\Omega(Y - Z) + Z$, a sparse matrix plus the factors of $Z$.

::: check chk:mcp-beyond
1. Why can principal component pursuit not tell $L_0 = e_1 e_1^{\mathsf T}$, $S_0 = 0$ from $L_0 = 0$, $S_0 = e_1 e_1^{\mathsf T}$?
2. What does the step for $S$ do to an entry of $M - L + W / \rho$ with absolute value below $\lambda / \rho$?
3. Each entry of $S_0$ in @fig:mcp-rpca is wrong with probability $0.1$. How many wrong entries do you expect, and how many are there?
:::
