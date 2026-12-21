---
title: Homomorphisms
---

This section gives the isomorphism theorems for maps that keep the bracket and compares the small classical algebras. Over $\mathbb{C}$, $\mathfrak{so}_3$ is a copy of $\mathfrak{sl}_2$, and $\mathfrak{so}_4$ is a copy of two of them.

## Homomorphisms and kernels

::: definition def:lalg-homomorphism (Homomorphism of Lie algebras)
Let $L$ and $L'$ be Lie algebras over $k$. A **homomorphism of Lie algebras** is a linear map $\varphi : L \to L'$ with $\varphi([x, y]) = [\varphi(x), \varphi(y)]$ for all $x, y \in L$. An isomorphism of Lie algebras is a bijective homomorphism.
:::

The inverse of an isomorphism keeps brackets too. We write $L \cong L'$ when an isomorphism exists. Inclusions of subalgebras and quotient maps are homomorphisms. So is the trace $\mathfrak{gl}_n \to k$, with $k$ abelian, since $\operatorname{tr}[x, y] = 0$. By @prop:lalg-so3-cross, $\mathbf{v} \mapsto \hat{\mathbf{v}}$ is an isomorphism from $\mathbb{R}^3$ with the cross product onto $\mathfrak{so}_3$.

The kernel of a homomorphism is an ideal, since $\varphi(y) = 0$ gives $\varphi([x, y]) = [\varphi(x), 0] = 0$. The image is a Lie subalgebra.

For two Lie algebras $L_1$ and $L_2$, the product $L_1 \times L_2$ is the space of pairs with the bracket
$$ [(x_1, x_2), (y_1, y_2)] = ([x_1, y_1], [x_2, y_2]) . $$
The copies $L_1 \times 0$ and $0 \times L_2$ are ideals, and they commute with each other. Conversely, if $L = I \oplus J$ with ideals $I$ and $J$, then $[I, J] \subseteq I \cap J = 0$, so $L \cong I \times J$.

## The isomorphism theorems

The isomorphism theorems of A2 carry over, since their linear bijections keep brackets.

::: theorem thm:lalg-isomorphism (Isomorphism theorems)
Let $L$ be a Lie algebra.

1. If $\varphi : L \to L'$ is a homomorphism, then $x + \ker \varphi \mapsto \varphi(x)$ is an isomorphism $L / \ker \varphi \cong \operatorname{im} \varphi$.
2. If $I \subseteq J$ are ideals of $L$, then $J/I$ is an ideal of $L/I$, and $(L/I)/(J/I) \cong L/J$.
3. If $I$ is an ideal and $K$ a Lie subalgebra of $L$, then $I + K$ is a Lie subalgebra, $I \cap K$ is an ideal of $K$, and $(I + K)/I \cong K/(I \cap K)$.
4. If $I$ is an ideal of $L$, then $J \mapsto J/I$ is a bijection from the ideals of $L$ that contain $I$ onto the ideals of $L/I$, and it keeps inclusion.
:::

::: proof
For part 1, @thm:quo-first-isomorphism says that $\bar{\varphi}(x + \ker \varphi) = \varphi(x)$ is a linear bijection onto $\operatorname{im} \varphi$. It keeps brackets, since $\bar{\varphi}([x, y] + \ker \varphi) = \varphi([x, y]) = [\varphi(x), \varphi(y)]$.

For part 2, $x + I \mapsto x + J$ is a well defined homomorphism $L/I \to L/J$ onto $L/J$, with kernel $J/I$. Part 1 gives the isomorphism.

For part 3, take $a, b \in I$ and $x, y \in K$. Then $[a + x, b + y] = ([a, b] + [a, y] + [x, b]) + [x, y]$, where the first three terms lie in $I$ and the last in $K$. So $I + K$ is a Lie subalgebra. The homomorphism $K \to (I + K)/I$, $x \mapsto x + I$, is onto with kernel $I \cap K$, and part 1 finishes the proof.

For part 4, let $q : L \to L/I$ be the quotient map. By @thm:quo-correspondence, $J \mapsto q(J) = J/I$ and $S \mapsto q^{-1}(S)$ are inverse bijections between the subspaces of $L$ that contain $I$ and the subspaces of $L/I$, and they keep inclusion. Since $q([x, y]) = [q(x), q(y)]$ and $q$ is onto, they take ideals to ideals.
:::

::: example ex:lalg-gl-mod-sl
The trace is onto $k$ with kernel $\mathfrak{sl}_n$, so part 1 gives $\mathfrak{gl}_n / \mathfrak{sl}_n \cong k$. By part 4, the only ideals of $\mathfrak{gl}_n$ that contain $\mathfrak{sl}_n$ are $\mathfrak{sl}_n$ and $\mathfrak{gl}_n$, since $k$ has only the ideals $0$ and $k$.
:::

## Small orthogonal algebras over the complex numbers

Over $\mathbb{C}$, $\mathfrak{so}_3$ still has the basis $L_1$, $L_2$, $L_3$ with $[L_1, L_2] = L_3$, $[L_2, L_3] = L_1$ and $[L_3, L_1] = L_2$.

