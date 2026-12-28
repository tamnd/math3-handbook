---
title: Flags and the Bruhat decomposition
---

A Sylow $p$-subgroup is usually found by a counting argument. In $\mathrm{GL}_n(q)$, where $q$ is a power of $p$, we can see all of them. The geometry of the subspaces tells us how they lie in the group.

## Flags

::: definition def:pslq-flag (Flags of subspaces and the groups U, T, B) {lean="none: Mathlib has flags of partial orders, and the tie is not made yet"}
A **flag of subspaces** of $V = \mathbb{F}_q^n$ is a chain $W_1 \subset W_2 \subset \cdots \subset W_k$ of different subspaces other than $0$ and $V$. It is *complete* if $k = n - 1$. Then $\dim W_i = i$. The *standard flag* consists of the spaces $V_i = \langle e_1, \dots, e_i \rangle$ for $1 \le i \le n - 1$. We also put $V_0 = 0$ and $V_n = V$.

Let $B$ be the group of the invertible upper triangular matrices, and $T$ the group of the invertible diagonal matrices. Let $U$ be the group of the upper triangular matrices with ones on the diagonal.
:::

In A2 a [[flag]] is a complete chain, there with $0$ and $V$ included, and it is used to make one operator triangular. Here we need chains of all lengths, and we let groups act on them. For $n = 3$ a complete flag is a point together with a line through it, see @fig:pslq-flags.

::: theorem thm:pslq-flags (Flags and Sylow subgroups) {lean="none: not in Mathlib"}
Let $q$ be a power of the prime $p$.

1. $\mathrm{SL}_n(q)$ is transitive on the complete flags. The stabilizer of the standard flag in $\mathrm{GL}_n(q)$ is $B = UT$, and $|B| = q^{n(n-1)/2}(q - 1)^n$.
2. $U$ is a Sylow $p$-subgroup of $\mathrm{GL}_n(q)$ and of $\mathrm{SL}_n(q)$.
3. Each $p$-subgroup of $\mathrm{GL}_n(q)$ fixes a complete flag.
:::

::: proof
For 1, let $W_1 \subset \cdots \subset W_{n-1}$ be a complete flag. Choose $b_1 \in W_1$, then $b_2 \in W_2 \setminus W_1$, and so on, with $b_n \in V \setminus W_{n-1}$. This is a basis with $W_i = \langle b_1, \dots, b_i \rangle$. Divide $b_n$ by the determinant of the matrix with these columns. The new matrix has determinant 1 and sends $V_i$ to $W_i$ for all $i$. A matrix $g$ fixes the standard flag if and only if $ge_i \in V_i$ for all $i$, that is, if it is upper triangular. Its diagonal entries are not 0, and dividing the columns by them gives $B = UT$. The entries above the diagonal are free, and so are the $n$ nonzero entries on it.

For 2, $|U| = q^{n(n-1)/2}$, and by @thm:pslq-orders this is the largest power of $p$ in both orders.

For 3, a $p$-subgroup lies in a conjugate $gUg^{-1}$ by @thm:syl-second. This group fixes the flag with the spaces $gV_i$.
:::

The stabilizers of the other flags also have a simple form. The stabilizer of $V_i$ consists of the matrices with a block of zeros of size $(n - i) \times i$ in the lower left corner. For matrix groups in general, $B$ is called a Borel subgroup and the stabilizers of flags are called parabolic subgroups.

::: example ex:pslq-point-stabilizer (The stabilizer of a point)
In $\mathrm{GL}_3(2)$ the stabilizer of $V_1$ consists of the matrices with the first column $e_1$. The other two entries of row 1 are free, and the lower right block is any element of $\mathrm{GL}_2(2)$. So there are $4 \cdot 6 = 24$ matrices. They permute the four planes that do not contain $V_1$. These planes are the kernels of the four linear forms $f$ with $f(e_1) = 1$, and these forms span the space of all linear forms. So the action on the four planes is faithful, and the stabilizer is isomorphic to $S_4$. Its normal subgroup of order 4 consists of the matrices in which the lower right block is 1. This is the group $A_x$ of @eq:pslq-root-group for the point $x = V_1$.
:::

::: figure fig:pslq-flags {fig=a15-pslq-flags width=0.72}
The $21$ complete flags of $\mathbb{F}_2^3$. The outer circle has the 7 points and the 7 lines of the Fano plane in turn, filled and empty. Each edge joins a point to a line through it, so each edge is a flag. The marked edge is the standard flag.
:::

## The cells

How many relative positions can two flags have? The group acts on pairs of complete flags, and we may move the first one to the standard flag. So the question is about the orbits of $B$ on the flags $gV_1 \subset gV_2 \subset \cdots$, that is, about the [[double-coset|double cosets]] $BgB$. For $n = 2$ there are two of them (@prop:mck-bruhat).

For a permutation $w \in S_n$ let $w$ also denote the matrix with $we_j = e_{w(j)}$. Its ones are at the places $(w(j), j)$. Let $\ell(w)$ be the number of inversions, the pairs $i < j$ with $w(i) > w(j)$.

