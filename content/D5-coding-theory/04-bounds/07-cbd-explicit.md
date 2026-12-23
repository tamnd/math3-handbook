---
title: Good codes that one can write down
---

Most linear codes are good, but the families that we can write down with a short formula often fail. This section looks at the first families, and then at what is known about better ones.

::: proposition prop:cbd-hamming-not-good (Hamming codes are not good) {lean="none: rests on thm:hgol-hamming-perfect"}
Let $q$ be a prime power. For $r \ge 2$ let $H_r$ be a matrix whose columns are one nonzero vector from each line through 0 in $\mathbb{F}_q^r$.

1. The codes with the check matrices $H_r$ are the $q$-ary Hamming codes. They have $n = (q^r - 1)/(q - 1)$, $k = n - r$ and $d = 3$. Their rate tends to 1 and their relative distance to 0.
2. The codes with the generator matrices $H_r$ have dimension $r$ and $d = q^{r-1}$. Their relative distance is more than $\theta$ and their rate tends to 0.

Neither family is asymptotically good, and no subfamily is.
:::

::: proof
There are $q^r - 1$ nonzero vectors, and each line has $q - 1$ of them, so $n = (q^r - 1)/(q - 1)$. The columns contain a multiple of each unit vector, so $H_r$ has rank $r$.

1. Two columns lie on different lines, so they are independent. For two columns $u$ and $v$, a multiple of $u + v$ is a third column, and the three are dependent. By @thm:lcod-columns, $d = 3$. So $\delta = 3/n \to 0$, and $R = 1 - r/n \to 1$ since $n \ge q^{r-1}$.
2. Let $m \in \mathbb{F}_q^r$ be nonzero. The codeword $m H_r$ has the letter $m \cdot h$ in the position of the column $h$ of $H_r$. The vectors $x$ with $m \cdot x = 0$ form a subspace with $q^{r-1}$ elements. So $q^r - q^{r-1}$ vectors have $m \cdot x \ne 0$, and they fill $(q^r - q^{r-1})/(q - 1) = q^{r-1}$ lines without 0. So every nonzero codeword has weight $q^{r-1}$. Then $\delta = q^{r-1}(q - 1)/(q^r - 1) > (q - 1)/q = \theta$, and $R = r/n \to 0$.

In a subfamily whose lengths tend to infinity the same limits hold, so no $\delta_0 > 0$ works for the first family and no $R_0 > 0$ for the second.
:::

The binary case of the first family is the family of A1, and the second family consists of the simplex codes of Chapter 3. The argument for the first family is general. If the minimum distances in a family stay bounded, then $\delta \to 0$, and the family is not good. A family that corrects a fixed number of errors at every length therefore cannot be good.

## Explicit good codes

By @prop:cbd-random-good we could search for good codes, but the number of linear codes grows too fast for this. We want a rule that gives the code of length $n$ in a time polynomial in $n$. In 1972 J. Justesen gave such a rule: from Reed-Solomon codes he built binary codes of every rate $R$ with $0 < R < 1$ whose relative distance stays away from 0 [@justesen1972]. Section 7.6 builds them and proves that they are good. In Part IV the expander codes give good codes with a decoder that runs in linear time.

## Is the lower bound the truth?

The upper bounds and the Gilbert-Varshamov curve leave a gap for every $\delta$ with $0 < \delta < 1/2$. For binary codes no family is known that beats the curve $1 - h(\delta)$ in the limit. It is a well-known conjecture that $\alpha_2(\delta) = 1 - h(\delta)$ [@jiang2004]. We know of no proof and no counterexample.

For larger alphabets the answer is different. M. A. Tsfasman, S. G. Vlăduţ and T. Zink built codes from algebraic curves with many points [@tsfasman1982]. For a square $q \ge 49$ these codes reach the line
$$ R + \delta = 1 - \frac{1}{\sqrt{q} - 1} , $$ {#eq:cbd-tvz}
and for some $\delta$ this line is above the curve $1 - h_q(\delta)$. For $q = 49$ this happens for $\delta$ between about $0.365$ and $0.625$, and the largest gain in the rate is about $0.009$. For $q = 256$ the largest gain is about $0.058$. So the greedy bound is not the truth for these $q$. The proof needs the theory of algebraic curves, and this volume does not give it.

## What this chapter leaves out

The table of $A_2(n, d)$ has better upper bounds than ours. The best ones for small $n$ come from linear programming, which Chapter 10 prepares. We also did not discuss codes for a fixed channel. Shannon's theorem (@thm:chan-shannon-bsc) promises rates near $1 - h(p)$ for random errors, and a code that corrects all patterns of $pn$ errors needs $\delta > 2p$. The bounds of this chapter show that for $0 < p < 1/4$ such a code has a smaller rate, since the Elias-Bassalygo curve at $\delta = 2p$ lies below $1 - h(p)$.

## Codes by deletion {#sec:cbd-link-d4 link=D4}

D4 proves a bound of the same kind for binary codes by the method of alterations (@thm:altr-codes). It takes random words, and deletes one word from each pair that is too close. The result is $2^{n-1}/V_2(n, d - 1)$, half of the greedy bound. For linear codes one cannot delete single words. There @prop:cbd-random-linear counts the nonzero words of low weight that a random code contains, and a code without any of them needs no repair.

::: check chk:cbd-explicit
1. A family of binary codes has $d = 101$ for every length. Can it be asymptotically good?
2. Compute the right side of @eq:cbd-tvz for $q = 4$ and $q = 9$. What does it say about codes over $\mathbb{F}_4$?
3. Is the family of all even weight codes asymptotically good?
:::
