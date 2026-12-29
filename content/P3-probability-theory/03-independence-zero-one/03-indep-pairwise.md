---
title: Pairwise is not mutual
---

The definition of independent σ-algebras asks for the product rule for each finite subfamily, and not only for pairs. P1 showed with two coins that the condition for pairs is weaker (@prop:pairwise-not-mutual). This section turns that example into a tool. From $k$ fair bits it builds $2^k - 1$ bits that are pairwise independent, and pairwise independence is enough for some computations.

::: example ex:indep-xor (The XOR of two bits)
Let $B_1$ and $B_2$ be independent fair bits, and let $B_3 = B_1 \oplus B_2$ be their sum modulo $2$, the XOR. The four outcomes $(B_1, B_2) = (0, 0), (0, 1), (1, 0), (1, 1)$ have the probability $\frac14$ each, and $B_3$ takes the values $0, 1, 1, 0$ on them.

Take the events $E_1 = \{B_1 = 1\}$, $E_2 = \{B_2 = 1\}$ and $E_3 = \{B_3 = 1\}$. Each has two of the four outcomes, so its probability is $\frac12$. Each two of them share exactly one outcome, so the probability of each intersection of two is $\frac14 = \frac12 \cdot \frac12$. But $E_1 \cap E_2 \cap E_3$ is empty, since $B_1 = B_2 = 1$ gives $B_3 = 0$. So $\mathbb{P}(E_1 \cap E_2 \cap E_3) = 0 \ne \frac18$. The event "the two coins agree" of P1 is the complement $E_3^c$.
:::

@fig:indep-xor draws the three events on the four outcomes.

::: figure fig:indep-xor {fig=p3-indep-xor width=1.0 panels=3}
The four outcomes of two fair bits. (a) The event $E_1 = \{B_1 = 1\}$. (b) The event $E_2 = \{B_2 = 1\}$. (c) The event $E_3 = \{B_1 \oplus B_2 = 1\}$. Each two events share exactly one outcome, and the three share none.
:::

So $B_1$, $B_2$ and $B_3$ are pairwise independent, and each of them is a function of the other two. The same construction works with more bits.

::: definition def:indep-pairwise-family (The pairwise independent family of $k$ bits)
Let $B_1, \ldots, B_k$ be independent fair bits. For each nonempty set $S \subseteq \{1, \ldots, k\}$ put
$$ Y_S = \sum_{i \in S} B_i \bmod 2 . $$
The $2^k - 1$ bits $Y_S$ are the pairwise independent family of $k$ bits. For $k = 2$ they are $B_1$, $B_2$ and $B_1 \oplus B_2$.
:::

::: lean def:indep-pairwise-family
:::

::: proposition prop:indep-xor (The family is pairwise independent)
1. Each $Y_S$ is a fair bit.
2. For distinct nonempty sets $S$ and $T$, the bits $Y_S$ and $Y_T$ are independent.
3. For $k \ge 2$ the family is not mutually independent: for distinct nonempty $S$ and $T$ with $U = S \mathbin{\triangle} T$, $Y_U = Y_S \oplus Y_T$, and $\mathbb{P}(Y_S = Y_T = Y_U = 1) = 0$.
:::

::: proof
Write the seed as $x = (B_1, \ldots, B_k)$, a uniform point of $\{0, 1\}^k$. Each of the $2^k$ seeds has the probability $2^{-k}$, so each claim is a count of seeds.

For part 1, take $i \in S$. The map that changes the bit $B_i$ is a bijection of $\{0, 1\}^k$, and it changes $Y_S$. So exactly half of the seeds have $Y_S = 1$.

For part 2, the sets differ, so one of them has an element that the other one does not have. Say $i \in S \setminus T$; the other case is the same. For each value $b$ of $Y_T$, the seeds with $Y_T = b$ are closed under the change of $B_i$, since $i \notin T$. On these seeds the change of $B_i$ changes $Y_S$, so half of them have $Y_S = 1$. By part 1 there are $2^{k-1}$ seeds with $Y_T = b$, so each of the four values of $(Y_S, Y_T)$ has $2^{k-2}$ seeds. This is the probability $\frac14 = \frac12 \cdot \frac12$.

For part 3, each $B_i$ with $i \in S \cap T$ appears twice in $Y_S + Y_T$, so $Y_S \oplus Y_T = Y_U$. If $Y_S = Y_T = 1$ then $Y_U = 0$. The set $U$ is nonempty, since $S \ne T$.
:::

::: lean prop:indep-xor
:::

The program checks part 2, and so part 1, by counting the seeds, for $k = 2, \ldots, 6$. It checks part 3 for one triple of masks with $k = 3$. For $k$ bits it uses the mask of $S$, a number from $1$ to $2^k - 1$, and the parity of the bits of $x$ in $S$.

::: algorithm alg:indep-pairwise-bits (The pairwise independent bits) {lean="none: checked by the Go tests"}
Input: a seed $x \in \{0, 1\}^k$, coded as a number from $0$ to $2^k - 1$, and a mask $s$ from $1$ to $2^k - 1$.

1. Compute the bits of $x$ in the places of $s$: the bitwise AND of $x$ and $s$.
2. Count the bits equal to $1$ in it.
3. Return this count modulo $2$, the bit $Y_S(x)$.