::: theorem thm:pslq-bruhat (Bruhat decomposition) {lean="none: not in Mathlib"}
For each $g \in \mathrm{GL}_n(q)$ there is exactly one $w \in S_n$ with $g \in BwB$. So
$$
\mathrm{GL}_n(q) = \bigsqcup_{w \in S_n} BwB , \qquad |BwB| = |B|\, q^{\ell(w)} .
$$ {#eq:pslq-bruhat}
:::

This is the **Bruhat decomposition of $\mathrm{GL}_n(q)$**, and the sets $BwB$ are called its cells.

::: proof
*Plan of the proof.* Row and column operations by elements of $U$ bring $g$ to the form $wt$ with $t \in T$. So the sets $BwB$ cover the group. Then we show that $BgB$ determines the dimensions of certain intersections, and that these numbers determine $w$. At last we compute the sizes.

*Step 1: the sets cover the group.* We may add a multiple of a row to a row above it, and a multiple of a column to a later column. These are multiplications by elements of $U$ from the left and from the right. In column 1 let $w(1)$ be the lowest row with an entry other than 0. Use this entry to clear the entries above it in column 1, and the other entries in row $w(1)$. Now go on with column 2. Its entry in row $w(1)$ is 0. Let $w(2) \ne w(1)$ be the lowest row with an entry other than 0, and clear the entries above it and the entries to the right of it. This does not change column 1, because row $w(2)$ has a 0 there. Go on in this way. In the end each row and each column has exactly one entry other than 0, at the places $(w(j), j)$. This matrix is $wt$ with $t \in T$, so $g \in UwtU \subseteq BwB$.

*Step 2: they are disjoint.* For $g \in \mathrm{GL}_n(q)$ and $0 \le i, j \le n$ let $r_{ij}(g) = \dim(V_i \cap gV_j)$. If $b, b' \in B$, then
$$
V_i \cap bgb'V_j = V_i \cap bgV_j = b(V_i \cap gV_j) ,
$$
so $r_{ij}$ is constant on $BgB$. For $g = w$ the space $wV_j$ has the basis $e_{w(1)}, \dots, e_{w(j)}$. So $r_{ij}(w)$ is the number of $k \le j$ with $w(k) \le i$. Hence $r_{ij}(w) - r_{i,j-1}(w)$ is 1 if $w(j) \le i$, and 0 otherwise. So the numbers $r_{ij}$ determine $w(j)$ for each $j$. If $w \ne w'$, then $BwB$ and $Bw'B$ are different double cosets, and different double cosets are disjoint.

*Step 3: the sizes.* By @prop:mck-double-coset-size $|BwB| = |B|^2/|B \cap wBw^{-1}|$. We have $wE_{ij}w^{-1} = E_{w(i)w(j)}$. So the elements of $wBw^{-1}$ are the invertible matrices with entries only at the places $(w(i), w(j))$ with $i \le j$. Such a matrix lies in $B$ if its entries with $w(i) > w(j)$ are 0. So we can choose $n$ nonzero entries on the diagonal, and any entry for each pair $i < j$ with $w(i) < w(j)$. The number of these pairs is $n(n-1)/2 - \ell(w)$. Therefore $|B \cap wBw^{-1}| = |B|\,q^{-\ell(w)}$.
:::

::: corollary cor:pslq-flag-count (The number of complete flags) {lean="none: not in Mathlib"}
The number of complete flags of $\mathbb{F}_q^n$ is
$$
\prod_{i=1}^{n} \frac{q^i - 1}{q - 1} = \sum_{w \in S_n} q^{\ell(w)} .
$$ {#eq:pslq-flag-count}
:::

::: proof
By @thm:pslq-flags the number is $|\mathrm{GL}_n(q)|/|B|$. The formula for $|\mathrm{GL}_n(q)|$ in @thm:pslq-orders gives the left side. The sum of the sizes in @eq:pslq-bruhat, divided by $|B|$, gives the right side.
:::

The equation holds for each prime power $q$, so for infinitely many numbers. Hence it is an identity of polynomials in $q$. For $q = 1$ it says $n! = |S_n|$. This is a first hint that $\mathrm{GL}_n(q)$ is a relative of $S_n$ with a parameter $q$.

::: example ex:pslq-six-cells (Six cells and 168 matrices)
For $q = 2$ we have $T = 1$ and $B = U$, a group of order 8. The six permutations have $0, 1, 1, 2, 2, 3$ inversions. So the cells have $8, 16, 16, 32, 32, 64$ elements, and the sum is 168. The number of flags is $1 + 2 + 2 + 4 + 4 + 8 = 21 = 1 \cdot 3 \cdot 7$. @fig:pslq-bruhat shows the cells. For a matrix, Step 1 of the proof finds its cell. For example
$$
g = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}
$$
has $w(1) = 2$. Adding row 2 to row 1 gives the first row $(0, 1, 1)$, and then we clear row 2. In column 2 the lowest entry is in row 3, so $w(2) = 3$ and $w(3) = 1$. Hence $\ell(w) = 2$, and $g$ lies in a cell with 32 elements.
:::

::: figure fig:pslq-bruhat {fig=a15-pslq-bruhat width=0.95}
The six cells of $\mathrm{GL}_3(q)$. Each element of $BwB$ is in exactly one way a product of an element of the shown form and an element of $B$. The entries 1 are the ones of $w$. A star is an arbitrary element of $\mathbb{F}_q$, and there are $\ell(w)$ stars.
:::

::: check chk:pslq-flags
1. How many complete flags has $\mathbb{F}_3^3$? How many Sylow 3-subgroups has the stabilizer of the standard flag in $\mathrm{GL}_3(3)$?
2. In which cell lies the matrix with the rows $(0, 1, 0)$, $(1, 1, 1)$, $(0, 0, 1)$ over $\mathbb{F}_2$?
3. For which $w$ is the cell $BwB$ a subgroup of $\mathrm{GL}_3(q)$?
:::
