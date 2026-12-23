---
title: Tests from symmetry
---

The tests of Chapters 5 and 6 compute their [[p-value|p-values]] from a model: a normal law, a binomial law, a large sample. This chapter builds tests whose [[significance-level|level]] holds for every continuous law. They need one assumption, a symmetry of the data under the [[null-hypothesis]], and this section states that symmetry and its first consequence.

## Exchangeable variables

::: definition def:perm-exchangeable (Exchangeable variables)
Random variables $Z_1, \dots, Z_N$ are **exchangeable** when, for every permutation $\pi$ of $\{1, \dots, N\}$, the vector $(Z_{\pi(1)}, \dots, Z_{\pi(N)})$ has the same joint law as $(Z_1, \dots, Z_N)$.
:::

::: lean def:perm-exchangeable
:::

An [[iid-sample|i.i.d. sample]] is exchangeable, since its joint law is a product of equal factors, and a product does not change when we reorder its factors. The converse fails. Draw $N$ balls without replacement from an urn with $r$ red balls and $N - r$ white ones, and let $Z_i = 1$ when draw $i$ is red. Every order of the colours has the same probability, so the $Z_i$ are exchangeable, but $P(Z_2 = 1 \mid Z_1 = 1) = \frac{r - 1}{N - 1}$ differs from $P(Z_2 = 1) = \frac{r}{N}$. The count of red balls in the first $m$ draws has the [[hypergeometric-distribution|hypergeometric law]] (@def:hypergeometric).

For a vector $z = (z_1, \dots, z_N)$ and a permutation $\pi$, write $z \circ \pi = (z_{\pi(1)}, \dots, z_{\pi(N)})$. Then $Z$ is exchangeable when $Z \circ \pi$ has the law of $Z$ for every $\pi$.

## Ranks

::: definition def:perm-rank (Ranks)
The rank of $z_i$ among $z_1, \dots, z_N$ is $r_i = \#\{j : z_j \le z_i\}$. When the $z_i$ are distinct, $r = (r_1, \dots, r_N)$ is a permutation of $\{1, \dots, N\}$, and $z_i$ is the $r_i$-th smallest value. A **rank statistic** is a [[test-statistic]] that depends on the data only through their ranks.
:::

::: lean def:perm-rank
:::

The ranks of 4.1, 0.5, 2.7 are 3, 1, 2. When values tie, we give each of them the mean of the ranks they occupy, its midrank: the ranks of 3, 1, 4, 1, 5 are 3, 1.5, 4, 1.5, 5. A rank statistic does not change when we apply an increasing map to every value, such as a logarithm or a change of units.

::: theorem thm:perm-ranks-uniform (Ranks are uniform)
Let $Z_1, \dots, Z_N$ be exchangeable, with $P(Z_i = Z_j) = 0$ for $i \ne j$. Then the rank vector $R$ is uniform on the $N!$ permutations of $\{1, \dots, N\}$: $P(R = r) = \frac{1}{N!}$ for each permutation $r$. This holds for an i.i.d. sample from a continuous law.
:::

::: proof
With probability 1 the values are distinct, so $R$ is a permutation. Reordering the values reorders the ranks: the rank vector of $Z \circ \sigma$ is $R \circ \sigma$. Fix permutations $r$ and $\sigma$. Since $Z \circ \sigma$ has the law of $Z$, its rank vector has the law of $R$, and
$$ P(R = r) = P(R \circ \sigma = r) = P(R = r \circ \sigma^{-1}) . $$
As $\sigma$ runs over all permutations, $r \circ \sigma^{-1}$ runs over all permutations too. So all $N!$ values of $R$ have the same probability, which is $\frac{1}{N!}$.

For an i.i.d. sample from a continuous law $F$, the sample is exchangeable, and for $i \ne j$ independence gives $P(Z_i = Z_j) = \int P(Z_j = x) \, dF(x) = 0$, since $F$ has no atoms.
:::

::: lean thm:perm-ranks-uniform
:::

So each rank $R_i$ is uniform on $\{1, \dots, N\}$, with mean $\frac{N+1}{2}$ and variance $\frac{N^2 - 1}{12}$. The law of a rank statistic under the hypothesis is the same for every continuous law: it is a count over permutations. Tests built on ranks are called distribution-free for this reason.

## The permutation distribution

Exchangeability says more than ranks can say. Given the values in the data, every arrangement of them is equally likely.

::: definition def:perm-permutation-distribution (Permutation distribution)
Let $T$ be a statistic of a vector of $N$ values, and $z$ the data. The **permutation distribution** of $T$ is the law of $T(z \circ \Pi)$ for a permutation $\Pi$ drawn uniformly from the $N!$ permutations, with $z$ held fixed.
:::

::: lean def:perm-permutation-distribution
:::

The permutation distribution is a law that we can compute from the data, by a count. When the data are exchangeable under a hypothesis, it is the law of $T$ given the values of the data (Section 5 proves what a test needs from this). Fisher made the idea the base of the design of experiments: the experimenter assigns the treatments at random, and the random assignment creates the symmetry.

::: example ex:perm-tea (The lady tasting tea)
A lady claims that she can tell whether the milk or the tea went first into a cup. Fisher's test gives her 8 cups, 4 of each kind, in a random order, and she must pick the 4 cups with the milk first [@fisher1935, Chapter II], as in @ex:hyt-tea. If she cannot tell, her choice is one of the $\binom{8}{4} = 70$ sets of 4 cups, and the random order makes each set equally likely to be the right one. The number of cups she gets right has a hypergeometric law: $P(4) = \frac{1}{70} = 0.014$ and $P(3) = \frac{16}{70}$. Only a perfect score is evidence at the level 0.05.
:::

S22 met random assignment in its first chapter, as the reason why an experiment can show a cause. Here it shows its second use: the random assignment gives the test its law, with no model of the population. The rest of the chapter uses the symmetry in three ways. Sections 2 and 3 flip signs, Sections 4 and 6 permute ranks, and Section 5 permutes the values themselves.

::: check chk:perm-symmetry
1. Find the ranks of 2.5, 7.1, 0.3, 7.1, 4.0.
2. For an i.i.d. continuous sample of size 5, what is $P(R_1 = 1, R_2 = 2)$?
3. Are $Z_1 = X$ and $Z_2 = 2X$ exchangeable for a random variable $X$ that is not constant?
:::
