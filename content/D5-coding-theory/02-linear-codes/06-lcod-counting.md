---
title: Counting linear codes
---

If we know how many $[n, k]_q$ codes contain a given word, we can choose a code at random and compute the chance that it has a word of small weight. Chapter 4 proves in this way that good linear codes exist.

## The number of codes

A linear code of length $n$ and dimension $k$ is a subspace, and D2 counted the subspaces. D2 stated the count for the field $\mathbb{F}_p$ with $p$ prime (@thm:qan-subspace-count).

::: theorem thm:lcod-count (The number of linear codes) {lean="none: Mathlib has no Gaussian binomial coefficient and no count of the subspaces of a given dimension"}
For $0 \le k \le n$, the number of $[n, k]_q$ codes is the Gaussian binomial coefficient
$$ \binom{n}{k}_q = \frac{(q^n - 1)(q^n - q) \cdots (q^n - q^{k-1})}{(q^k - 1)(q^k - q) \cdots (q^k - q^{k-1})} . $$ {#eq:lcod-count}
:::

::: proof
The proof of D2 uses only the number of elements of the field. We repeat it with $q$. Choose independent vectors $v_1, v_2, \dots$ of $\mathbb{F}_q^n$ one at a time. After $i$ of them, their span has $q^i$ vectors, one for each choice of $i$ coefficients in $\mathbb{F}_q$. The next vector must lie outside this span, so there are $q^n - q^i$ choices. So $\mathbb{F}_q^n$ has $N(n, k) = (q^n - 1)(q^n - q) \cdots (q^n - q^{k-1})$ sequences of $k$ independent vectors. Each sequence is an ordered basis of exactly one subspace of dimension $k$. Each such subspace is isomorphic to $\mathbb{F}_q^k$, so it has $N(k, k)$ ordered bases. The number of subspaces is $N(n, k)/N(k, k)$. By @def:qan-gaussian-binomial this is the value of $\binom{n}{k}_q$ at the number $q$, after we cancel $q^i$ and $q - 1$ in the factors.
:::

::: example ex:lcod-1395 (The binary [6,3] codes)
For $q = 2$, $n = 6$ and $k = 3$ the count is $(63 \cdot 62 \cdot 60)/(7 \cdot 6 \cdot 4) = 234\,360/168 = 1395$. Our program finds the same number by a search over all triples of nonzero words. @fig:lcod-count shows the numbers for all $k$. They are symmetric, because $C \mapsto C^{\perp}$ is a bijection from the $[n, k]_q$ codes to the $[n, n - k]_q$ codes (@prop:lcod-double-dual).
:::

::: figure fig:lcod-count {fig=d5-lcod-count width=0.85}
The number of binary linear codes of length 6 for each dimension $k$.
:::

## A random code contains a given word

Take one of the $\binom{n}{k}_q$ codes at random, each with the same probability. This is a [[finite-probability-space|finite probability space]] whose points are codes.

::: proposition prop:lcod-random-contains (A given word in a random code) {lean="none: rests on thm:lcod-count"}
Let $1 \le k \le n$, and let $C$ be a uniformly random $[n, k]_q$ code. For every nonzero $v \in \mathbb{F}_q^n$,
$$ \mathbb{P}(v \in C) = \frac{q^k - 1}{q^n - 1} . $$ {#eq:lcod-random-contains}
:::

::: proof
First we show that every nonzero word lies in the same number of codes. Let $u$ and $v$ be nonzero. Extend each to a basis of $\mathbb{F}_q^n$. The linear map $T$ that sends the first basis to the second is invertible, and $T(u) = v$. The map $C \mapsto T(C)$ is a bijection of the set of $[n, k]_q$ codes, with the inverse $C \mapsto T^{-1}(C)$. It sends the codes that contain $u$ onto the codes that contain $v$. So both sets have the same size $N$.

Now count the pairs $(v, C)$ with $v \in C$ and $v \ne 0$ in two ways. Let $M = \binom{n}{k}_q$. Each code has $q^k - 1$ nonzero words, so there are $M (q^k - 1)$ pairs. Each of the $q^n - 1$ nonzero words lies in $N$ codes, so there are $(q^n - 1) N$ pairs. So $\mathbb{P}(v \in C) = N/M = (q^k - 1)/(q^n - 1)$.
:::

For the binary $[6, 3]$ codes the probability is $7/63 = 1/9$, so each nonzero word lies in $1395/9 = 155$ codes.

::: example ex:lcod-random-distance (A random code of length 100)
Let $C$ be a random binary $[100, 50]$ code. The ball of radius 10 has $V_2(100, 10) \approx 1.94 \cdot 10^{13}$ words (@thm:chan-ball-volume). By linearity of [[expectation-finite|expectation]], the mean number of nonzero codewords of weight at most 10 is $(V_2(100, 10) - 1)(2^{50} - 1)/(2^{100} - 1) \approx 0.017$. By Markov's inequality (@prop:dp-markov) the probability that there is at least one such word is at most $0.017$. So more than 98% of these codes have $d \ge 11$ and correct 5 errors.
:::

## A random generator matrix

It is easier to draw a matrix than a subspace: choose the $kn$ entries independently and uniformly in $\mathbb{F}_q$. The rows can be dependent, but each single nonzero message is mapped to a uniform word.

::: proposition prop:lcod-random-generator (A random generator matrix)
Let $G$ be a uniformly random $k \times n$ matrix over $\mathbb{F}_q$, and let $m \in \mathbb{F}_q^k$ be nonzero. Then $mG$ is uniform on $\mathbb{F}_q^n$: we have $\mathbb{P}(mG = x) = q^{-n}$ for every $x \in \mathbb{F}_q^n$.
:::

::: proof
Let $m_i \ne 0$. Fix all rows of $G$ except row $i$ in any way, and call their part of the sum $z = \sum_{l \ne i} m_l g_l$. Then $mG = x$ holds exactly when $g_i = m_i^{-1}(x - z)$. So for each choice of the other rows exactly one of the $q^n$ values of $g_i$ works. The number of matrices with $mG = x$ is $q^{(k-1)n}$, out of $q^{kn}$.
:::

::: lean prop:lcod-random-generator
:::

The two models are close. The random matrix has rank $k$ with probability
$$ \frac{N(n, k)}{q^{kn}} = \prod_{i=0}^{k-1} \bigl( 1 - q^{i-n} \bigr) , $$ {#eq:lcod-full-rank}
with the number $N(n, k)$ from the proof of @thm:lcod-count. For $k = 50$, $n = 100$ and $q = 2$ this is more than $1 - 2^{-50}$. Given that the rank is $k$, the code is a uniform $[n, k]_q$ code, since each code has $N(k, k)$ generator matrices. For $k = n$ the product is the probability that a square matrix is invertible. For $q = 2$ it decreases from $1/2$ to $0.2888$ as $n$ grows.

::: check chk:lcod-counting
1. How many $[3, 1]_3$ codes are there? List the binary $[3, 2]$ codes by their check matrices.
2. What is the probability that a random binary $[10, 5]$ code contains $1111111111$?
3. For which $k$ does a random $[n, k]_q$ code contain a given nonzero word with probability 1?
:::
