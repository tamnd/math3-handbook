---
title: The Weyl group
---

Conjugation by an element $g$ of $G$ takes a torus $T$ to the torus $gTg^{-1}$. For some $g$ this is $T$ again. These $g$ form the [[normalizer|normalizer]] $N(T) = \{ g \in G : gTg^{-1} = T \}$. The elements of $T$ are in $N(T)$, and conjugation by them does nothing on $T$. The rest is a finite group, and it holds the symmetries of $T$ that $G$ can see.

::: definition def:mtor-weyl-group (Weyl group)
Let $T$ be a maximal torus of a compact Lie group $G$. The **Weyl group of a maximal torus** $T$ is the quotient $W = N(T)/T$.
:::

::: lean def:mtor-weyl-group
:::

Let $w = nT \in W$. As $T$ is abelian, $ntn^{-1}$ depends only on $w$ and not on the choice of $n$. So $W$ acts on $T$ by $wt = ntn^{-1}$, on $\mathfrak{t}$ and $i\mathfrak{t}$ by $wH = \operatorname{Ad}(n)H$, and on the weights by $(w\lambda)(H) = \lambda(w^{-1}H)$. These actions fit together:
$$ w\exp H = \exp(wH) , \qquad wX_*(T) = X_*(T) , \qquad wX^*(T) = X^*(T) , \qquad e^{w\lambda}(wt) = e^\lambda(t) . $$ {#eq:mtor-weyl-action}

::: proposition prop:mtor-weyl-finite (The Weyl group is finite) {lean="none: the proof needs the closed subgroup theorem, which this library has not stated yet"}
Let $T$ be a maximal torus of a compact Lie group $G$. Then the Lie algebra of $N(T)$ is $\mathfrak{t}$, and $W$ is a finite group.
:::

::: proof
By @cor:gsub-centralizer the group $N(T)$ is closed, and its Lie algebra consists of the $X \in \mathfrak{g}$ with $[X, \mathfrak{t}] \subseteq \mathfrak{t}$. Let $X$ be such an element. By @thm:lhaa-averaging there is a scalar product on $\mathfrak{g}$ that $\operatorname{Ad}(G)$ keeps, and it satisfies @eq:lhaa-invariant. For $H, H' \in \mathfrak{t}$
$$ \langle [X, H], H' \rangle = -\langle [H, X], H' \rangle = \langle X, [H, H'] \rangle = 0 . $$
We can take $H' = [X, H]$, which is in $\mathfrak{t}$. So $[X, H] = 0$ for all $H \in \mathfrak{t}$, and $\mathfrak{t} + \mathbb{R}X$ is an abelian subalgebra. By @prop:mtor-maximal $\mathfrak{t}$ is maximal abelian, so $X \in \mathfrak{t}$.

Hence $T$ is a connected subgroup of $N(T)$ of the same dimension, so $T$ is open in $N(T)$. Its cosets are open, disjoint, and cover the compact group $N(T)$. So they are finitely many.
:::

There is a second reason. By @eq:mtor-weyl-action each $w$ keeps the lattice $X_*(T)$. In a basis of the lattice it is a matrix with integer entries, and such a matrix cannot change a little. So a connected group cannot move the elements of a torus by automorphisms.

::: example ex:mtor-weyl-unitary (Permutations)
Let $G = U(n)$ and let $T$ be the diagonal torus. Take $t \in T$ with $n$ different entries. The lines $\mathbb{C}\mathbf{e}_j$ are the eigenspaces of $t$. For $n_0 \in N(T)$ the eigenspaces of $n_0tn_0^{-1}$ are the lines $n_0\mathbb{C}\mathbf{e}_j$. This matrix is diagonal with different entries, so its eigenspaces are the same $n$ lines in some order. So $n_0$ permutes the lines $\mathbb{C}\mathbf{e}_j$. Conversely each such unitary matrix is in $N(T)$. It has one entry of absolute value $1$ in each row and in each column. So $W$ is isomorphic to the symmetric group $S_n$. It permutes the diagonal entries of the elements of $T$. For $SU(n)$ the result is the same: if a permutation matrix has the determinant $-1$, change the sign of one column.
:::

::: example ex:mtor-weyl-su2 (The circle in $SU(2)$ and in $SO(3)$)
Let $T$ be the group of the $d(t) = \operatorname{diag}(e^{it}, e^{-it})$ in $SU(2)$, and let
$$ J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} , \qquad J\,d(t)\,J^{-1} = d(-t) , \qquad J^2 = -I . $$ {#eq:mtor-j}
By the argument of the last example $N(T) = T \cup TJ$. So $W$ has two elements, and the one that is not trivial is $t \mapsto t^{-1}$ on $T$.

In $SO(3)$ let $T$ be the group of the turns about the $z$-axis. A rotation in $N(T)$ takes the axis of $T$ to itself. If it keeps the vector $(0, 0, 1)$, it is in $T$. If it changes the sign of this vector, it acts on the plane $z = 0$ with the determinant $-1$, so it is there a reflection. Then it is the turn by $180^\circ$ about a horizontal axis. So $N(T)$ consists of $T$ and of one more circle (@fig:mtor-normalizer). It is isomorphic to $O(2)$, by the action on the plane $z = 0$.
:::

::: figure fig:mtor-normalizer {fig=g12-mtor-normalizer width=0.7}
The normalizer of the torus $T$ of the turns about the $z$-axis, in the ball of rotation vectors of $SO(3)$. One circle is $T$, the vertical diameter with its ends glued. The other one is the set of the turns by $180^\circ$ about horizontal axes. It is the equator, where opposite points are the same rotation. The circles do not meet. The dots are the turns by $180^\circ$ about the three coordinate axes, and the center of the ball is $e$.
:::

::: pitfall pit:mtor-weyl-subgroup (The Weyl group is a quotient)
$W$ is in general not a subgroup of $G$. In $SU(2)$ each element of $TJ$ has the square $d(t)Jd(t)J = d(t)d(-t)J^2 = -I$. So no element of $N(T)$ outside $T$ has the order $2$, and $W$ has no copy in $N(T)$. In $SO(3)$ and in $U(n)$ such copies exist: the turns by $180^\circ$ and the permutation matrices. So "the element $w$ of $G$" is a wrong phrase. Choose an $n \in N(T)$ with $w = nT$.
:::

::: check chk:mtor-weyl-group
1. What is $W$ if $G$ is a torus?
2. Find a maximal torus of $O(2)$ and its Weyl group.
3. Give a matrix in $N(T) \subset SU(3)$ that exchanges the first two entries of the elements of $T$.
:::
