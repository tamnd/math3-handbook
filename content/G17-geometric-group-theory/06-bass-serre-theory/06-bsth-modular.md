---
title: "The group SL(2, Z)"
---

The matrices in $SL(2, \mathbb{Z})$ move bases of $\mathbb{Z}^2$ to bases. From the bases we make a tree, and it shows that the group is an amalgam of two finite groups.

## The tree of bases

We look at vectors of $\mathbb{Z}^2$ up to sign and write $\pm v$. A *basis pair* is a set $\{ \pm v, \pm w \}$ such that $v, w$ is a basis of $\mathbb{Z}^2$. A *basis triple* is a set $\{ \pm u, \pm v, \pm w \}$ in which each two vectors form a basis. Let $T$ be the graph whose vertices are the basis pairs and the basis triples. An edge goes from each pair to each triple that contains it.

Let $v, w$ be a basis. A vector $xv + yw$ forms a basis with $v$ exactly if $y = \pm 1$, and with $w$ exactly if $x = \pm 1$. So the pair $\{ \pm v, \pm w \}$ lies in exactly two triples, and the third vector is $\pm(v + w)$ or $\pm(v - w)$. A triple contains three pairs. So $T$ has the valences $2$ and $3$ (@fig:bsth-modular).

::: figure fig:bsth-modular {fig=g17-bsth-modular width=0.95}
The tree of the bases of $\mathbb{Z}^2$. A dot is a basis triple, and a square on an edge is a basis pair. Each region belongs to one vector, and $p, q$ stands for $\pm(p, q)$. The three regions around a dot are the triple, and the two regions beside a square are the pair.
:::

::: theorem thm:bsth-sl2 (SL(2, Z) as an amalgam) {lean="none: Mathlib has the generators S and T and no amalgam; the statement is new"}
$T$ is a tree. The group $SL(2, \mathbb{Z})$ acts on it without inversions, and the quotient graph is one edge. With
$$ S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \qquad U = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix} , $$
of orders $4$ and $6$ and with $S^2 = U^3 = -I$, we have $SL(2, \mathbb{Z}) = \langle S \rangle *_{\langle -I \rangle} \langle U \rangle \cong \mathbb{Z}/4 *_{\mathbb{Z}/2} \mathbb{Z}/6$.
:::

::: proof
*Connected.* We show that each pair $\{ \pm v, \pm w \}$ is joined to the pair of the unit vectors $e_1, e_2$. We use induction on $|v|^2 + |w|^2$. Let $|v| \geq |w|$, and choose the signs such that $k = v \cdot w \geq 0$. Since $v, w$ is a basis, $|v|^2|w|^2 = \det(v, w)^2 + (v \cdot w)^2 = 1 + k^2$. If $k = 0$, then both vectors have length $1$, and the pair is $\{ \pm e_1, \pm e_2 \}$. If $k \geq 1$, then $|w|^4 \leq 1 + k^2 < (k + 1)^2$, so $|w|^2 \leq k$. Thus $|v - w|^2 = |v|^2 - 2k + |w|^2 < |v|^2$. The pairs $\{ \pm v, \pm w \}$ and $\{ \pm(v - w), \pm w \}$ lie in one triple, and the second pair has a smaller sum.

*No circuit.* Suppose that a closed path of positive length has distinct edges. It passes through a pair, and we can start it there. Let $\{ \pm v, \pm w \}$ be this pair, and choose the signs such that the first triple contains $v + w$. We claim that all later pairs have the form $\{ \pm x, \pm y \}$, where $x$ and $y$ are combinations of $v$ and $w$ with coefficients $\geq 0$, and that the sum of the coefficients grows. If the path leaves the pair $\{ \pm x, \pm y \}$ to the triple with $x + y$, then the next pair is $\{ \pm x, \pm(x + y) \}$ or $\{ \pm y, \pm(x + y) \}$, and the sum has grown. The other triple at the pair $\{ \pm x, \pm(x + y) \}$ contains $2x + y$, the sum of the two vectors. So the situation repeats itself. The path never returns to the first pair.

*The action.* A matrix moves pairs to pairs and triples to triples, so there are no inversions. Let $v, w$ be a basis. After a change of the sign of $w$, if necessary, the matrix with the columns $v, w$ has determinant $1$, and it moves the pair of $e_1, e_2$ to the pair of $v, w$. The stabilizer of this first pair consists of $\pm I$ and $\pm S$, the powers of $S$. Since $Se_1 = e_2$ and $Se_2 = -e_1$, the matrix $S$ exchanges the two triples at this pair. So there is one orbit of edges, and the quotient graph is an edge.

