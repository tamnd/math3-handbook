---
title: Homomorphisms
---

A map between Lie algebras is useful when it keeps the bracket. This section gives the isomorphism theorems for such maps and uses them to compare the small classical algebras. Over $\mathbb{C}$, $\mathfrak{so}_3$ is a copy of $\mathfrak{sl}_2$, and $\mathfrak{so}_4$ is a copy of two of them.

## Homomorphisms and kernels

::: definition def:lalg-homomorphism (Homomorphism of Lie algebras)
Let $L$ and $L'$ be Lie algebras over $k$. A **homomorphism of Lie algebras** is a linear map $\varphi : L \to L'$ with $\varphi([x, y]) = [\varphi(x), \varphi(y)]$ for all $x, y \in L$. An isomorphism of Lie algebras is a bijective homomorphism.
:::

The inverse of an isomorphism is linear, and it keeps brackets: apply $\varphi^{-1}$ to $[\varphi(x), \varphi(y)] = \varphi([x, y])$. We write $L \cong L'$ when an isomorphism exists. The inclusion of a Lie subalgebra and the quotient map $L \to L/I$ are homomorphisms. So is the trace $\mathfrak{gl}_n \to k$, where $k$ is the abelian Lie algebra of dimension $1$: both $\operatorname{tr}[x, y]$ and $[\operatorname{tr} x, \operatorname{tr} y]$ are $0$. By @prop:lalg-so3-cross, $\mathbf{v} \mapsto \hat{\mathbf{v}}$ is an isomorphism from $\mathbb{R}^3$ with the cross product onto $\mathfrak{so}_3$.

The kernel of a homomorphism is an ideal. If $\varphi(y) = 0$, then $\varphi([x, y]) = [\varphi(x), 0] = 0$ for every $x$. The image is a Lie subalgebra, since $[\varphi(x), \varphi(y)] = \varphi([x, y])$.

For two Lie algebras $L_1$ and $L_2$, the product $L_1 \times L_2$ is the space of pairs with the bracket
$$ [(x_1, x_2), (y_1, y_2)] = ([x_1, y_1], [x_2, y_2]) . $$
It satisfies the two rules, since each coordinate does. The copies $L_1 \times 0$ and $0 \times L_2$ are ideals, and they commute with each other. Conversely, if $L = I \oplus J$ as a vector space, with ideals $I$ and $J$, then $[I, J] \subseteq I \cap J = 0$, and $(a, b) \mapsto a + b$ is an isomorphism $I \times J \to L$.

## The isomorphism theorems

The isomorphism theorems of A2 for vector spaces carry over. The linear bijections of A2 keep brackets, and that is all there is to check.

::: theorem thm:lalg-isomorphism (Isomorphism theorems)
Let $L$ be a Lie algebra.

1. If $\varphi : L \to L'$ is a homomorphism, then $x + \ker \varphi \mapsto \varphi(x)$ is an isomorphism $L / \ker \varphi \cong \operatorname{im} \varphi$.
2. If $I \subseteq J$ are ideals of $L$, then $J/I$ is an ideal of $L/I$, and $(L/I)/(J/I) \cong L/J$.
3. If $I$ is an ideal and $K$ a Lie subalgebra of $L$, then $I + K$ is a Lie subalgebra, $I \cap K$ is an ideal of $K$, and $(I + K)/I \cong K/(I \cap K)$.
4. If $I$ is an ideal of $L$, then $J \mapsto J/I$ is a bijection from the ideals of $L$ that contain $I$ onto the ideals of $L/I$, and it keeps inclusion.
:::

::: proof
For part 1, @thm:quo-first-isomorphism says that $\bar{\varphi}(x + \ker \varphi) = \varphi(x)$ is a linear bijection onto $\operatorname{im} \varphi$. It keeps brackets, since $\bar{\varphi}([x, y] + \ker \varphi) = \varphi([x, y]) = [\varphi(x), \varphi(y)]$.

For part 2, the map $L/I \to L/J$ with $x + I \mapsto x + J$ is well defined since $I \subseteq J$. It is onto, and it keeps brackets, since both quotient brackets come from the bracket of $L$. Its kernel is the set of classes $x + I$ with $x \in J$, that is, $J/I$. So $J/I$ is an ideal, and part 1 gives the isomorphism.

