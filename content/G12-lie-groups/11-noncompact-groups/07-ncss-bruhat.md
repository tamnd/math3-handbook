---
title: Parabolic subgroups and the Bruhat decomposition
---

We simplify a matrix by operations that add a row to a higher row and a column to a later column. A permutation is left over. This section finds out what it means.

Let $M = Z_K(\mathfrak{a})$ and $B = MAN$. For $SL(n, \mathbb{R})$ the group $M$ consists of the diagonal matrices with entries $\pm1$, and $B$ is the group of all upper triangular matrices of determinant $1$.

::: definition def:ncss-parabolic (Standard parabolic subgroups) {lean="none: the definition uses a base of the restricted root system, which this library has not defined yet"}
Let $I$ be a subset of the base $\{\alpha_1, \dots, \alpha_r\}$, and let $\Phi_I$ be the set of the restricted roots in the span of $I$. Let
$$ \mathfrak{q}_I = \mathfrak{g}_0 \oplus \bigoplus_{\alpha \in \Phi^+ \cup \Phi_I} \mathfrak{g}_\alpha , \qquad P_I = \{ g \in G : \operatorname{Ad}(g)\mathfrak{q}_I = \mathfrak{q}_I \} . $$ {#eq:ncss-parabolic}
The groups $P_I$ are the **standard real parabolic subgroups** of $G$, or in short the standard parabolic subgroups.
:::

::: proposition prop:ncss-parabolic (The smallest and the largest) {lean="none: the statement uses standard parabolic subgroups, which this library has not defined yet"}
$P_I$ is a closed subgroup with the Lie algebra $\mathfrak{q}_I$. For the empty set it is $B = MAN$, and for the whole base it is $G$.
:::

::: proof
The Lie algebra of $P_I$ is $\{X : [X, \mathfrak{q}_I] \subseteq \mathfrak{q}_I\}$. It contains the subalgebra $\mathfrak{q}_I$. It is kept by $\operatorname{ad}\mathfrak{a}$, so if it is larger, it contains some $E \ne 0$ in a space $\mathfrak{g}_\beta$ that is not in $\mathfrak{q}_I$. For $H \in \mathfrak{a}$ with $\beta(H) = 1$ we get $[E, H] = -E \notin \mathfrak{q}_I$, a contradiction. If $I$ is the whole base, then $\mathfrak{q}_I = \mathfrak{g}$.

Let $I$ be empty. The groups $M$, $A$ and $N$ lie in $P_I$, by @lem:ncss-root-spaces. Let $g = kan \in P_I$. Then $k \in P_I$. Since $\operatorname{Ad}(k)$ commutes with $\theta$, it keeps $\mathfrak{q}_I \cap \theta\mathfrak{q}_I = \mathfrak{g}_0$ and $\mathfrak{g}_0 \cap \mathfrak{p} = \mathfrak{a}$. So $k \in N_K(\mathfrak{a})$, and it permutes the roots in $\Phi^+$. Hence it keeps the chamber $\mathfrak{a}^+$. By @thm:ncss-restricted-system it acts on $\mathfrak{a}$ by an element of $W$, and the only such element that keeps $\mathfrak{a}^+$ is $1$. So $k \in M$.
:::

For $SL(n, \mathbb{R})$ the set $I$ says which of the neighbors $t_i, t_{i + 1}$ belong to one block. Then $P_I$ is the group of the block upper triangular matrices for these blocks. There are $2^{n - 1}$ of them.

## Double cosets {#sec:ncss-double-cosets}

Let $\mathbb{F}$ be $\mathbb{R}$ or $\mathbb{C}$, let $G = SL(n, \mathbb{F})$, and let $B$ be the group of all upper triangular matrices in $G$. For a permutation $w$ of $1, \dots, n$ choose a matrix $\dot w \in G$ with $\dot we_j = \pm e_{w(j)}$. The set $BwB = B\dot wB$ does not depend on the signs. An *inversion* of $w$ is a pair $i < j$ with $w(i) > w(j)$, and $\ell(w)$ is the number of the inversions. For a matrix $g$ let $r_{ij}(g)$ be the rank of its corner on the *lower left*, with the rows $i, \dots, n$ and the columns $1, \dots, j$. It is $0$ for $i = n + 1$ and for $j = 0$.

::: theorem thm:ncss-bruhat (Bruhat decomposition of $SL(n)$) {lean="none: the proof is long and is left to a later pass"}
1. $SL(n, \mathbb{F})$ is the disjoint union of the sets $BwB$ over the $n!$ permutations $w$.
2. A matrix $g$ lies in $BwB$ exactly for the $w$ with $w(j) = i$ if and only if
$$ r_{ij}(g) - r_{i + 1, j}(g) - r_{i, j - 1}(g) + r_{i + 1, j - 1}(g) = 1 . $$ {#eq:ncss-corners}
3. Each $g \in BwB$ is $u\dot wb$ for exactly one $b \in B$ and one $u$ in the group $N_w$ of the unipotent upper triangular matrices whose entry $u_{ik}$ with $i < k$ is $0$ unless $w^{-1}(i) > w^{-1}(k)$. The entries that may be nonzero are $\ell(w)$ in number.
:::

This is the **Bruhat decomposition of a real group**, here of $SL(n, \mathbb{F})$ as a real Lie group.

::: proof
*Existence.* The product $gb$ with $b \in B$ comes from $g$ if we scale columns and add multiples of a column to later ones. Let $w(1)$ be the row of the lowest nonzero entry of the first column. Scale it to the entry $\pm1$ of $\dot w$, and subtract multiples of the first column from the later ones until the rest of the row $w(1)$ is $0$. Go on with the second column. Its lowest nonzero entry is in another row $w(2)$. The second column has a $0$ in the row $w(1)$, so the zeros there stay. After $n$ steps the row $w(j)$ has the entry of $\dot w$ in the column $j$ and zeros to its right. In the column $j$ all entries below the row $w(j)$ are $0$. So the result is $u\dot w$, where $u$ has ones on the diagonal. The entry $u_{ik}$ with $k = w(j)$ is, up to the sign, the entry in the row $i$ and the column $j$. It is $0$ unless $i \le k$ and $j \le w^{-1}(i)$. So $u \in N_w$. The scalings have the product $1$, since $\det u\dot w = 1$. Hence $g \in N_w\dot wB$.

*The sets are disjoint.* Multiplication from the left by an element of $B$ adds to a row multiples of lower rows and scales it. Multiplication from the right does the same with columns and earlier columns. So both keep the numbers $r_{ij}$. For $\dot w$ the number $r_{ij}$ counts the $l \le j$ with $w(l) \ge i$. So the left side of @eq:ncss-corners is $1$ if $w(j) = i$, and $0$ if not. Hence $g$ determines $w$.

*Uniqueness.* We have $\dot wE_{jl}\dot w^{-1} = \pm E_{w(j)w(l)}$. So $N_w = N \cap \dot wN^-\dot w^{-1}$, where $N^-$ is the group of the unipotent lower triangular matrices. In particular $N_w$ is a group. Let $u\dot wb = u'\dot wb'$. Then $\dot w^{-1}(u'^{-1}u)\dot w = b'b^{-1}$ lies in $N^- \cap B = \{1\}$. The entries $u_{ik}$ that may be nonzero belong to the pairs $i < k$ with $w^{-1}(i) > w^{-1}(k)$, and these are as many as the inversions of $w$.
:::

The set $G/B$ is the *flag manifold*. The coset $gB$ corresponds to the flag $V_1 \subset V_2 \subset \dots \subset \mathbb{F}^n$ in which $V_j$ is the span of the first $j$ columns of $g$. By part 3 it is the disjoint union of $n!$ *cells* $BwB/B$. The cell of $w$ is the image of an injective polynomial map $\mathbb{F}^{\ell(w)} \to G/B$, so it has the dimension $\ell(w)$ over $\mathbb{F}$.

::: example ex:ncss-flags (Flags in $\mathbb{R}^3$)
A flag is a point $p$ of the projective plane with a line $L$ through it. Let $(p_0, L_0)$ be the flag of $e_1, e_2, e_3$. The six cells have the dimensions $0, 1, 1, 2, 2, 3$ (@fig:ncss-bruhat). We write $w$ as $w(1)w(2)w(3)$.

| $w$ | dimension | position of the flag $(p, L)$ |
| --- | --- | --- |
| $123$ | $0$ | $p = p_0$ and $L = L_0$ |
| $213$ | $1$ | $p \ne p_0$ and $L = L_0$ |
| $132$ | $1$ | $p = p_0$ and $L \ne L_0$ |
| $231$ | $2$ | $p \in L_0$, $p \ne p_0$ and $L \ne L_0$ |
| $312$ | $2$ | $p \notin L_0$ and $p_0 \in L$ |
| $321$ | $3$ | $p \notin L_0$ and $p_0 \notin L$ |
:::

::: figure fig:ncss-bruhat {fig=g12-ncss-bruhat width=1.0}
The six cells of the flags in $\mathbb{R}^3$. The black point and line are $p_0$ and $L_0$. The colored point and line are a flag of the cell.
:::

The largest cell belongs to the $w$ that reverses the order. It is open and dense, and it consists of the $g$ whose corners on the lower left all have the largest rank (@exr:ncss-big-cell).

For a general $G$ the same theorem holds with the Weyl group of the restricted roots: $G$ is the disjoint union of the sets $B\dot wB$ with $w \in W$, where $\dot w \in N_K(\mathfrak{a})$ acts as $w$. The cell of $w$ has the dimension $\sum m_\alpha$ over the $\alpha \in \Phi^+$ with $w^{-1}\alpha \notin \Phi^+$. We state this without proof [@bruhat1956; @knapp2023].

::: check chk:ncss-bruhat
1. For $n = 2$ describe the two sets $BwB$ by an entry of the matrix.
2. Which $P_I$ of $SL(3, \mathbb{R})$ fixes the point $p_0$, and which one the line $L_0$?
3. Compute the corner ranks of $\begin{pmatrix} 1 & 2 & 0 \\ 1 & 2 & -1 \\ 0 & 1 & 1 \end{pmatrix}$ and its $w$.
:::