For $a \ne b$ put $M_{ab} = E_{ba} - E_{ab} = -M_{ba}$. For distinct $a$, $b$, $c$, @eq:lalg-matrix-units leaves only the terms $[E_{ba}, E_{cb}] = -E_{ca}$ and $[E_{ab}, E_{bc}] = E_{ac}$ of $[M_{ab}, M_{bc}]$. So
$$ [M_{ab}, M_{bc}] = M_{ca} \quad (a, b, c \text{ distinct}), \qquad [M_{ab}, M_{cd}] = 0 \quad (\{a, b\} \cap \{c, d\} = \emptyset) . $$ {#eq:lalg-so-rule}
The $M_{ab}$ with $a < b$ form a basis of $\mathfrak{so}_n$ outside characteristic $2$.

::: proposition prop:lalg-so4 (so_3 and so_4 over the complex numbers)
Over $\mathbb{C}$, $\mathfrak{so}_3 \cong \mathfrak{sl}_2$ and $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$.
:::

::: proof
In $\mathfrak{so}_3$ put $h' = 2iL_3$, $e' = L_1 + iL_2$ and $f' = -L_1 + iL_2$. These are independent, since $L_1 = (e' - f')/2$, $L_2 = -i(e' + f')/2$ and $L_3 = -ih'/2$. With $[L_3, L_1] = L_2$ and $[L_3, L_2] = -L_1$,
$$ \begin{aligned} [h', e'] &= 2i(L_2 - iL_1) = 2(L_1 + iL_2) = 2e', \\ [h', f'] &= 2i(-L_2 - iL_1) = 2L_1 - 2iL_2 = -2f', \\ [e', f'] &= i[L_1, L_2] - i[L_2, L_1] = 2iL_3 = h'. \end{aligned} $$
So $e \mapsto e'$, $h \mapsto h'$, $f \mapsto f'$ keeps the table @eq:lalg-sl2-table and is an isomorphism $\mathfrak{sl}_2 \to \mathfrak{so}_3$.

In $\mathfrak{so}_4$ put $P_1 = M_{23}$, $P_2 = M_{31}$, $P_3 = M_{12}$, the matrices $L_i$ in the upper left corner, and $Q_i = M_{i4}$. For $(i, j, k)$ a cyclic order of $(1, 2, 3)$, the rule @eq:lalg-so-rule gives
$$ [P_i, P_j] = P_k, \qquad [P_i, Q_j] = Q_k, \qquad [Q_i, Q_j] = P_k, \qquad [P_i, Q_i] = 0 . $$
For example $[P_1, Q_2] = [M_{23}, M_{24}] = -[M_{32}, M_{24}] = -M_{43} = Q_3$, and $[Q_1, Q_2] = -[M_{14}, M_{42}] = -M_{21} = P_3$. Also $[P_1, Q_1] = [M_{23}, M_{14}] = 0$.

Now put $X_i = \tfrac12 (P_i + Q_i)$ and $Y_i = \tfrac12 (P_i - Q_i)$. For $(i, j, k)$ cyclic,
$$ [X_i, X_j] = \tfrac14 (P_k + Q_k + Q_k + P_k) = X_k, \qquad [Y_i, Y_j] = \tfrac14 (P_k - Q_k - Q_k + P_k) = Y_k . $$
For all $i$ and $j$, $[X_i, Y_j] = \tfrac14 ([P_i, P_j] - [P_i, Q_j] + [Q_i, P_j] - [Q_i, Q_j]) = 0$, since the first and last terms cancel and so do the middle two. So the spans of the $X_i$ and of the $Y_i$ are ideals with the table of the $L_i$, and $\mathfrak{so}_4$ is their direct sum. Hence $\mathfrak{so}_4 \cong \mathfrak{so}_3 \times \mathfrak{so}_3 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$.
:::

The second half of the proof divides only by $2$, so $\mathfrak{so}_4 \cong \mathfrak{so}_3 \times \mathfrak{so}_3$ over $\mathbb{R}$ as well (@fig:lalg-so4). Exercise @exr:lalg-so4 gives a second proof by letting $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ act on the $2 \times 2$ matrices.

::: figure fig:lalg-so4 {fig=a9-lalg-so4 width=0.95}
The six basis matrices of $\mathfrak{so}_4$: $P_1$, $P_2$, $P_3$ on top, and $Q_1$, $Q_2$, $Q_3$, which mix coordinates $i$ and $4$, below. The sums $X_i = \frac12(P_i + Q_i)$ and the differences $Y_i = \frac12(P_i - Q_i)$ form two triples, each with the table of $\mathfrak{so}_3$, and every $X_i$ commutes with every $Y_j$.
:::

The complexification of @def:tp-complexification turns a real Lie algebra $L$ into $L_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} L$, with the same structure constants. So the real algebras $\mathfrak{so}_3$ and $\mathfrak{sl}_2(\mathbb{R})$ have isomorphic complexifications by @prop:lalg-so4. They are not isomorphic. In $\mathfrak{sl}_2(\mathbb{R})$ the map $y \mapsto [h, y]$ has the real eigenvalues $2$, $0$ and $-2$, while in $\mathfrak{so}_3$ no such map has a real eigenvalue other than $0$. Exercise @exr:lalg-so3-sl2r proves this, and Chapter 4 explains it with the Killing form.

::: check chk:lalg-homomorphisms
1. Is the determinant $\mathfrak{gl}_2 \to k$ a homomorphism of Lie algebras?
2. Find the kernel of the map $\mathfrak{b}_2 \to k \times k$ that takes a matrix to its two diagonal entries.
3. In the proof of @prop:lalg-so4, check $[L_3, L_2] = -L_1$ from the cyclic rules.
:::
