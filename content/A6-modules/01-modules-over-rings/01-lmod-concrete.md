---
title: Modules you have met
---

A4 met modules over three kinds of commutative ring, and this section looks at them again before the ring loses its commutative law. In each case a module is a set of things that we already know, with one more piece of structure.

## Modules over the integers and over the integers modulo n

A $\mathbb{Z}$-module is an abelian group, and every abelian group is a $\mathbb{Z}$-module in exactly one way, with $na = a + \dots + a$ (A4, @prop:modh-abelian-z). The ring adds nothing: the [[submodule|submodules]] are the subgroups, and the [[module-homomorphism|homomorphisms]] are the group homomorphisms. So the group $\mathbb{Z}/12$ is a $\mathbb{Z}$-module with six submodules, one for each divisor of 12, and $\mathbb{Z}/4 \oplus \mathbb{Z}/2$ is a $\mathbb{Z}$-module with eight.

A ring homomorphism $\varphi: R \to S$ turns each $S$-module into an $R$-module, with $rm = \varphi(r)m$ (A4, @ex:modh-examples). For the map $\mathbb{Z} \to \mathbb{Z}/n$ the converse also holds.

::: proposition prop:lmod-zn-modules (Modules over the integers modulo n)
Let $n \geq 1$. A $\mathbb{Z}/n$-module is the same thing as an abelian group $A$ with $na = 0$ for every $a \in A$. The product is $(k + n\mathbb{Z})a = ka$.
:::

::: proof
If $A$ is a $\mathbb{Z}/n$-module, then it is a $\mathbb{Z}$-module through $\mathbb{Z} \to \mathbb{Z}/n$, so $ka$ is the $k$-th multiple of $a$, and $na = (n + n\mathbb{Z})a = 0 \cdot a = 0$. Conversely, if $na = 0$ for all $a$, then $ka$ depends only on $k + n\mathbb{Z}$, since $(k + nt)a = ka + t(na) = ka$. So the product $(k + n\mathbb{Z})a = ka$ is well defined, and the four axioms of a module hold because they hold for the product of $\mathbb{Z}$.
:::

::: lean prop:lmod-zn-modules
:::

So $\mathbb{Z}/4 \oplus \mathbb{Z}/2$ is a module over $\mathbb{Z}/4$ and over $\mathbb{Z}/8$, but not over $\mathbb{Z}/2$, since $2 \cdot (1, 0) \neq 0$. A module over $\mathbb{Z}/p$ for a prime $p$ is a vector space over the field $\mathbb{F}_p$.

## Modules over k[x]

Let $k$ be a field. A $k[x]$-module is a vector space $V$ over $k$ with one linear map $T: V \to V$, the action of $x$, and $f \cdot v = f(T)v$ (A2, @def:rcf-module-of-operator). When $V = k^n$ and $T$ is a matrix $A$, we write $V_A$. The submodules of $V_A$ are the subspaces that $A$ maps into themselves, and a homomorphism $V_A \to V_B$ is a linear map $P$ with $PA = BP$. So $V_A \cong V_B$ exactly when $B = PAP^{-1}$ for an invertible $P$: isomorphic modules are similar matrices. A4, Chapter 10 classified these modules over a field by the rational and Jordan forms (A4, @thm:canf-rational, @thm:canf-jordan).

::: example ex:lmod-three-planes (Three modules on the plane)
Take $k = \mathbb{Q}$ and $V = \mathbb{Q}^2$.

1. $A = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$. The submodules are $0$, the two axes and $V$. A line through $0$ that $A$ maps into itself is spanned by an eigenvector, and the eigenvectors lie on the axes.
2. $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. The submodules are $0$, the line $\langle e_1 \rangle = \ker N$ and $V$. The line $\langle e_1 \rangle$ has no complement that is a submodule, so $V_N$ does not split as a direct sum of two lines.
3. $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, the rotation through a right angle. It has no eigenvector in $\mathbb{Q}^2$, so the submodules are only $0$ and $V$. Here $x^2 + 1$ kills every vector, and $V_R \cong \mathbb{Q}[x]/(x^2 + 1) = \mathbb{Q}(i)$.
:::

The three modules have the same vector space and different rings of endomorphisms. The maps $P$ with $PA = AP$ in case 1 are the diagonal matrices. In case 2 they are the matrices $aI + bN$, and in case 3 they are the matrices $aI + bR$, a copy of $\mathbb{Q}(i)$. @sec:lmod-endomorphisms computes such rings in general.

