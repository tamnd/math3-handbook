---
title: The branching rule and Young's rule
---

The standard basis tells us how $S^\lambda$ behaves under the subgroup $S_{n - 1}$ of the permutations that fix $n$. A second count with tableaux finds the multiplicities of the characters $\chi^\lambda$ in the permutation characters $\xi^\mu$.

## Removing the largest number

A box of $\lambda$ is a corner if it is the last box of its row and of its column. Let $r_1 < r_2 < \dots < r_m$ be the rows of the corners, and let $\lambda^i$ be $\lambda$ with the corner of row $r_i$ removed. In a standard tableau, $n$ is the largest number, so it lies in a corner. Removing it gives a standard tableau of a shape $\lambda^i$, and every standard tableau of shape $\lambda^i$ arises once in this way.

::: theorem thm:ytab-branching (The branching rule) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
Let $\lambda$ be a partition of $n \ge 2$, with $\lambda^1, \dots, \lambda^m$ as above. Then
$$ \operatorname{Res}^{S_n}_{S_{n - 1}} S^\lambda \cong S^{\lambda^1} \oplus \dots \oplus S^{\lambda^m}, \qquad \operatorname{Res}^{S_n}_{S_{n - 1}}\chi^\lambda = \sum_{i = 1}^m \chi^{\lambda^i} . $$
:::

::: proof
For $i = 0, \dots, m$, let $V^{(i)}$ be the span of the $e_t$ for the standard $t$ with $n$ in one of the rows $r_1, \dots, r_i$. So $V^{(0)} = 0$ and $V^{(m)} = S^\lambda$. By @thm:ytab-standard-basis, $\dim V^{(i)} = f^{\lambda^1} + \dots + f^{\lambda^i}$.

Define a linear map $\theta_i: M^\lambda \to M^{\lambda^i}$ on tabloids: $\theta_i\{t\}$ is $\{t\}$ with $n$ removed if $n$ lies in row $r_i$ of $\{t\}$, and $0$ otherwise. A $\sigma \in S_{n - 1}$ fixes $n$, so $\theta_i$ is a homomorphism of representations of $S_{n - 1}$. Let $t$ be standard, with $n$ in the corner of row $r_j$ and column $c = \lambda_{r_j}$. The tabloids of $e_t$ are the $\{qt\}$ for $q \in C_t$, and $n$ lies in column $c$ of $qt$.

- If $j = i$, then $n$ lies in row $r_i$ of $qt$ exactly when $q$ fixes $n$. These $q$ form the column group of the tableau $t'$ that is $t$ without $n$. So $\theta_i(e_t) = e_{t'}$.
- If $j < i$, then $\lambda_{r_i} < \lambda_{r_j} = c$, so column $c$ has no box in row $r_i$, and $\theta_i(e_t) = 0$.

So $\theta_i$ maps $V^{(i)}$ onto the span of the standard polytabloids of shape $\lambda^i$, which is $S^{\lambda^i}$, and $V^{(i - 1)}$ lies in its kernel. The kernel of $\theta_i$ on $V^{(i)}$ has the dimension $\dim V^{(i)} - f^{\lambda^i} = \dim V^{(i - 1)}$, so it is $V^{(i - 1)}$.

Now $V^{(m)} = S^\lambda$ is invariant under $S_{n - 1}$. If $V^{(i)}$ is invariant, then so is $V^{(i - 1)}$, the kernel of a homomorphism on $V^{(i)}$. By induction downward, each $V^{(i)}$ is invariant, and $\theta_i$ induces $V^{(i)}/V^{(i - 1)} \cong S^{\lambda^i}$. By Maschke's theorem (@thm:msk-maschke), $V^{(i)} \cong V^{(i - 1)} \oplus S^{\lambda^i}$, and the claim follows.
:::

This is the **branching rule**. The constituents are distinct, so the restriction has no multiple constituents. @fig:ytab-branching shows the rule as the edges of Young's lattice of @sec:symr-lattice. Restrict $\chi^\lambda$ from $S_n$ to $S_{n - 1}$, then to $S_{n - 2}$, and so on down to $S_1$. The constituents at the end are the paths from $\emptyset$ up to $\lambda$, so $\chi^\lambda(1) = f^\lambda$ again. In the standard basis, each path is one standard tableau.

