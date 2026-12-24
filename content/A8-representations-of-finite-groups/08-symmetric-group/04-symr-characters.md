---
title: The irreducible characters
---

Write $\varepsilon = \operatorname{sgn}$ for the sign character of $S_n$. For a partition $\mu$, the product formula @prop:indr-push-pull with $\psi = 1$ and $\varphi = \varepsilon$ gives
$$ \varepsilon\xi^\mu = \varepsilon \cdot \operatorname{Ind}_{S_\mu}^{S_n} 1 = \operatorname{Ind}_{S_\mu}^{S_n}(\operatorname{Res}_{S_\mu}\varepsilon) . $$
So $\varepsilon\xi^\mu$ is induced from the sign character of $S_\mu$. This section compares $\xi^\lambda$ with $\varepsilon\xi^{\mu'}$ by the Mackey formula, and the answer names every irreducible character of $S_n$.

## Double cosets of Young subgroups

Let $\lambda$ have the blocks $R_1, \dots, R_k$ and let $\nu$ have the blocks $B_1, \dots, B_l$, as in @sec:symr-young-modules. For $s \in S_n$, let $A(s)$ be the $k \times l$ matrix with the entries
$$ A(s)_{ij} = |s(R_i) \cap B_j| . $$
Row $i$ of $A(s)$ has the sum $|s(R_i)| = \lambda_i$, and column $j$ has the sum $|B_j| = \nu_j$.

::: lemma lem:symr-double-cosets (Double cosets of Young subgroups) {lean="none: the statement is a combinatorial fact about partitions and fillings, whose proof is long and left to a later pass"}
Let $\lambda$ and $\nu$ be partitions of $n$.

1. The rule $S_\nu s S_\lambda \mapsto A(s)$ is a bijection from $S_\nu \backslash S_n / S_\lambda$ onto the set of the matrices of nonnegative integers with the row sums $\lambda_1, \dots, \lambda_k$ and the column sums $\nu_1, \dots, \nu_l$.
2. The group $S_\nu \cap sS_\lambda s^{-1}$ consists of the permutations that map each set $s(R_i) \cap B_j$ onto itself. Its order is $\prod_{i, j} A(s)_{ij}!$.
:::

::: proof
1. Let $x \in S_\nu$ and $h \in S_\lambda$. Then $(xsh)(R_i) = x(s(R_i))$, and $x$ maps $B_j$ onto itself, so $|xs(R_i) \cap B_j| = |s(R_i) \cap B_j|$. So the rule is well defined. Let $A(s) = A(t)$. For each $j$, the sets $s(R_i) \cap B_j$ and the sets $t(R_i) \cap B_j$, for $i = 1, \dots, k$, cut $B_j$ into pieces of the same sizes. So there is $x \in S_\nu$ that maps $s(R_i) \cap B_j$ onto $t(R_i) \cap B_j$ for all $i$ and $j$. Then $xs(R_i) = t(R_i)$ for all $i$, so $h = t^{-1}xs$ lies in $S_\lambda$, and $t = xsh^{-1}$ lies in $S_\nu sS_\lambda$. So the rule is injective. For a matrix $A$ with the given sums, cut each $B_j$ into pieces $P_{ij}$ with $|P_{ij}| = A_{ij}$, and put $Q_i = \bigcup_j P_{ij}$. Then $|Q_i| = \lambda_i$, so there is $s$ with $s(R_i) = Q_i$, and $A(s) = A$.
2. The group $sS_\lambda s^{-1}$ is the stabilizer of all the sets $s(R_i)$. A permutation fixes all the $s(R_i)$ and all the $B_j$ as sets exactly when it fixes all their intersections as sets. The permutations of each intersection can be chosen freely, which gives the order.
:::

## The common constituent

::: theorem thm:symr-unique-common (One common constituent) {lean="none: the proof needs the inner products of the Young permutation characters and the construction of the characters chi^lambda, which is long and left to a later pass"}
Let $\lambda$ and $\mu$ be partitions of $n$.

1. $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle$ is the number of matrices with entries $0$ and $1$, the row sums $\lambda_1, \lambda_2, \dots$ and the column sums $\mu'_1, \mu'_2, \dots$.
2. If $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle \ne 0$, then $\mu \trianglerighteq \lambda$.
3. $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = 1$. So $\xi^\lambda$ and $\varepsilon\xi^{\lambda'}$ have exactly one irreducible constituent in common, and it occurs once in each.
:::

::: proof
1. Put $H = S_\lambda$ and $K = S_{\mu'}$, and let $S$ be a set of representatives of $K \backslash S_n / H$. By @cor:mck-intertwining with $\psi = 1$ and $\varphi = \operatorname{Res}_K\varepsilon$,
$$ \langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle = \sum_{s \in S}\langle 1, \varepsilon \rangle_{K_s}, \qquad K_s = K \cap sHs^{-1} . $$
By @lem:symr-double-cosets with $\nu = \mu'$, $K_s$ permutes each set $s(R_i) \cap B_j$ in all ways. If one of these sets has two elements, $K_s$ contains a transposition, so $\varepsilon$ is not trivial on $K_s$, and $\langle 1, \varepsilon \rangle_{K_s} = 0$ by @thm:chor-orthogonality. Otherwise $K_s = 1$ and the term is $1$. So the sum counts the double cosets with $A(s)$ a matrix of $0$s and $1$s. By part 1 of the lemma, this is the number of such matrices.
2. By part 1 there is a matrix $A$ of $0$s and $1$s with these row and column sums. Take $s$ with $A(s) = A$. Let $t$ be the filling of $\lambda$ with the numbers of $s(R_i)$ in row $i$. Column $j$ of $\mu$ has $\mu'_j = |B_j|$ boxes, so there is a filling $u$ of $\mu$ with the numbers of $B_j$ in column $j$. Since $A$ has entries $0$ and $1$, two numbers in a row of $t$ never lie in a column of $u$. By @lem:symr-row-column, $\mu \trianglerighteq \lambda$.
3. Let $\mu = \lambda$. The diagram gives one such matrix: $A_{ij} = 1$ when $j \le \lambda_i$, and $0$ otherwise. Conversely, for any such matrix, part 2 of @lem:symr-row-column applies to the fillings $t$ and $u$ above. So row $i$ of $t$ meets exactly the columns $1, \dots, \lambda_i$ of $u$, and $A$ is the diagram. So the number is $1$. Now write $\xi^\lambda = \sum_\chi m_\chi\chi$ and $\varepsilon\xi^{\lambda'} = \sum_\chi n_\chi\chi$, with the sums over $\operatorname{Irr}(S_n)$. Then $\sum_\chi m_\chi n_\chi = 1$ with all $m_\chi, n_\chi \ge 0$ integers. So exactly one $\chi$ has $m_\chi n_\chi \ne 0$, and for it $m_\chi = n_\chi = 1$.
:::

We write $\chi^\lambda$ for the common constituent of $\xi^\lambda$ and $\varepsilon\xi^{\lambda'}$. For $\lambda = (2, 2)$ we have $\lambda' = (2, 2)$ and $\xi^{(2, 2)} = 1 + \chi_3 + \chi_2$ from @sec:symr-young-modules. The sign twist is $\operatorname{sgn} + \chi_3' + \chi_2$, so $\chi^{(2, 2)} = \chi_2$.

::: theorem thm:symr-irreducibles (The irreducible characters of $S_n$) {lean="none: the proof needs the inner products of the Young permutation characters and the construction of the characters chi^lambda, which is long and left to a later pass"}
The characters $\chi^\lambda$, for the partitions $\lambda$ of $n$, are distinct, and they are all the irreducible characters of $S_n$.
:::

::: proof
Let $\chi^\lambda = \chi^\mu$. This character is a constituent of $\xi^\lambda$ and of $\varepsilon\xi^{\mu'}$, so $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle \ge 1$. By @thm:symr-unique-common, $\mu \trianglerighteq \lambda$. In the same way $\lambda \trianglerighteq \mu$, so $\lambda = \mu$. So we have $p(n)$ distinct irreducible characters. By @prop:symr-class-count there are no others.
:::

## Conjugate partitions

Conjugation of partitions matches the sign twist of characters (@fig:symr-conjugate).

::: proposition prop:symr-conjugate (Trivial, sign and standard characters, and conjugation) {lean="none: the proof needs the inner products of the Young permutation characters and the construction of the characters chi^lambda, which is long and left to a later pass"}
Let $n \ge 2$, and let $\pi$ be the permutation character of $S_n$ on $\{1, \dots, n\}$.

1. $\chi^{(n)} = 1$ and $\chi^{(1^n)} = \varepsilon$.
2. $\chi^{(n - 1, 1)} = \pi - 1$, the character of the standard representation (@prop:rgal-sign-standard).
3. $\chi^{\lambda'} = \varepsilon\chi^\lambda$ for every partition $\lambda$ of $n$.
:::

::: figure fig:symr-conjugate {fig=a8-symr-conjugate width=0.95}
The diagram of $\lambda = (4, 2, 1)$ and its reflection in the diagonal, the diagram of $\lambda' = (3, 2, 1, 1)$. The reflection swaps rows and columns, and on characters it multiplies by the sign: $\chi^{\lambda'} = \varepsilon\chi^\lambda$. The boxes on the diagonal stay in place.
:::

::: proof
1. Since $S_{(n)} = S_n$, $\xi^{(n)} = 1$, and its only constituent is $1$. The character $\chi^{(1^n)}$ is a constituent of $\varepsilon\xi^{(1^n)'} = \varepsilon\xi^{(n)} = \varepsilon$, so it is $\varepsilon$.
2. By @sec:symr-young-modules, $\xi^{(n - 1, 1)} = \pi$. The action of $S_n$ on $n$ points is doubly transitive, so $\pi = 1 + (\pi - 1)$ with $\pi - 1$ irreducible (@thm:indr-doubly-transitive). The constituent $\chi^{(n - 1, 1)}$ of $\pi$ differs from $\chi^{(n)} = 1$ by @thm:symr-irreducibles, so it is $\pi - 1$.
3. Since $\varepsilon^2 = 1$ and $|\varepsilon| = 1$, multiplication by $\varepsilon$ keeps inner products. It maps irreducible characters to irreducible characters. The character $\chi^{\lambda'}$ is a common constituent of $\xi^{\lambda'}$ and $\varepsilon\xi^{\lambda''} = \varepsilon\xi^\lambda$. So $\varepsilon\chi^{\lambda'}$ is a common constituent of $\varepsilon\xi^{\lambda'}$ and $\xi^\lambda$. By @thm:symr-unique-common it is $\chi^\lambda$, and $\chi^{\lambda'} = \varepsilon\chi^\lambda$.
:::

This proves the names of @sec:symr-opening. For $S_4$, $\chi^{(3, 1)} = \pi - 1 = \chi_3$ and $\chi^{(2, 1, 1)} = \varepsilon\chi_3 = \chi_3'$, and $\chi^{(2, 2)} = \chi_2$ is left. For $S_3$, $\chi^{(2, 1)} = \pi - 1 = 2, 0, -1$. When $\lambda = \lambda'$, part 3 says $\varepsilon\chi^\lambda = \chi^\lambda$, so $\chi^\lambda$ vanishes at the odd permutations. The character $\chi_2 = \chi^{(2, 2)}$ shows this.

::: check chk:symr-characters
1. Use @thm:symr-unique-common to compute $\langle \xi^{(3, 1)}, \varepsilon\xi^{(2, 1, 1)} \rangle$ and $\langle \xi^{(2, 2)}, \varepsilon\xi^{(3, 1)} \rangle$ for $S_4$.
2. Which $\chi^\lambda$ of $S_5$ vanish at all odd permutations?
3. Show that $\chi^{(2, 1^{n - 2})} = \varepsilon(\pi - 1)$.
:::
