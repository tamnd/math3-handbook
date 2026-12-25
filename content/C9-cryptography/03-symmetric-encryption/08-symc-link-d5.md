---
title: MixColumns as a code
---

## A code of length 8 {#sec:symc-link-code link=D5}

This section links MixColumns to the codes of D5. The rest of the book does not depend on it. The designers of AES took their matrix from coding theory, and one theorem of D5 says that no matrix does better.

Write the four bytes of a column $u$ and the four bytes of its image $Mu$ next to each other. The set
$$ C = \{ (u, Mu) : u \in \mathbb{F}_{256}^4 \} $$ {#eq:symc-code}
is a subspace of $\mathbb{F}_{256}^8$ of dimension 4. So it is a [[linear-code|linear code]] (@def:lcod-linear-code) with the generator matrix $G = [\, I_4 \mid M^{\mathsf T} \,]$. The alphabet of the code has 256 symbols, one for each byte. The [[hamming-weight|weight]] of the word $(u, Mu)$ is $\operatorname{wt}(u) + \operatorname{wt}(Mu)$. The least weight of a word other than 0 is the [[minimum-distance|minimum distance]] of the code, by @thm:lcod-min-weight. But it is also the branch number of $M$ as we defined it in @sec:symc-aes. So we have a dictionary.

| In AES | In coding theory |
| --- | --- |
| a column and its image | a codeword of length 8 |
| the number of nonzero bytes in both | the weight of the codeword |
| the branch number of $M$ | the minimum distance $d$ of $C$ |
| all square submatrices of $M$ are invertible | every 4 columns of $G$ are independent |
| the largest possible branch number | an MDS code |

::: proposition prop:symc-branch-code (The branch number is at most 5)
Let $A$ be an invertible matrix of size $r$ over a finite field. Its branch number is the minimum distance of the code $\{(u, Au)\}$ of length $2r$ and dimension $r$. It is at most $r + 1$, with equality exactly when the code is an MDS code. For $r = 4$ the bound is 5, and $M$ reaches it.
:::

::: proof
The first claim was shown above for $M$, and the proof is the same for $A$. The [[singleton-bound|Singleton bound]] (@thm:cbd-singleton) gives $k + d \le n + 1$. Here $k = r$ and $n = 2r$, so $d \le r + 1$. Equality is the definition of an [[mds-code|MDS code]] (@def:cbd-mds). By @prop:symc-mixcolumns the branch number of $M$ is 5.
:::

The fourth line of the table is the criterion of @prop:cbd-mds-columns. Choose $4 - j$ columns of the part $I_4$ and $j$ columns of the part $M^{\mathsf T}$. Their determinant is, up to the sign, a minor of $M$ of size $j$. So the 69 minors of @exr:symc-mixcolumns are the 70 choices of 4 columns among 8, without the choice of $I_4$ itself.

::: example ex:symc-min-words (The words of weight 5)
How many columns $u$ reach the value 5? Choose 5 of the 8 positions. The words of $C$ that are 0 at the other three positions form a space of dimension $4 - 3 = 1$, because every 3 columns of $G$ are independent. So there are 255 such words other than 0. They have weight at most 5, and since $d = 5$, exactly 5. Altogether there are $\binom{8}{5} \cdot 255 = 14280$ words of weight 5, among $2^{32} - 1$ words other than 0.
:::

Compare the small cipher of @sec:symc-differential. It only moves bits, and such a map $A$ has $\operatorname{wt}(Au) = \operatorname{wt}(u)$. So a single bit goes to a single bit, and the branch number, counted in bits, is 2. This is why its best trail has only four active S-boxes in three rounds.

The code also gives a second fact. An MDS code with $d = 5$ corrects 4 erasures (@prop:chan-erasures). In AES this means that any four of the eight bytes of a column and its image determine the other four. An adversary who knows two bytes before MixColumns and two after knows the whole column.

Why did the designers not take a larger matrix? Eight bytes at a time would give the branch number 9. But the matrix has 64 entries, and each multiplication costs time. The entries $\texttt{01}$, $\texttt{02}$ and $\texttt{03}$ of $M$ are cheap, since a product with them takes at most one shift and two additions. And 25 active S-boxes in four rounds are enough.

::: check chk:symc-link-d5
1. What is the branch number of the identity matrix of size 4?
2. Which word of $C$ belongs to $u = (\texttt{01}, 0, 0, 0)$, and what is its weight?
3. A matrix of size 4 over $\mathbb{F}_{256}$ has one entry equal to 0. Can its branch number be 5?
:::
