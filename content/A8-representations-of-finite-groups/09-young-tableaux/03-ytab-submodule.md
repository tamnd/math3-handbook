---
title: The submodule theorem
---

This section proves that $S^\lambda$ is irreducible with the character $\chi^\lambda$. The proof of James uses one inner product on $M^\lambda$ and the lemma on rows and columns of Chapter 8. It needs no character values.

## An inner product on the permutation module

Give $M^\lambda$ the inner product for which the tabloids are an orthonormal basis:
$$ \Big\langle \sum_{\{s\}} a_{\{s\}}\{s\}, \sum_{\{s\}} b_{\{s\}}\{s\} \Big\rangle = \sum_{\{s\}} a_{\{s\}}\overline{b_{\{s\}}} . $$
Each $\sigma \in S_n$ permutes the tabloids, so $\langle \sigma u, \sigma v \rangle = \langle u, v \rangle$, and $\langle \sigma u, v \rangle = \langle u, \sigma^{-1}v \rangle$. As $q$ runs over $C_t$ so does $q^{-1}$, and $\varepsilon(q^{-1}) = \varepsilon(q)$. So
$$ \langle \kappa_t u, v \rangle = \langle u, \kappa_t v \rangle \qquad (u, v \in M^\lambda) . $$ {#eq:ytab-self-adjoint}
For a submodule $U$, the orthogonal complement $U^\perp$ is a submodule, and $M^\lambda = U \oplus U^\perp$ (@cor:msk-unitary-complement).

## James's submodule theorem

::: lemma lem:ytab-submodule (The submodule theorem) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
Let $t$ be a Young tableau of shape $\lambda$.

1. Let $s$ be a Young tableau of a shape $\mu$ of $n$. If two numbers of a row of $s$ lie in one column of $t$, then $\kappa_t\{s\} = 0$. If $\mu = \lambda$ and no two numbers of a row of $s$ lie in one column of $t$, then $\kappa_t\{s\} = \pm e_t$.
2. For every $u \in M^\lambda$, $\kappa_t u$ is a multiple of $e_t$.
3. Every submodule $U$ of $M^\lambda$ contains $S^\lambda$ or lies in $(S^\lambda)^\perp$.
:::

::: proof
1. Let $a$ and $b$ lie in a row of $s$ and in a column of $t$. Then $\tau = (a\ b)$ lies in $C_t$, and $\tau\{s\} = \{s\}$. Let $p_1, \dots, p_m$ be representatives of the left cosets of $\{1, \tau\}$ in $C_t$. Since $\varepsilon(p_i\tau) = -\varepsilon(p_i)$,
$$ \kappa_t = \sum_i \varepsilon(p_i)\,p_i(1 - \tau), \qquad \kappa_t\{s\} = \sum_i \varepsilon(p_i)\,p_i(\{s\} - \tau\{s\}) = 0 . $$
Now let $\mu = \lambda$, with no two numbers of a row of $s$ in one column of $t$. By part 2 of @lem:symr-row-column, for each $i$ the numbers of row $i$ of $s$ lie in the columns $1, \dots, \lambda_i$ of $t$, one in each. So column $c$ of $t$ holds one number from each of the rows $1, \dots, \lambda'_c$ of $s$. Let $q \in C_t$ move, in each column, the number from row $i$ of $s$ into row $i$. Then $qt$ and $s$ have the same rows, so $\{s\} = q\{t\}$. By @lem:ytab-polytabloid-action, $\kappa_t\{s\} = \kappa_t q\{t\} = \varepsilon(q)e_t$.
2. Write $u$ as a combination of tabloids and apply part 1 to each of them.
3. Suppose first that $\kappa_t u \ne 0$ for some $u \in U$ and some tableau $t$. By part 2, $\kappa_t u = ce_t$ with $c \ne 0$. Since $U$ is a submodule, $\kappa_t u \in U$, so $e_t \in U$. Then $U$ contains every $\sigma e_t = e_{\sigma t}$, so $S^\lambda \subseteq U$. Otherwise $\kappa_t u = 0$ for all $u \in U$ and all $t$. By @eq:ytab-self-adjoint, $\langle u, e_t \rangle = \langle u, \kappa_t\{t\} \rangle = \langle \kappa_t u, \{t\} \rangle = 0$. So $U \subseteq (S^\lambda)^\perp$.
:::

## The Specht modules are the irreducible modules

::: theorem thm:ytab-irreducible (The Specht modules are irreducible) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
Let $\lambda$ and $\mu$ be partitions of $n$.

1. $S^\lambda$ is irreducible.
2. If there is a nonzero homomorphism $S^\lambda \to M^\mu$, then $\lambda \trianglerighteq \mu$.
3. The character of $S^\lambda$ is $\chi^\lambda$. So the $S^\lambda$ are pairwise inequivalent, and every irreducible representation of $S_n$ is equivalent to exactly one of them.
:::

::: proof
1. Let $U$ be a submodule of $S^\lambda$. By part 3 of @lem:ytab-submodule, $U = S^\lambda$, or $U \subseteq S^\lambda \cap (S^\lambda)^\perp = 0$.
2. Let $\theta: S^\lambda \to M^\mu$ be a nonzero homomorphism. Extend it to $M^\lambda = S^\lambda \oplus (S^\lambda)^\perp$ by $0$ on the second summand. The $e_t$ span $S^\lambda$, so $\theta(e_t) \ne 0$ for some $t$, and $\theta(e_t) = \theta(\kappa_t\{t\}) = \kappa_t\theta(\{t\})$. Write $\theta(\{t\})$ as a combination of tabloids of shape $\mu$. Then $\kappa_t\{s\} \ne 0$ for one of them, $\{s\}$. By part 1 of @lem:ytab-submodule, no two numbers of a row of $s$ lie in one column of $t$. By part 1 of @lem:symr-row-column, with $s$ in the place of its filling $t$, we get $\lambda \trianglerighteq \mu$.
3. Let $\psi^\lambda$ be the character of $S^\lambda$. If $\psi^\lambda$ is a constituent of $\xi^\mu$, then by Maschke's theorem $M^\mu$ has a submodule isomorphic to $S^\lambda$, and part 2 gives $\lambda \trianglerighteq \mu$. So if $\psi^\lambda = \psi^\nu$, then $S^\nu \subseteq M^\nu$ gives $\lambda \trianglerighteq \nu$, in the same way $\nu \trianglerighteq \lambda$, and $\lambda = \nu$. Now take the partitions in decreasing lexicographic order, which lists $\nu$ before $\lambda$ whenever $\nu \triangleright \lambda$ (@sec:symr-dominance). Suppose that $\psi^\nu = \chi^\nu$ for all $\nu$ before $\lambda$. Since $S^\lambda \subseteq M^\lambda$, $\psi^\lambda$ is a constituent of $\xi^\lambda$. By @prop:symr-triangular it is $\chi^\lambda$ or a $\chi^\nu$ with $\nu \triangleright \lambda$. In the second case $\psi^\lambda = \chi^\nu = \psi^\nu$ with $\nu \ne \lambda$, which is impossible. So $\psi^\lambda = \chi^\lambda$ for all $\lambda$. The last claim follows from @thm:symr-irreducibles.
:::

So $M^\lambda = S^\lambda \oplus (S^\lambda)^\perp$, where $S^\lambda$ carries $\chi^\lambda$ and $(S^\lambda)^\perp$ carries $\xi^\lambda - \chi^\lambda$. For $\lambda = (2, 1)$, $M^{(2, 1)} = \mathbb{C}^3$ and $S^{(2, 1)}$ is the plane of coordinate sum $0$, with the line of $(1, 1, 1)$ as its complement.

## Rational matrices

::: corollary cor:ytab-rational (Rational representations) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
Every irreducible representation of $S_n$ over $\mathbb{C}$ is equivalent to a representation by matrices of rational numbers.
:::

::: proof
By @thm:ytab-irreducible, it suffices to treat $S^\lambda$. The polytabloids span $S^\lambda$, so some of them, $e_{t_1}, \dots, e_{t_d}$, form a basis. Let $A$ be the matrix whose columns are their coordinates in the basis of tabloids; it has integer entries and rank $d$. Choose $d$ rows of $A$ that form an invertible matrix $A_0$. For $\sigma \in S_n$, the vector $\sigma e_{t_k} = e_{\sigma t_k}$ has integer coordinates $b$, and $b = Ac$ for its coordinates $c$ in the basis. Then $c = A_0^{-1}b_0$, where $b_0$ keeps the chosen rows of $b$. By Cramer's rule, $c$ is rational.
:::

The proofs in this section work word for word over $\mathbb{Q}$, with the same inner product. Over a field of characteristic $p$ the inner product can vanish on $S^\lambda$, part 1 of the theorem can fail, and Chapter 11 studies such fields (@exr:ytab-submodule-field).

::: check chk:ytab-submodule
1. Let $t = 12|3$ and $s = 13|2$. Compute $\kappa_t\{s\}$ and check part 1 of @lem:ytab-submodule.
2. Use part 2 of @thm:ytab-irreducible to show that $M^{(2, 2)}$ has no submodule isomorphic to $S^{(2, 1, 1)}$.
3. Find $(S^\lambda)^\perp$ for $\lambda = (n - 1, 1)$.
:::
