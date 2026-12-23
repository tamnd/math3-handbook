---
title: The Singleton bound
---

The first bound compares codewords after a part of each word is deleted. It holds for every alphabet.

::: theorem thm:cbd-singleton (Singleton bound)
For $1 \le d \le n$ and $q \ge 2$,
$$ A_q(n, d) \le q^{n - d + 1} . $$ {#eq:cbd-singleton}
So every $[n, k, d]_q$ code with $k \ge 1$ has $k + d \le n + 1$. This is the **Singleton bound**.
:::

::: proof
Let $C$ be a code of length $n$ in which any two words have distance at least $d$. Delete the last $d - 1$ coordinates of every codeword (@fig:cbd-singleton). If two different codewords became equal, they would differ only in the $d - 1$ deleted coordinates, and their distance would be less than $d$. So the shortened words are distinct words of length $n - d + 1$, and there are at most $q^{n - d + 1}$ of them. A linear code has $q^k$ words, so $k \le n - d + 1$.
:::

::: lean thm:cbd-singleton
:::

::: figure fig:cbd-singleton {fig=d5-cbd-singleton width=1}
The nine words of the tetracode, a $[4, 2, 3]_3$ code, as columns. After we delete $d - 1 = 2$ coordinates, the words are still distinct. Here every pair over $\mathbb{F}_3$ appears once, so the code meets the bound.
:::

The Hamming code of A1 has $k + d = 4 + 3 = 7$, and the bound allows 8. For binary codes the bound is weak. It gives $A_2(10, 5) \le 64$, and the true value is 12 [@best1978].

## Codes that meet the bound

::: definition def:cbd-mds (MDS code)
An $(n, M, d)_q$ code with $M = q^{n - d + 1}$ is a **maximum distance separable code**, or MDS code. A linear $[n, k, d]_q$ code with $k \ge 1$ is MDS exactly when $d = n - k + 1$.
:::

::: lean def:cbd-mds
:::

The whole space $\mathbb{F}_q^n$ with $d = 1$ is MDS. So is the repetition code $[n, 1, n]_q$. For $n \ge 2$ the words with coordinate sum 0 form an MDS code $[n, n - 1, 2]_q$. These three families exist for every $q$, and we call them the trivial MDS codes. The tetracode is another example. In Chapter 7 the Reed-Solomon codes give MDS codes of length up to $q$ for every dimension.

::: proposition prop:cbd-mds-columns (MDS codes and columns) {lean="none: the four conditions on columns, information sets and the check matrix need a long chain of equivalences"}
Let $C$ be an $[n, k]_q$ code with $1 \le k \le n$ and generator matrix $G$. The following are equivalent.

1. $C$ is an MDS code.
2. Every $k$ columns of $G$ are linearly independent.
3. Every set of $k$ positions is an information set of $C$.

If $k \le n - 1$ and $H$ is a check matrix of $C$, they are also equivalent to this statement.

4. Every $n - k$ columns of $H$ are linearly independent.
:::

::: proof
Let $S$ be a set of $k$ positions, and let $G_S$ be the $k \times k$ matrix of the columns of $G$ in $S$. The codeword $mG$ has the entries $m G_S$ on $S$. The columns in $S$ are independent exactly when $G_S$ is invertible, and that is the definition of an information set. So 2 and 3 are equivalent.

By the Singleton bound, $C$ is MDS exactly when $d \ge n - k + 1$. This means that no nonzero codeword has $k$ or more zeros. So $C$ is MDS exactly when, for every set $S$ of $k$ positions, $m G_S = 0$ only for $m = 0$. This says that every $G_S$ is invertible, so 1 and 2 are equivalent.

By @thm:lcod-columns, $d$ is the least number of dependent columns of $H$. So $d \ge n - k + 1$ exactly when every $n - k$ columns of $H$ are independent, and 1 and 4 are equivalent.
:::

So any $k$ symbols of a codeword of an MDS code determine the other $n - k$. If $n - k$ symbols are erased, in any positions, we can compute them again. Storage systems use this property.

::: proposition prop:cbd-mds-dual (The dual of an MDS code) {lean="none: rests on prop:cbd-mds-columns"}
Let $1 \le k \le n - 1$. An $[n, k]_q$ code $C$ is MDS if and only if $C^{\perp}$ is MDS.
:::

::: proof
The dual is an $[n, n - k]_q$ code, and $1 \le n - k \le n - 1$. A check matrix $H$ of $C$ is a generator matrix of $C^{\perp}$. By statement 4 of @prop:cbd-mds-columns, $C$ is MDS exactly when every $n - k$ columns of $H$ are independent. By statement 2 for the code $C^{\perp}$ of dimension $n - k$, the same condition says that $C^{\perp}$ is MDS.
:::

The condition on $k$ is needed, because for $k = n$ the dual is $\{0\}$, which has no minimum distance.

::: proposition prop:cbd-binary-mds (Binary MDS codes) {lean="none: rests on thm:lcod-systematic"}
Let $n \ge 1$. The binary linear MDS codes of length $n$ are the repetition code $[n, 1, n]$, the whole space $[n, n, 1]$ and, for $n \ge 2$, the even weight code $[n, n - 1, 2]$.
:::

::: proof
We saw that these codes are MDS. For $n = 1$ the only code with $k \ge 1$ is $\mathbb{F}_2$, which is the repetition code and the whole space at the same time. Let $n \ge 2$, and let $C$ be an MDS code of dimension $k$.

If $k = 1$, the nonzero codeword has weight $d = n$, so $C$ is the repetition code. If $k = n$, then $C = \mathbb{F}_2^n$. Let $2 \le k \le n - 1$. The first $k$ positions are an information set, so $C$ has a generator matrix $[\, I_k \mid A \,]$. Each row has weight at least $d = n - k + 1$. It has a single 1 in the first $k$ positions, so all its $n - k$ entries in $A$ are 1. The sum of the first two rows is a nonzero codeword of weight 2. So $n - k + 1 \le 2$, which leaves only $k = n - 1$. Then $A$ is one column of ones, every row has weight 2, and $C$ lies in the even weight code. Both have dimension $n - 1$, so they are equal.
:::

For $n = 2$ the repetition code and the even weight code are the same code $\{00, 11\}$.

## How long can an MDS code be?

For a fixed $q$ and $k$ the length of an MDS code is limited. The MDS conjecture goes back to a question of B. Segre in 1955. It says that a linear MDS code over $\mathbb{F}_q$ with $2 \le k \le q$ has length at most $q + 1$, except when $q$ is even and $k = 3$ or $k = q - 1$. In the exceptional cases the length is at most $q + 2$. For $k = 1$ there is no limit, because of the repetition codes. A large part of the conjecture is a theorem of S. Ball.

::: proposition prop:cbd-ball-mds (Ball's theorem, stated) {lean="none: the theorem of Ball on MDS codes is not in Mathlib; the proof is long"}
Let $q = p^h$ with $p$ prime and $h \ge 1$, and let $2 \le k \le p$. Every linear MDS code of dimension $k$ over $\mathbb{F}_q$ has length at most $q + 1$.
:::

For $q = p$ this covers all $k$ with $2 \le k \le q$, so the conjecture holds over the prime fields [@ball2012]. The proof is outside the methods of this volume. The notes say more about the other fields.

::: check chk:cbd-singleton
1. What is the largest $k$ that the Singleton bound allows for $n = 10$ and $d = 4$? Does a binary linear code reach it?
2. Find an MDS code with the parameters $[4, 2, 3]$ over $\mathbb{F}_5$, by its generator matrix.
3. Let $C$ be a binary $[n, k]$ code with $2 \le k \le n - 2$. Why is some set of $k$ positions not an information set?
:::