## Modules over k[x, y]

The ring $k[x, y]$ of polynomials in two variables gives a new kind of module. Its two variables commute, so their actions must commute.

::: proposition prop:lmod-commuting-pairs (Modules over k[x, y]) {lean="none: this library has only one direction, and only for part 1"}
Let $k$ be a field and $V$ a vector space over $k$.

1. A $k[x, y]$-module structure on $V$ is the same thing as a pair of linear maps $X, Y: V \to V$ with $XY = YX$. The product is $f \cdot v = f(X, Y)v$.
2. The submodules are the subspaces that both $X$ and $Y$ map into themselves.
3. For $V = k^n$, the modules given by the pairs $(A, B)$ and $(A', B')$ are isomorphic exactly when there is an invertible $P$ with $A' = PAP^{-1}$ and $B' = PBP^{-1}$.
:::

::: proof
1. Given a module, let $X$ and $Y$ be the actions of $x$ and $y$. They are linear, since the constants act as scalars. They commute, because $xy = yx$ in the ring, so $XYv = x \cdot (y \cdot v) = (xy) \cdot v = (yx) \cdot v = YXv$. Conversely, for commuting $X$ and $Y$ the value $f(X, Y)$ does not depend on the order in which the monomials are written, and $(fg)(X, Y) = f(X, Y)g(X, Y)$ and $(f + g)(X, Y) = f(X, Y) + g(X, Y)$. These are the axioms of a module.
2. $f(X, Y)$ is a sum of products of $X$, $Y$ and scalars.
3. A homomorphism is a linear map $P$ with $P(f \cdot v) = f \cdot Pv$ for all $f$. This holds for all $f$ exactly when it holds for $x$ and $y$, that is, when $PA = A'P$ and $PB = B'P$. An isomorphism is an invertible such $P$.
:::

So a $k[x, y]$-module of dimension $n$ is a pair of commuting $n \times n$ matrices, up to conjugation of both by the same matrix. For one matrix, the rational and Jordan forms give a list of all classes. For two matrices no such list is known when $n$ is large. In dimension 2 we can still do it by hand.

::: example ex:lmod-pairs-plane (Commuting pairs on the plane)
Let $V = k^2$ and $X = A$ be one of the matrices of @ex:lmod-three-planes, with $k = \mathbb{Q}$.

1. For $A = \operatorname{diag}(1, 2)$, a matrix $B$ commutes with $A$ exactly when it is diagonal. So $B = \operatorname{diag}(b_1, b_2)$, and the submodules of the pair are those of $V_A$: $0$, the two axes and $V$.
2. For $A = N$, the matrices that commute with $N$ are the $B = bI + cN$. Each one maps $\langle e_1 \rangle$ into itself, so the submodules are again $0$, $\langle e_1 \rangle$ and $V$.
3. For $A = 0$, every $B$ commutes with $A$, and the pair $(0, B)$ is the $k[y]$-module $V_B$. If also $B = 0$, every subspace is a submodule, and there are infinitely many.
:::

@fig:lmod-commuting-pair draws the submodules of the pair $(N, 0)$ and of the pair $(\operatorname{diag}(1, 2), \operatorname{diag}(3, 3))$ as lattices. @exr:lmod-compute-pairs counts all $k[x, y]$-modules on $\mathbb{F}_2^2$ with a program.

::: figure fig:lmod-commuting-pair {fig=a6-lmod-commuting-pair width=0.9}
The lattices of submodules of two $\mathbb{Q}[x, y]$-modules on the plane. Left: $x$ acts as $\operatorname{diag}(1, 2)$ and $y$ as $\operatorname{diag}(3, 3)$; the lattice has $0$, the two axes and the plane, like a diamond. Right: $x$ acts as the nilpotent matrix $N$ and $y$ as $0$; the lattice is a chain $0 \subset \langle e_1 \rangle \subset \mathbb{Q}^2$. A line joins two submodules when one contains the other with nothing between them.
:::

::: check chk:lmod-concrete
1. Is $\mathbb{Z}/6$ a module over $\mathbb{Z}/3$? Is $\mathbb{Z}/3 \oplus \mathbb{Z}/3$?
2. Find the submodules of $V_A$ for $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ over $\mathbb{Q}$.
3. Do the matrices $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ give a $\mathbb{Q}[x, y]$-module on $\mathbb{Q}^2$?
:::