::: figure fig:ytab-branching {fig=a8-ytab-branching width=0.95}
Young's lattice from level $0$ to level $5$. An edge joins $\mu$ to $\lambda$ when $\mu$ is $\lambda$ with one box removed. By the branching rule, the constituents of the restriction of $\chi^\lambda$ to $S_{n - 1}$ are the diagrams one level below that are joined to $\lambda$. The thick edges below $(3, 2)$ show that the restriction of $\chi^{(3, 2)}$ to $S_4$ is $\chi^{(3, 1)} + \chi^{(2, 2)}$.
:::

::: proposition prop:ytab-sum-squares (The sum of the squares) {lean="none: the proof needs the dimensions of the Specht modules or the Robinson-Schensted correspondence, which Mathlib does not have, and is left to a later pass"}
For each $n \ge 1$,
$$ \sum_{\lambda \vdash n} (f^\lambda)^2 = n! . $$
:::

::: proof
By @thm:ytab-irreducible and @cor:ytab-dimension, the irreducible characters of $S_n$ are the $\chi^\lambda$ with $\chi^\lambda(1) = f^\lambda$. Apply @cor:chor-sum-squares to $G = S_n$.
:::

For $n = 4$, this is $1 + 9 + 4 + 9 + 1 = 24$. @exr:ytab-sum-squares-lattice proves the identity from the lattice, and the Link section gives a bijection.

## Kostka numbers

Let $\mu = (\mu_1, \dots, \mu_l)$ be a partition of $n$. A filling of $\lambda$ with content $\mu$ puts the number $i$ into $\mu_i$ boxes of $\lambda$, for $i = 1, \dots, l$.

::: definition def:ytab-kostka (Kostka number)
Let $\lambda$ and $\mu$ be partitions of $n$. The **Kostka number** $K_{\lambda\mu}$ is the number of fillings of $\lambda$ with content $\mu$ whose rows increase weakly from left to right and whose columns increase strictly from top to bottom.
:::

::: lean def:ytab-kostka
:::

A filling with content $(1^n)$ is a filling with $1, \dots, n$, so $K_{\lambda(1^n)} = f^\lambda$. For $\lambda = (3, 1)$ and $\mu = (2, 1, 1)$, the two $1$s fill the first two boxes of the top row, and the fillings are $112|3$ and $113|2$. So $K_{(3, 1)(2, 1, 1)} = 2$.

In such a filling, the entries of column $c$ increase strictly, so the entry in row $r$ is at least $r$. So the entries $\le k$ lie in the first $k$ rows, and $\mu_1 + \dots + \mu_k \le \lambda_1 + \dots + \lambda_k$. Hence $K_{\lambda\mu} \ne 0$ implies $\lambda \trianglerighteq \mu$. If $\lambda = \mu$, the entries $\le k$ fill the first $k$ rows for every $k$, so row $i$ holds only $i$, and $K_{\lambda\lambda} = 1$. The matrix of the Kostka numbers is unitriangular in the dominance order.

## Young's rule