*The triple.* Let $\Delta = \{ \pm e_1, \pm e_2, \pm(e_1 - e_2) \}$. We have $Ue_1 = e_2$, $Ue_2 = e_2 - e_1$ and $U(e_2 - e_1) = -e_1$. So $U$ permutes the three members of $\Delta$ in a circle, and $U^3 = -I$. Suppose that a matrix of the stabilizer of $\Delta$ keeps $\pm(e_1 - e_2)$ and exchanges $\pm e_1$ and $\pm e_2$. It maps $e_1$ to $\varepsilon e_2$ and $e_2$ to $\delta e_1$, and the determinant $-\varepsilon\delta = 1$ gives $\delta = -\varepsilon$. So $e_1 - e_2$ goes to $\varepsilon(e_1 + e_2)$, a contradiction. After multiplication by powers of $U$ this excludes all exchanges of two members. A matrix that keeps each member is $\pm I$. So the stabilizer has order $6$ and is $\langle U \rangle$. The edge between the pair and $\Delta$ has the stabilizer $\langle S \rangle \cap \langle U \rangle = \{ \pm I \}$. Now apply @thm:bsth-structure.
:::

We divide by $\pm I$ and get $PSL(2, \mathbb{Z}) \cong \mathbb{Z}/2 * \mathbb{Z}/3$. This proves the claim of @ex:svk-modular.

::: example ex:bsth-matrix (A matrix as a word)
Let $R = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $L = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$. Then $R = S^{-1}U = -SU$ and $L = SU^{-1} = -SU^2$. The Euclidean algorithm writes a matrix with entries $\geq 0$ as a product of $R$ and $L$: subtract the smaller row from the larger one. For example,
$$ \begin{pmatrix} 7 & 5 \\ 4 & 3 \end{pmatrix} = RLR^2L = - \, SU \cdot SU^2 \cdot SU \cdot SU \cdot SU^2 . $$
This is the normal form of @thm:bsth-amalgam-normal, with $C = \{ \pm I \}$ and the representatives $1, S$ and $1, U, U^2$.
:::

## Free subgroups of finite index

::: definition def:bsth-virtually-free (Virtually free group)
A **virtually free group** is a group with a free subgroup of finite index.
:::

::: corollary cor:bsth-sl2-free (Subgroups without torsion) {lean="none: no Mathlib theorem on these subgroups"}
Each torsion-free subgroup $H$ of $SL(2, \mathbb{Z})$ is free. If its index $n$ is finite, then $n$ is divisible by $12$, and the rank of $H$ is $1 + \frac{n}{12}$. The commutator subgroup has index $12$. It is free with the basis
$$ [S, U] = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad [S, U^2] = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} . $$
:::

::: proof
The stabilizers in $T$ are finite, so $H$ acts freely, and @thm:bsth-free applies. Let $n$ be finite. The groups $\langle S \rangle$, $\langle U \rangle$ and $\langle -I \rangle$ act from the right on the $n$ cosets $Hg$. They act freely, since $H$ is torsion-free. So the quotient graph $H \backslash T$ has $\frac{n}{4}$ pairs, $\frac{n}{6}$ triples and $\frac{n}{2}$ edges. So $12$ divides $n$, and by @eq:bsth-rank the rank is $\frac{n}{2} - \frac{n}{4} - \frac{n}{6} + 1$.

By @thm:bsth-sl2 there is a homomorphism to $\mathbb{Z}/12$ with $S \mapsto 3$ and $U \mapsto 2$, since $4 \cdot 3 = 6 \cdot 2 = 0$ and $2 \cdot 3 = 3 \cdot 2$. It is surjective, and it is injective on $\langle S \rangle$ and on $\langle U \rangle$. So its kernel $K$ meets no conjugate of these groups in an element $\neq 1$. By @prop:bsth-finite, $K$ is torsion-free. It has index $12$, so its rank is $2$.

Let $x = [S, U]$ and $y = [S, U^2]$. Since $S^2$ and $U^3$ are central, we compute $SxS^{-1} = x^{-1}$, $SyS^{-1} = y^{-1}$, $UxU^{-1} = x^{-1}y$ and $UyU^{-1} = x^{-1}$. So $\langle x, y \rangle$ is normal. In the quotient $S$ and $U$ commute and $S^2 = U^3$, so its order is at most $12$. Since $\langle x, y \rangle \leq K$, both groups are equal to the commutator subgroup. Two elements that generate $F_2$ are a basis (@thm:wmet-malcev).
:::

So $SL(2, \mathbb{Z})$ is virtually free, and it is quasi-isometric to $F_2$.

::: check chk:bsth-modular
1. Which two triples contain the pair $\{ \pm(1, 0), \pm(2, 1) \}$?
2. Why has $SL(2, \mathbb{Z})$ no subgroup of index $6$ that is free?
3. Write $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ as a word in $S$ and $U$.
:::