For part 3, take $a, b \in I$ and $x, y \in K$. Then $[a + x, b + y] = ([a, b] + [a, y] + [x, b]) + [x, y]$, where the first three terms lie in $I$ and the last in $K$. So $I + K$ is a Lie subalgebra, and $I$ is an ideal of it. The map $K \to (I + K)/I$ with $x \mapsto x + I$ is a homomorphism. It is onto, since $(a + x) + I = x + I$, and its kernel is $I \cap K$. Part 1 finishes the proof.

For part 4, let $q : L \to L/I$ be the quotient map. By @thm:quo-correspondence, $J \mapsto q(J) = J/I$ and $S \mapsto q^{-1}(S)$ are inverse bijections between the subspaces of $L$ that contain $I$ and the subspaces of $L/I$, and they keep inclusion. If $J$ is an ideal, then $[q(x), q(y)] = q([x, y]) \in q(J)$ for $y \in J$, so $q(J)$ is an ideal. If $S$ is an ideal and $y \in q^{-1}(S)$, then $q([x, y]) = [q(x), q(y)] \in S$, so $q^{-1}(S)$ is an ideal.
:::

::: example ex:lalg-gl-mod-sl
The trace $\mathfrak{gl}_n \to k$ is onto, with kernel $\mathfrak{sl}_n$. Part 1 gives $\mathfrak{gl}_n / \mathfrak{sl}_n \cong k$, the abelian algebra of dimension $1$. By part 4 and @prop:lalg-derived-gl, the ideals of $\mathfrak{gl}_n$ that contain $\mathfrak{sl}_n$ match the ideals of $k$, which are $0$ and $k$. So they are $\mathfrak{sl}_n$ and $\mathfrak{gl}_n$, with nothing in between.
:::

## Small orthogonal algebras over the complex numbers

Over $\mathbb{C}$, $\mathfrak{so}_3$ is the Lie algebra of skew-symmetric complex $3 \times 3$ matrices. It still has the basis $L_1$, $L_2$, $L_3$ with $[L_1, L_2] = L_3$, $[L_2, L_3] = L_1$ and $[L_3, L_1] = L_2$. The element $L_3$ has the eigenvalues $0$ and $\pm i$, and this suggests the next change of basis.

