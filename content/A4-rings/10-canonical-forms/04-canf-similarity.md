---
title: Similarity
---

A2 tested similarity with the Smith form of $xI - A$ (@thm:rcf-similarity). The module $V_A$ explains why the test works: a change of basis does not change the module, and the module determines its invariant factors.

::: theorem thm:canf-similarity (Similarity is isomorphism of modules)
Let $A$ and $B$ be $n \times n$ matrices over a field $F$. These are equivalent:

1. $A$ and $B$ are similar over $F$;
2. $V_A \cong V_B$ as $F[x]$-modules;
3. $xI - A$ and $xI - B$ are equivalent over $F[x]$ (@def:snf-equivalent);
4. $xI - A$ and $xI - B$ have the same Smith normal form;
5. $A$ and $B$ have the same invariant factors.
:::

::: proof
1 and 2. Let $\varphi: V_B \to V_A$ be a map, and let $S$ be its matrix in the standard bases, so that $\varphi(v) = Sv$. The map $\varphi$ is a homomorphism of $F[x]$-modules exactly when it is $F$-linear and $\varphi(Bv) = A\varphi(v)$ for all $v$, that is $SB = AS$. It is bijective exactly when $S$ is invertible. So an isomorphism $V_B \to V_A$ is the same as an invertible $S$ with $B = S^{-1}AS$.

2 and 5. By @thm:canf-rational, $V_A$ has the invariant factors of $A$ as its invariant factors as a module, and the same holds for $B$. By @thm:snf-uniqueness, two finitely generated torsion modules are isomorphic exactly when they have the same invariant factors.

3, 4 and 5. Equivalent matrices have the same Smith normal form, by @prop:snf-minors. Matrices with the same Smith normal form $D$ are both equivalent to $D$, so to each other. The Smith normal form of $xI - A$ is $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ with $n - s$ ones, so it is determined by the invariant factors and the size $n$.
:::

We call the invariant factors $d_1, \dots, d_s$ of $A$ its **similarity invariants**. The theorem says that they form a complete list of invariants for similarity. Two matrices are similar exactly when their lists agree, and each list $d_1 \mid \dots \mid d_s$ of monic polynomials of degree at least $1$ with $\deg d_1 + \dots + \deg d_s = n$ occurs, as the list of $C(d_1) \oplus \dots \oplus C(d_s)$. So the similarity classes of $n \times n$ matrices over $F$ correspond one to one to such lists.

The characteristic polynomial and the minimal polynomial are not enough. They are $d_1 \cdots d_s$ and $d_s$ (@sec:canf-cayley-hamilton), and different lists can share both.

::: example ex:canf-similar-pair (Same polynomials, not similar)
Let $N_1 = J_2(0) \oplus J_2(0)$ and $N_2 = J_2(0) \oplus J_1(0) \oplus J_1(0)$, of size $4$. Both have $\chi = x^4$ and $m = x^2$. The block $xI - J_2(0) = \begin{pmatrix} x & -1 \\ 0 & x \end{pmatrix}$ has the unit entry $-1$ and the determinant $x^2$, so it is equivalent to $\operatorname{diag}(1, x^2)$. So the Smith normal forms are
$$ xI - N_1 \approx \operatorname{diag}(1, 1, x^2, x^2), \qquad xI - N_2 \approx \operatorname{diag}(1, x, x, x^2) . $$
The invariant factors $x^2, x^2$ and $x, x, x^2$ differ, so $N_1$ and $N_2$ are not similar. The ranks show it too: $N_1$ has rank $2$ and $N_2$ has rank $1$. @fig:canf-similar-pair draws the two matrices.
:::

::: figure fig:canf-similar-pair {fig=a4-canf-similar-pair width=0.9}
The matrices $N_1$ and $N_2$ of @ex:canf-similar-pair, with the same characteristic polynomial $x^4$ and the same minimal polynomial $x^2$. Left: $N_1$ and the Smith normal form of $xI - N_1$. Right: $N_2$ and the Smith normal form of $xI - N_2$. The diagonals differ, so the matrices are not similar.
:::

A matrix over $F$ is also a matrix over each larger field $E$. Similarity over $E$ allows more matrices $S$, so it could join classes that are distinct over $F$. It does not.

::: proposition prop:canf-field-extension (Similarity does not depend on the field)
Let $F \subseteq E$ be fields, and let $A$ and $B$ be $n \times n$ matrices over $F$.

1. The Smith normal form of $xI - A$ over $E[x]$ is its Smith normal form over $F[x]$. So $A$ has the same invariant factors over $F$ and over $E$.
2. $A$ and $B$ are similar over $E$ exactly when they are similar over $F$.
:::

::: proof
1. Let $D = P(xI - A)Q$ be the Smith normal form over $F[x]$, with $P$ and $Q$ invertible over $F[x]$. The inverses of $P$ and $Q$ have entries in $F[x] \subseteq E[x]$, so $P$ and $Q$ are invertible over $E[x]$ as well. The diagonal entries of $D$ are monic, and each divides the next in $F[x]$, so also in $E[x]$. So $D$ is a Smith normal form of $xI - A$ over $E[x]$. By @prop:snf-minors it is the only one with monic entries.

2. If $A$ and $B$ are similar over $F$, they are similar over $E$ with the same $S$. Conversely, if they are similar over $E$, then by @thm:canf-similarity over $E$ they have the same invariant factors over $E$. By part 1 these are their invariant factors over $F$, and @thm:canf-similarity over $F$ makes them similar over $F$.
:::

This is @thm:rcf-field-independent of A2. The proof gives no matrix $S$ over $F$. It shows that one exists, since both matrices are similar to the same rational form over $F$, and the rational form comes from a computation over $F$.

::: example ex:canf-field-extension (Two real matrices)
Let
$$ A = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & -2 \\ 1 & 2 \end{pmatrix} = C(x^2 - 2x + 2) . $$
Both have the trace $2$ and the determinant $2$, so $\chi_A = \chi_B = x^2 - 2x + 2$. This polynomial has the roots $1 \pm i$, so it is irreducible over $\mathbb{R}$. A $2 \times 2$ matrix with an irreducible characteristic polynomial $\chi$ has the single invariant factor $\chi$, since $d_1 \mid d_2$ and $d_1 d_2 = \chi$ would force $d_1 = 1$. So $A$ and $B$ are similar over $\mathbb{R}$, and in fact over $\mathbb{Q}$. Over $\mathbb{C}$ both are similar to $\operatorname{diag}(1 + i, 1 - i)$. @sec:canf-jordan returns to this pair.
:::

::: check chk:canf-similarity
1. Are $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ and $\begin{pmatrix} 2 & 0 \\ 1 & 2 \end{pmatrix}$ similar over $\mathbb{Q}$? Use the invariant factors.
2. Give the similarity invariants of $\operatorname{diag}(1, 2, 2)$.
3. Two $3 \times 3$ matrices have the same characteristic polynomial and the same minimal polynomial. Must they be similar?
:::