To check pairwise independence for two masks $s \ne t$, count over all $2^k$ seeds the four values of $(Y_S, Y_T)$. Each count must be $2^{k-2}$.
:::

```go file=examples/P3/zeroone/zeroone.go region=pairwise
return bits.OnesCount(s&x) & 1 // the parity of the bits of x in S
```

## Variances still add

The variance of a sum needs only pairs of the variables.

::: proposition prop:indep-variance-pairwise (Variances add under pairwise independence)
Let $X_1, \ldots, X_n$ be pairwise independent with finite variances. Then
$$ \operatorname{Var}(X_1 + \cdots + X_n) = \operatorname{Var}(X_1) + \cdots + \operatorname{Var}(X_n) . $$
:::

::: proof
By @thm:variance-of-sum the variance of the sum is $\sum_i \operatorname{Var}(X_i) + 2 \sum_{i < j} \operatorname{Cov}(X_i, X_j)$. For $i \ne j$ the variables $X_i$ and $X_j$ are independent, so $\mathbb{E}[X_i X_j] = \mathbb{E}[X_i] \, \mathbb{E}[X_j]$ by @prop:indep-mean-product, and each covariance is $0$.
:::

::: lean prop:indep-variance-pairwise
:::

So Chebyshev's inequality, and with it the weak law of P1 (@thm:weak-law), holds for pairwise independent variables. Etemadi proved in 1981 that even the strong law holds for pairwise independent variables with one law and a finite mean, and N6 gives his proof (@thm:fub-strong-law).

::: example ex:indep-sum-pairwise (A pairwise independent sum with a strange law)
Take $k = 3$ and the sum $Z = \sum_S Y_S$ of the $7$ bits. By @prop:indep-variance-pairwise, $\mathbb{E}[Z] = \frac72$ and $\operatorname{Var}(Z) = 7 \cdot \frac14 = \frac74$. For $7$ mutually independent fair bits the sum is binomial, with the same mean and variance and the values $0$ to $7$.

The law of $Z$ is far from the binomial law. For the seed $x = 0$ all bits are $0$. For a seed $x \ne 0$, exactly half of the $8$ subsets $S$ of $\{1, 2, 3\}$ have an odd number of places where $x$ is $1$, and the empty set is not one of them. So $Z = 4$. The law of $Z$ is $\mathbb{P}(Z = 0) = \frac18$ and $\mathbb{P}(Z = 4) = \frac78$. Its variance is $16 \cdot \frac78 - \frac{49}{4} = \frac74$, as the proposition says. The program finds the law $\mathbb{P}(Z = 0) = 2^{-k}$ and $\mathbb{P}(Z = 2^{k-1}) = 1 - 2^{-k}$ for $k = 2, \ldots, 5$. Pairwise independence keeps the mean and the variance, and it loses the shape of the law.
:::

## Fewer random bits

A randomized algorithm that uses only pairs of its random bits can run with the pairwise independent family. It then needs only $k$ true random bits for $2^k - 1$ bits, and each of the $2^k$ seeds can be tried in turn. The best seed is at least as good as the mean. This method removes the chance from the algorithm, and it is called derandomization.

::: example ex:indep-max-cut (A large cut of the Petersen graph)
A cut of a graph is a colouring of its vertices with two colours, and its size is the number of edges whose ends have different colours. Colour each vertex with a fair bit. An edge is cut when its two bits differ, which has the probability $\frac12$ if the two bits are independent. So the mean size of the cut is half the number of edges, and this needs only pairwise independence.

The Petersen graph has $10$ vertices and $15$ edges. With $k = 4$ there are $15$ bits $Y_S$, and vertex $v$ gets the bit $Y_S$ with the mask $s = v + 1$. Over the $16$ seeds the sizes of the cuts are
$$ 0, 11, 9, 8, 10, 7, 7, 8, 7, 8, 6, 7, 5, 8, 8, 11 , $$
with the mean $\frac{120}{16} = 7.5 = \frac{15}{2}$. So some seed gives a cut of at least $8$. The best seeds give $11$, and a search of all $2^{10}$ colourings finds that the largest cut is $12$. A random colouring with $10$ independent bits needs $10$ random bits; the pairwise family needs $4$, and the search over the seeds needs none.
:::

```go file=examples/P3/zeroone/zeroone.go region=cut
cuts := make([]int, 1<<k)
for x := uint(0); x < 1<<k; x++ {
    for _, e := range edges {
        a := PairwiseBit(uint(e[0]+1), x)
        b := PairwiseBit(uint(e[1]+1), x)
        cuts[x] += a ^ b // the edge is cut when the colours differ
    }
}
return cuts
```

::: check chk:indep-pairwise
1. For $k = 3$, list the seven bits $Y_S$ for the seed $x = (1, 0, 1)$, and check that four of them are $1$.
2. Let $X_1, \ldots, X_n$ be pairwise independent with mean $\mu$ and variance $\sigma^2$. Bound $\mathbb{P}(|\bar X_n - \mu| \ge \varepsilon)$.
3. In @ex:indep-max-cut, why must the masks of different vertices be different?
:::