::: theorem thm:ytab-young-rule (Young's rule) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
For each partition $\mu$ of $n$,
$$ \xi^\mu = \sum_{\lambda \vdash n} K_{\lambda\mu}\,\chi^\lambda . $$ {#eq:ytab-young-rule}
:::

::: proof
Let $R_1, \dots, R_l$ be the blocks of the Young subgroup $S_\mu$ (@def:symr-young-subgroup). By @thm:indr-frobenius-reciprocity and @prop:msk-invariants-dim, the multiplicity of $\chi^\lambda$ in $\xi^\mu = \operatorname{Ind}_{S_\mu}^{S_n} 1$ is
$$ \langle 1, \operatorname{Res}_{S_\mu}\chi^\lambda \rangle_{S_\mu} = \dim (S^\lambda)^{S_\mu} . $$
For a tableau $s$ of shape $\lambda$, let $T(s)$ be the filling that replaces each entry by the index $i$ of its block $R_i$. It has content $\mu$. Let $P = \sum_{\sigma \in S_\mu}\sigma$. Then $P/|S_\mu|$ is a projection of $S^\lambda$ onto $(S^\lambda)^{S_\mu}$, and $E_s = Pe_s$ has the following properties.

1. If $T(s) = T(s')$, then $s' = \sigma s$ for a $\sigma \in S_\mu$, and $E_{s'} = P\sigma e_s = E_s$. So we write $E_T$ for $T = T(s)$.
2. If a column of $s$ holds two entries $a, b$ of one block, then $\tau = (a\ b)$ lies in $S_\mu \cap C_s$. By @lem:ytab-polytabloid-action, $E_s = P\tau e_s = -E_s$, so $E_s = 0$.
3. If $s$ is standard, then the rows and the columns of $T(s)$ increase weakly, since the blocks are intervals. If moreover $E_s \ne 0$, then by 2 the columns increase strictly.

By 1 to 3 and @thm:ytab-standard-basis, $(S^\lambda)^{S_\mu}$ is spanned by the $E_T$ for the $K_{\lambda\mu}$ fillings $T$ of @def:ytab-kostka. It remains to show that these $E_T$ are independent.

The orbits of $S_\mu$ on the tabloids of shape $\lambda$ correspond to the row classes $[U]$ of fillings $U$ with content $\mu$, where $[U]$ records only which numbers each row holds. Let $O_{[U]}$ be the sum of the tabloids of the orbit. Then $P\{s\}$ is a positive multiple of $O_{[T(s)]}$, so $E_T = \sum_{q \in C_s}\varepsilon(q)\,P\{qs\}$ is a combination of the $O_{[T \circ q]}$, where $T \circ q$ is $T$ with each column permuted by $q$. Order the row classes as the tabloids of @sec:ytab-basis: let $m_{rk}(U)$ be the number of entries $\le k$ in the first $r$ rows, and put $[U] \trianglerighteq [V]$ if $m_{rk}(U) \ge m_{rk}(V)$ for all $r, k$.

Let $T$ be one of our fillings, and $U = T \circ q$. In column $c$ of $T$, the $a_c(k)$ entries $\le k$ occupy the top $a_c(k)$ boxes. In column $c$ of $U$ they are anywhere, so at most $\min(a_c(k), r)$ of them lie in the first $r$ rows. Summing over $c$, $m_{rk}(U) \le m_{rk}(T)$. If equality holds for all $r$ and $k$, then each column of $U$ has its entries $\le k$ on top, for each $k$, so it increases and $U = T$. The entries of a column of $T$ are distinct, so this happens only for $q = 1$. Hence $O_{[T]}$ occurs in $E_T$ with a nonzero coefficient, and every other $O_{[U]}$ in $E_T$ has $[U] \triangleleft [T]$. Since the rows of $T$ increase, $T$ is determined by $[T]$. Now the argument for independence in @thm:ytab-standard-basis applies to a maximal $[T]$ in a relation $\sum b_T E_T = 0$.
:::

A vector $v \in (S^\lambda)^{S_\mu}$ defines the homomorphism $M^\mu \to S^\lambda$ that sends the tabloid with the rows $R_1, \dots, R_l$ to $v$. Up to taking adjoints, these are the semistandard homomorphisms $S^\lambda \to M^\mu$ of James, and the $E_T$ give a basis of them.

This is **Young's rule**. By the remarks after @def:ytab-kostka, it refines @prop:symr-triangular: the integer $m_{\mu\lambda}$ there is $K_{\lambda\mu}$. For $\mu = (2, 1, 1)$, the fillings $1123$, $112|3$, $113|2$, $11|23$ and $11|2|3$ give
$$ \xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)} , $$
as in @sec:symr-tables. For $\mu = (1^n)$, Young's rule says that $\chi^\lambda$ occurs $f^\lambda$ times in the regular character. The Go function `Kostka` of the package counts the fillings, and the test checks @eq:ytab-young-rule for $n \le 7$.

::: check chk:ytab-rules
1. Restrict $\chi^{(3, 2)}$ to $S_4$ by the branching rule, and compare the degrees.
2. Compute $K_{(3, 2)(2, 2, 1)}$.
3. Which $\lambda \vdash 4$ satisfy $K_{\lambda(2, 2)} \ne 0$? Decompose $\xi^{(2, 2)}$.
:::
