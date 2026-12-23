---
title: Random trees
---

## The size of a family tree {#sec:lgi-random-trees-link link=P1}

This section links the chapter to the [[branching-process|branching processes]] of P1 (@def:branching-process). Each member of a family has $\xi$ children, where $\xi$ has the offspring law $p_k = \mathbb{P}(\xi = k)$, independently of all other members. P1 writes $G$ for the pgf of the offspring law, and we write $\phi(w) = \sum_k p_k w^k$ for the same series, to match the rest of the chapter. P1 asked whether the family dies out. Here we ask how large it is when it does.

Draw the family as a tree, with the first member as the root and the children of each member in the order of their birth. This is a random plane tree, the **Galton-Watson tree** with the offspring law $(p_k)$. @fig:lgi-galton-watson shows one with the Poisson law of mean 1. A finite plane tree $t$ occurs with the probability
$$ \mathbb{P}(\text{the tree is } t) = \prod_{v} p_{c(v)} , $$ {#eq:lgi-gw-probability}
where $v$ runs over the nodes of $t$ and $c(v)$ is the number of children of $v$, since the numbers of children of the members are independent.

::: figure fig:lgi-galton-watson {fig=d2-lgi-galton-watson width=1.0}
A Galton-Watson tree with the Poisson offspring law of mean 1, drawn by generations from the root at the top. The generations alternate between two colours, and their sizes $Z_0, \dots, Z_6$ are written at the left. The family has 24 members in 7 generations, and the members of the last generation have no children.
:::

The total progeny $N = Z_0 + Z_1 + Z_2 + \dots$ is the number of nodes of the tree, possibly $\infty$. Its pgf, summed over the finite trees, is
$$ \mathbb{E}\bigl[x^N ; N < \infty\bigr] = \sum_t \Bigl( \prod_v p_{c(v)} \Bigr) x^{\lvert t \rvert} . $$
This is the series $S$ of the proof by trees in @sec:lgi-plane-trees with the weights $\phi_k = p_k$, so it is the solution $T$ of $T = x \, \phi(T)$.

::: theorem thm:lgi-dwass (Dwass's formula) {lean="none: needs random walks; rests on Lagrange inversion"}
Let $\xi_1, \xi_2, \dots$ be independent with the offspring law, and let $S_n = \xi_1 + \dots + \xi_n$. If the family starts with $k \ge 1$ members, then for $n \ge 1$
$$ \mathbb{P}(N = n) = \frac{k}{n} \, \mathbb{P}(S_n = n - k) . $$ {#eq:lgi-dwass}
:::

::: proof
With $k$ first members the family is $k$ independent trees, so $\mathbb{P}(N = n) = [x^n] \, T^k$. By @thm:lgi-lagrange-powers this is $\frac{k}{n} [w^{n-k}] \, \phi(w)^n$. The pgf of a sum of independent variables is the product of their pgfs (@thm:pgf-sum-independent), so $\phi(w)^n$ is the pgf of $S_n$, and its coefficient of $w^{n-k}$ is $\mathbb{P}(S_n = n - k)$.
:::

The formula has a direct reading by the cycle lemma. List the numbers of children in preorder. The list is the Łukasiewicz word of the forest, and by @prop:lgi-lukasiewicz exactly $k$ of the $n$ rotations of a word with the sum $n - k$ are forest words. All rotations have the same probability, so the factor $k/n$ is the fraction of the words that are forests.

::: example ex:lgi-borel (The Poisson law)
Let $\xi$ have the Poisson law with mean $\lambda$. Then $S_n$ has the Poisson law with mean $n\lambda$, and for $k = 1$
$$ \mathbb{P}(N = n) = \frac{1}{n} \, e^{-n\lambda} \frac{(n\lambda)^{n-1}}{(n - 1)!} = e^{-n\lambda} \frac{(n\lambda)^{n-1}}{n!} . $$
This is the [Borel distribution]{.idx}. For $\lambda = 1$ it is $n^{n-1} e^{-n}/n!$, and $n^{n-1}$ is the number of rooted labelled trees. This is no accident. By @eq:lgi-gw-probability a plane tree with $n$ nodes has the probability $e^{-n} \prod_v 1/c(v)!$. Give the nodes the labels $1, \dots, n$ in a uniform random order and forget the order of the children. Then each rooted labelled tree on $[n]$ has the same probability.
:::

## The critical case

Let $p_1 < 1$. P1 proved that the family then dies out with the probability 1 when the mean $\mu$ is at most 1. In the critical case $\mu = 1$ the tree is finite, but its size has a heavy tail. For the Poisson law with $\lambda = 1$, Stirling's formula of Chapter 11 gives
$$ \mathbb{P}(N = n) = \frac{n^{n-1} e^{-n}}{n!} \sim \frac{n^{n-1} e^{-n}}{\sqrt{2\pi n} \, (n/e)^n} = \frac{1}{\sqrt{2\pi}} \, n^{-3/2} . $$
@fig:lgi-progeny shows the exact values and this form. The same $n^{-3/2}$ appears for every critical law with a finite variance $\sigma^2 > 0$ that is not concentrated on a lattice $d\mathbb{Z}$ with $d > 1$. By a local limit theorem, $\mathbb{P}(S_n = n - 1)$ is close to the normal density at its mean, $1/(\sigma \sqrt{2\pi n})$, and @eq:lgi-dwass divides it by $n$:
$$ \mathbb{P}(N = n) \sim \frac{1}{\sigma \sqrt{2\pi}} \, n^{-3/2} . $$ {#eq:lgi-critical}
Since $\sum_n n \cdot n^{-3/2}$ diverges, the mean $\mathbb{E}[N]$ is infinite, although $N$ is finite with the probability 1. This agrees with $\mathbb{E}[Z_n] = 1$ for each generation of P1.

::: figure fig:lgi-progeny {fig=d2-lgi-progeny width=0.9}
The law of the total progeny for the Poisson offspring law with mean 1, the values $\mathbb{P}(N = n) = n^{n-1} e^{-n}/n!$ on logarithmic scales, for $n = 1, \dots, 10$ and for about 30 larger $n$ up to 200. The dashed line is $n^{-3/2}/\sqrt{2\pi}$. The points approach the line, and the ratio is $0.92$ for $n = 1$ and above $0.999$ for $n = 200$.
:::

## Uniform random trees

The geometric law $p_k = 2^{-k-1}$ has the mean 1 and the variance 2. By @eq:lgi-gw-probability, a plane tree with $n$ nodes has the probability $\prod_v 2^{-c(v) - 1} = 2^{-(n-1) - n}$, the same for all $C_{n-1}$ trees. So the Galton-Watson tree with this law, conditioned on $N = n$, is a uniform random plane tree with $n$ nodes. Then $\mathbb{P}(N = n) = C_{n-1} \, 2^{1 - 2n} \sim n^{-3/2}/(2\sqrt\pi)$, which is @eq:lgi-critical with $\sigma = \sqrt2$.

The cycle lemma gives a sampler for the Galton-Watson tree conditioned on $N = n$, for any offspring law. Draw $\xi_1, \dots, \xi_n$ independent with the law, conditioned on the sum $n - 1$, and turn the word into the tree word among its rotations. The conditioned law of the word does not change under rotation, and each class of rotations holds one tree. For the geometric law the conditioned word is uniform among the words with the sum $n - 1$, and the sampler is @alg:lgi-random-tree.

The test of `RandomPlaneTree` compares the number of leaves of $200{,}000$ random trees with eight nodes with the exact law. A plane tree with eight nodes has seven edges, so by @def:smb-narayana the number of them with $j$ leaves is the Narayana number $N(7, j)$. The frequencies agree with $N(7, j)/C_7$ within $0.005$.

::: check chk:lgi-random-trees-link
1. For the offspring law $p_0 = p_2 = \frac12$, find $\mathbb{P}(N = n)$ by @eq:lgi-dwass. Why is it 0 for even $n$?
2. Find $\mathbb{P}(N = 3)$ for the Poisson law with $\lambda = 1$, and compare with $n^{-3/2}/\sqrt{2\pi}$.
3. Why is $\mathbb{E}[N] = 1/(1 - \mu)$ when $\mu < 1$?
:::
