---
title: Generators
---

For the shift we would like to use only the partition by one symbol. This is allowed, since its shifted copies know the whole sequence.

::: definition def:kse-generator (Generating partition)
Let $\xi$ be a countable partition with $H(\xi) < \infty$. It is a **generating partition**, or a generator, if the partitions $T^{-j}\xi$ with $j \ge 0$ generate $\mathcal{B}$ up to null sets. If $T$ is invertible, $\xi$ is a two-sided generator if the partitions $T^{-j}\xi$ with $j \in \mathbb{Z}$ generate $\mathcal{B}$ up to null sets.
:::

::: theorem thm:kse-kolmogorov-sinai (Kolmogorov and Sinai)
Let $(X, \mathcal{B}, \mu, T)$ be a system.

1. If $\xi$ is a generator, then $h_\mu(T) = h_\mu(T, \xi)$.
2. If $T$ is invertible and $\xi$ is a two-sided generator, then $h_\mu(T) = h_\mu(T, \xi)$.
3. Let $\xi_1, \xi_2, \dots$ be partitions of finite entropy such that $\xi_{n+1}$ refines $\xi_n$, and such that together they generate $\mathcal{B}$ up to null sets. Then $h_\mu(T, \xi_n)$ increases to $h_\mu(T)$.
:::

::: proof
*Part 3.* Let $\eta$ be a finite partition. The σ-algebras $\sigma(\xi_n)$ increase, and each cell of $\eta$ belongs to the σ-algebra that they generate. So $H(\eta \mid \xi_n) \to 0$ by parts 5 and 7 of @thm:kse-entropy-rules. By part 3 of @prop:kse-rate, $h_\mu(T, \eta) \le h_\mu(T, \xi_n) + H(\eta \mid \xi_n)$. So $h_\mu(T, \eta) \le \lim_n h_\mu(T, \xi_n)$. The limit exists, since $(\xi_{n+1})_0^{N-1}$ refines $(\xi_n)_0^{N-1}$. It is at most $h_\mu(T)$.

*Part 1.* Let $\xi_n = \xi_0^n$. Then $(\xi_n)_0^{N-1} = \xi_0^{N+n-1}$, and
$$ h_\mu(T, \xi_n) = \lim_{N \to \infty} \frac1N H(\xi_0^{N+n-1}) = h_\mu(T, \xi) , $$ {#eq:kse-same-rate}
since $\frac{N + n}{N} \to 1$. Now use part 3.

*Part 2.* Let $\xi_n = T^n (\xi_0^{2n})$, the join of the $T^{-j}\xi$ with $-n \le j \le n$. Since $T$ is invertible and preserves $\mu$, the joins $(\xi_n)_0^{N-1}$ and $(\xi_0^{2n})_0^{N-1}$ have the same entropy. So $h_\mu(T, \xi_n) = h_\mu(T, \xi_0^{2n}) = h_\mu(T, \xi)$, and part 3 applies again.
:::

::: corollary cor:kse-bernoulli (Bernoulli shifts)
The Bernoulli shift for the probability vector $p$, one-sided or two-sided, has the entropy $H(p) = -\sum_i p_i \log p_i$.
:::

::: proof
Let $\xi$ be the partition by the symbol $x_0$. The [[cylinder-set|cylinders]] generate $\mathcal{B}$, so $\xi$ is a generator. It is a two-sided one for the two-sided shift. The partitions $\sigma^{-j}\xi$ are independent, so $H(\xi_0^{n-1}) = n H(p)$ by @eq:kse-subadditive.
:::

This answers the question of Section 8.1. The two coins have the entropies $\log 2$ and $\log 3$, so the systems are not isomorphic.

::: corollary cor:kse-markov (Markov shifts)
Let $P$ be a stochastic matrix with the stationary vector $\pi$. The Markov shift for $P$ and $\pi$ has the entropy
$$ h = -\sum_{i, j} \pi_i P_{ij} \log P_{ij} . $$ {#eq:kse-markov}
:::

::: proof
The partition $\xi$ by the symbol $x_0$ is a generator. The cylinder of $x_0 \dots x_{n-1}$ has the measure $\pi_{x_0} P_{x_0 x_1} \cdots P_{x_{n-2} x_{n-1}}$. So
$$ I(\xi_0^{n-1})(x) = -\log \pi_{x_0} - \sum_{j=0}^{n-2} \log P_{x_j x_{j+1}} . $$
The pair $(x_j, x_{j+1})$ has the law $\pi_i P_{ij}$. The integral is $H(\xi_0^{n-1}) = H(\pi) + (n - 1) h$.
:::

So the rate is the mean of the entropies of the rows of $P$, with the weights $\pi_i$. For the matrix of @ex:kse-rate it is $\frac56 H(0.9, 0.1) + \frac16 \log 2 = 0.3864$, or $0.5575$ bits. Independent symbols with the same frequencies $(\frac56, \frac16)$ would give $0.6500$ bits. The memory of one step lowers the entropy by $0.0925$ bits per symbol.

::: example ex:kse-rotation (Rotations have entropy zero)
Let $R_\alpha x = x + \alpha$ on the circle, with $m$. Take the partition $\xi = \{ [0, 1 - \alpha), [1 - \alpha, 1) \}$ for $0 < \alpha < 1$. Its ends are $0$ and $-\alpha$ modulo $1$. So the ends of the cells of $\xi_0^{n-1}$ are the points $0, -\alpha, -2\alpha, \dots, -n\alpha$.

If $\alpha$ is irrational, these are $n + 1$ points. Each cell is an arc, by induction: the ends of $T^{-n}\xi$ are $-n\alpha$, which is an end already, and $-(n + 1)\alpha$. So only the arc with the new end inside is cut, into two arcs. Hence $\xi_0^{n-1}$ has $n + 1$ cells. So there are only $n + 1$ words of length $n$. The points $-j\alpha$ are dense, so $\xi$ is a generator, and
$$ h_m(R_\alpha) = \lim_{n \to \infty} \frac1n H(\xi_0^{n-1}) \le \lim_{n \to \infty} \frac{\log(n + 1)}{n} = 0 . $$
If $\alpha = \frac pq$, then $R_\alpha^q$ is the identity. So $\eta_0^{n-1} = \eta_0^{q-1}$ for each finite partition $\eta$ and $n \ge q$, and the entropy is $0$ again.
:::

So the past determines the next symbol, up to a null set. This holds in each system with $h_\mu(T, \xi) = 0$ (@exr:kse-zero).

How small can a generator be? By part 1 of @thm:kse-entropy-rules a generator with $k$ cells gives $h_\mu(T) \le \log k$. Krieger proved a converse: an ergodic invertible system on a standard space without atoms has a two-sided generator with $k$ cells if $h_\mu(T) < \log k$ [@krieger1970]. @exr:kse-krieger contains the main step.

::: check chk:kse-generators
1. The Bernoulli shifts for $(\frac14, \frac14, \frac14, \frac14)$ and $(\frac12, \frac18, \frac18, \frac18, \frac18)$ have the same entropy. Check this.
2. Can the partition $\{ [0, \frac12), [\frac12, 1) \}$ be a generator of a system on $[0, 1)$ with the entropy $\log 3$?
3. Compute the entropy of the Markov shift with the rows $(0, 1)$ and $(\frac12, \frac12)$.
:::