For $\mathfrak{so}_4$ we need the brackets of skew-symmetric matrices. For $a \ne b$ put $M_{ab} = E_{ba} - E_{ab}$, so that $M_{ba} = -M_{ab}$. Expand by @eq:lalg-matrix-units. For distinct $a$, $b$, $c$ the only nonzero terms of $[M_{ab}, M_{bc}]$ are $[E_{ba}, E_{cb}] = -E_{ca}$ and $[E_{ab}, E_{bc}] = E_{ac}$. If $\{a, b\}$ and $\{c, d\}$ are disjoint, every term is $0$. So
$$ [M_{ab}, M_{bc}] = M_{ca} \quad (a, b, c \text{ distinct}), \qquad [M_{ab}, M_{cd}] = 0 \quad (\{a, b\} \cap \{c, d\} = \emptyset) . $$ {#eq:lalg-so-rule}
The matrices $M_{ab}$ with $a < b$ form a basis of $\mathfrak{so}_n$, over every field of characteristic other than $2$.

::: proposition prop:lalg-so4 (so_3 and so_4 over the complex numbers)
Over $\mathbb{C}$, $\mathfrak{so}_3 \cong \mathfrak{sl}_2$ and $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$.
:::

::: proof
In $\mathfrak{so}_3$ put $h' = 2iL_3$, $e' = L_1 + iL_2$ and $f' = -L_1 + iL_2$. These are independent, since $L_1 = (e' - f')/2$, $L_2 = -i(e' + f')/2$ and $L_3 = -ih'/2$. With $[L_3, L_1] = L_2$ and $[L_3, L_2] = -L_1$,
$$ \begin{aligned} [h', e'] &= 2i(L_2 - iL_1) = 2(L_1 + iL_2) = 2e', \\ [h', f'] &= 2i(-L_2 - iL_1) = 2L_1 - 2iL_2 = -2f', \\ [e', f'] &= i[L_1, L_2] - i[L_2, L_1] = 2iL_3 = h'. \end{aligned} $$
So the linear map with $e \mapsto e'$, $h \mapsto h'$ and $f \mapsto f'$ keeps the table @eq:lalg-sl2-table. It is an isomorphism $\mathfrak{sl}_2 \to \mathfrak{so}_3$.

In $\mathfrak{so}_4$ put $P_1 = M_{23}$, $P_2 = M_{31}$, $P_3 = M_{12}$, which are $L_1$, $L_2$, $L_3$ in the upper left corner, and $Q_i = M_{i4}$. For $(i, j, k)$ a cyclic order of $(1, 2, 3)$, the rule @eq:lalg-so-rule gives
$$ [P_i, P_j] = P_k, \qquad [P_i, Q_j] = Q_k, \qquad [Q_i, Q_j] = P_k, \qquad [P_i, Q_i] = 0 . $$
For example $[P_1, Q_2] = [M_{23}, M_{24}] = -[M_{32}, M_{24}] = -M_{43} = Q_3$, and $[Q_1, Q_2] = -[M_{14}, M_{42}] = -M_{21} = P_3$. Also $[P_1, Q_1] = [M_{23}, M_{14}] = 0$. Swapping $i$ and $j$ changes the sign of each rule.

Now put $X_i = \tfrac12 (P_i + Q_i)$ and $Y_i = \tfrac12 (P_i - Q_i)$. For $(i, j, k)$ cyclic,
$$ [X_i, X_j] = \tfrac14 (P_k + Q_k + Q_k + P_k) = X_k, \qquad [Y_i, Y_j] = \tfrac14 (P_k - Q_k - Q_k + P_k) = Y_k . $$
For all $i$ and $j$, $[X_i, Y_j] = \tfrac14 ([P_i, P_j] - [P_i, Q_j] + [Q_i, P_j] - [Q_i, Q_j]) = 0$, since the first and last terms cancel and so do the middle two. So the spans $I_+$ of the $X_i$ and $I_-$ of the $Y_i$ are ideals, each with the table of $L_1$, $L_2$, $L_3$, and $\mathfrak{so}_4 = I_+ \oplus I_-$. Hence $\mathfrak{so}_4 \cong \mathfrak{so}_3 \times \mathfrak{so}_3 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$.
:::

The second half of the proof divides only by $2$. So $\mathfrak{so}_4 \cong \mathfrak{so}_3 \times \mathfrak{so}_3$ over every field of characteristic other than $2$, and over $\mathbb{R}$ in particular (@fig:lalg-so4). Only the first half needs $i = \sqrt{-1}$. Exercise @exr:lalg-so4 gives a second proof by letting $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ act on the $2 \times 2$ matrices.

::: figure fig:lalg-so4 {fig=a9-lalg-so4 width=0.95}
The six basis matrices of $\mathfrak{so}_4$. Top row: $P_1$, $P_2$, $P_3$, the rotations of the first three coordinates. Bottom row: $Q_1$, $Q_2$, $Q_3$, which mix coordinate $4$ with coordinate $i$. The sums $X_i = \frac12(P_i + Q_i)$ and the differences $Y_i = \frac12(P_i - Q_i)$ form two triples, each with the table of $\mathfrak{so}_3$, and every $X_i$ commutes with every $Y_j$.
:::

The two real algebras $\mathfrak{so}_3$ and $\mathfrak{sl}_2(\mathbb{R})$ become the same over $\mathbb{C}$. The complexification of @def:tp-complexification turns a real Lie algebra $L$ into $L_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} L$, with the bracket extended bilinearly. A real basis of $L$ is a complex basis of $L_{\mathbb{C}}$ with the same structure constants. So $(\mathfrak{so}_3)_{\mathbb{C}}$ is the complex $\mathfrak{so}_3$ and $\mathfrak{sl}_2(\mathbb{R})_{\mathbb{C}}$ is the complex $\mathfrak{sl}_2$, and these are isomorphic by @prop:lalg-so4. The real algebras are not isomorphic. In $\mathfrak{sl}_2(\mathbb{R})$ the map $y \mapsto [h, y]$ has the real eigenvalues $2$, $0$ and $-2$, while in $\mathfrak{so}_3$ no such map has a real eigenvalue other than $0$. Exercise @exr:lalg-so3-sl2r proves this, and Chapter 4 explains it with the Killing form.

::: check chk:lalg-homomorphisms
1. Is the determinant $\mathfrak{gl}_2 \to k$ a homomorphism of Lie algebras?
2. Find the kernel of the map $\mathfrak{b}_2 \to k \times k$ that takes a matrix to its two diagonal entries.
3. In the proof of @prop:lalg-so4, check $[L_3, L_2] = -L_1$ from the cyclic rules.
:::
