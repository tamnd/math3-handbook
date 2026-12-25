---
title: The Lie algebra
---

On the affine group of @eq:lgp-affine, @sec:lgp-lie-groups found the fields $E_1 = a \, \partial/\partial a$ and $E_2 = a \, \partial/\partial b$ by translating a basis at $(1, 0)$. Their bracket, by @eq:vff-bracket-coordinates with $E_1 = (a, 0)$ and $E_2 = (0, a)$, is
$$ [E_1, E_2] = DE_2 \cdot E_1 - DE_1 \cdot E_2 = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} a \\ 0 \end{pmatrix} - \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0 \\ a \end{pmatrix} = \begin{pmatrix} 0 \\ a \end{pmatrix} = E_2 . $$
The bracket of the two translated fields is again a translated field. This section shows that this always happens, and it turns the tangent space at $e$ into an algebra.

## Left-invariant fields

::: definition def:lgp-left-invariant (Left-invariant vector field)
A vector field $X$ on a Lie group $G$ is a **left-invariant vector field** if $d(L_g)_h X(h) = X(gh)$ for all $g, h \in G$. In words, $X$ is $L_g$-related to itself for each $g$.
:::

::: lean def:lgp-left-invariant
:::

On $S^1$ the left-invariant fields are the constant multiples of $\partial_\theta$, since a rotation carries $\partial_\theta$ at one point to $\partial_\theta$ at another. On the affine group the Jacobian of $L_{(c, d)}$ is $cI$, so a left-invariant field satisfies $X(ca, cb + d) = c X(a, b)$. With $(a, b) = (1, 0)$ this says $X(c, d) = c X(1, 0)$, so the left-invariant fields are the combinations $u E_1 + v E_2$ with constant $u$ and $v$. @fig:lgp-left-invariant draws one field on each group.

::: figure fig:lgp-left-invariant {fig=g4-lgp-left-invariant width=1.0}
Left-invariant fields. (a) The field $\partial_\theta$ on $S^1$, the same length at each point. (b) The field $E_1 + E_2 = a(\partial/\partial a + \partial/\partial b)$ on the affine group, the half-plane $a > 0$. The arrows grow with $a$, as the translations stretch them. The curve through $(1, 0)$ is the integral curve $t \mapsto (e^t, e^t - 1)$.
:::

For $v \in T_eG$ we write $v^L$ for the field $v^L(g) = d(L_g)_e v$. These are the fields $E_k$ of @prop:lgp-orientable, and the next theorem shows that they are all the left-invariant fields.

::: definition def:lgp-lie-algebra (Lie algebra)
A **Lie algebra** is a real vector space $\mathfrak{g}$ with a bilinear map $[\cdot, \cdot] \colon \mathfrak{g} \times \mathfrak{g} \to \mathfrak{g}$, the bracket, that is antisymmetric, $[y, x] = -[x, y]$, and satisfies the Jacobi identity
$$ [x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0 . $$
:::

::: lean def:lgp-lie-algebra
:::

The smooth vector fields $\mathfrak{X}(M)$ on a manifold form a Lie algebra of infinite dimension by @thm:vff-bracket-jacobi. The space $\mathbb{R}^3$ with the cross product is a Lie algebra, by the Jacobi identity of the cross product in the proof of @prop:vff-rotation-brackets. Each vector space with the bracket $0$ is an abelian Lie algebra. The space $M(n, \mathbb{R})$ with the commutator $[A, B] = AB - BA$ is a Lie algebra: expand the twelve products of the Jacobi identity and they cancel in six pairs.

::: theorem thm:lgp-lie-algebra (The Lie algebra of a Lie group)
Let $G$ be a Lie group.

1. For each $v \in T_eG$ the field $v^L$ is smooth and left-invariant. Each left-invariant field $X$ equals $X(e)^L$, so $v \mapsto v^L$ is a linear isomorphism from $T_eG$ onto the space of the left-invariant fields.
2. The bracket of two left-invariant fields is left-invariant.
3. So $[v, w] = [v^L, w^L](e)$ defines a Lie algebra structure on $T_eG$, with $[v, w]^L = [v^L, w^L]$.
:::

::: proof
1. The field $v^L$ is the field $E_k$ of @prop:lgp-orientable for $v_k = v$, so it is smooth. For $g, h \in G$ the chain rule and $L_g \circ L_h = L_{gh}$ give
$$ d(L_g)_h \, v^L(h) = d(L_g)_h \, d(L_h)_e \, v = d(L_{gh})_e \, v = v^L(gh) , $$
so $v^L$ is left-invariant. If $X$ is left-invariant, then $X(g) = X(g e) = d(L_g)_e X(e) = X(e)^L(g)$. The map $v \mapsto v^L$ is linear, it is one to one since $v^L(e) = v$, and it is onto the left-invariant fields by what we have proved.
2. Let $X$ and $Y$ be left-invariant. For each $g$, both are $L_g$-related to themselves. By item 4 of @thm:vff-bracket-jacobi, $[X, Y]$ is $L_g$-related to itself, so it is left-invariant.
3. By 1 and 2, $[v^L, w^L] = u^L$ for $u = [v^L, w^L](e) = [v, w]$. So the isomorphism of 1 carries the bracket of $T_eG$ to the bracket of fields. The bracket of fields is bilinear, antisymmetric and satisfies the Jacobi identity (@thm:vff-bracket-jacobi), so the bracket of $T_eG$ does too.
:::

::: lean thm:lgp-lie-algebra
:::

The space $T_eG$ with this bracket is the **Lie algebra of a Lie group** $G$, written $\mathfrak{g}$ or $\operatorname{Lie}(G)$. Its dimension is the dimension of $G$. For the affine group, the computation at the start of the section says $[v_1, v_2] = v_2$ for $v_1 = \partial/\partial a$ and $v_2 = \partial/\partial b$ at $(1, 0)$. For an abelian group such as $T^n$ the left-invariant fields are the constant combinations of the angle fields, whose brackets vanish, so the bracket of $\mathfrak{t}^n = \mathbb{R}^n$ is $0$.

## Matrix groups and the commutator

For matrix groups the bracket has a formula.

::: proposition prop:lgp-commutator (The bracket of a matrix group is the commutator) {lean="none: this library has not stated it yet"}
The Lie algebra of $\mathrm{GL}_n(\mathbb{R})$ is $\mathfrak{gl}(n, \mathbb{R}) = M(n, \mathbb{R})$ with the bracket $[A, B] = AB - BA$. Let $H$ be a matrix Lie group. Then $\mathfrak{h} = T_I H$ is closed under the commutator, and the bracket of $\mathfrak{h}$ is the commutator.
:::

::: proof
The group $\mathrm{GL}_n(\mathbb{R})$ is open in $M(n, \mathbb{R})$, so its tangent space at each point is $M(n, \mathbb{R})$. By @sec:lgp-lie-groups, $d(L_g)(A) = gA$, so $A^L(g) = gA$. This is the restriction of a linear map of $M(n, \mathbb{R})$, whose derivative at $g$ sends $K$ to $KA$. By @eq:vff-bracket-coordinates,
$$ [A^L, B^L](g) = DB^L(g) \, A^L(g) - DA^L(g) \, B^L(g) = (gA)B - (gB)A = g(AB - BA) . $$
At $g = I$ this is $AB - BA$.

Let $\iota \colon H \to \mathrm{GL}_n(\mathbb{R})$ be the inclusion, and let $A \in T_I H$. For $h \in H$ the left translation of $H$ is the restriction of the left translation of $\mathrm{GL}_n(\mathbb{R})$. So the left-invariant field of $A$ on $H$ is $h \mapsto hA$, and it is $\iota$-related to $A^L$ on $\mathrm{GL}_n(\mathbb{R})$. By item 4 of @thm:vff-bracket-jacobi, the bracket of two such fields on $H$ is $\iota$-related to $[A^L, B^L]$. At $I$ this says that the bracket of $A$ and $B$ in $\mathfrak{h}$ is $AB - BA$, which therefore lies in $T_I H$.
:::

The table of @prop:lgp-dimensions now gives the Lie algebras $\mathfrak{so}(n)$ of the skew matrices, $\mathfrak{sl}(n, \mathbb{R})$ of the matrices of trace $0$, $\mathfrak{u}(n)$ and $\mathfrak{su}(n)$, each with the commutator. Direct checks agree: if $A^{\mathsf{T}} = -A$ and $B^{\mathsf{T}} = -B$, then $(AB - BA)^{\mathsf{T}} = BA - AB$, and $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ gives $\operatorname{tr}[A, B] = 0$ for all $A$ and $B$. In the matrix form of the affine group, $v_1 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ and $v_2 = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ have $v_1 v_2 - v_2 v_1 = v_2$, as the first computation of the section found.

## Three Lie algebras of dimension three

For $\mathbf{w} \in \mathbb{R}^3$ let $\hat{\mathbf{w}}$ be the skew matrix with $\hat{\mathbf{w}} \mathbf{x} = \mathbf{w} \times \mathbf{x}$ (@sec:smf-rotations).

::: proposition prop:lgp-so3-cross (The rotation algebra is the cross product)
The map $\mathbf{w} \mapsto \hat{\mathbf{w}}$ is a linear isomorphism from $\mathbb{R}^3$ onto $\mathfrak{so}(3)$, and $[\hat{\mathbf{a}}, \hat{\mathbf{b}}] = (\mathbf{a} \times \mathbf{b})^\wedge$. So $\mathfrak{so}(3)$ is $\mathbb{R}^3$ with the cross product.
:::

::: proof
A skew $3 \times 3$ matrix has three free entries above the diagonal, which are the entries of $\mathbf{w}$ up to sign, so the map is an isomorphism. For $\mathbf{x} \in \mathbb{R}^3$, the Jacobi identity of the cross product gives
$$ [\hat{\mathbf{a}}, \hat{\mathbf{b}}] \mathbf{x} = \mathbf{a} \times (\mathbf{b} \times \mathbf{x}) - \mathbf{b} \times (\mathbf{a} \times \mathbf{x}) = (\mathbf{a} \times \mathbf{b}) \times \mathbf{x} . $$
:::

::: lean prop:lgp-so3-cross
:::

With $A_1 = \hat{\mathbf{e}}_1$, $A_2 = \hat{\mathbf{e}}_2$, $A_3 = \hat{\mathbf{e}}_3$ this reads
$$ [A_1, A_2] = A_3 , \qquad [A_2, A_3] = A_1 , \qquad [A_3, A_1] = A_2 . $$ {#eq:lgp-so3-brackets}
The rotation fields $V_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \times \mathbf{x}$ of Chapter 5 are the linear fields $\mathbf{x} \mapsto \hat{\mathbf{a}} \mathbf{x}$, but @prop:vff-rotation-brackets gave them the bracket $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$, with a minus sign. The fields $V_{\mathbf{a}}$ live on $\mathbb{R}^3$, not on the group, and @sec:lgp-actions explains the sign.

The group $SU(2)$ has the Lie algebra $\mathfrak{su}(2)$ of the skew-Hermitian matrices of trace $0$, which @eq:lgp-quaternion-matrix identifies with the quaternions $bi + cj + dk$ with real part $0$. On these, $ij - ji = 2k$, and so on cyclically. So $X_1 = \frac{1}{2}\varphi(i)$, $X_2 = \frac{1}{2}\varphi(j)$, $X_3 = \frac{1}{2}\varphi(k)$ satisfy $[X_1, X_2] = X_3$, $[X_2, X_3] = X_1$, $[X_3, X_1] = X_2$, the brackets @eq:lgp-so3-brackets. The map $X_k \mapsto A_k$ is an isomorphism of Lie algebras $\mathfrak{su}(2) \cong \mathfrak{so}(3)$, although $SU(2) = S^3$ and $SO(3)$ are different manifolds. @sec:lgp-su2-so3 finds the map of groups behind it.

The algebra $\mathfrak{sl}(2, \mathbb{R})$ has the basis
$$ H = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} , \quad E = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} , \quad F = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} , \qquad [H, E] = 2E , \quad [H, F] = -2F , \quad [E, F] = H . $$ {#eq:lgp-sl2-brackets}
It is not isomorphic to $\mathfrak{so}(3)$. In $\mathfrak{sl}(2, \mathbb{R})$ the map $Y \mapsto [H, Y]$ has the eigenvector $E$ with the eigenvalue $2$. In $\mathfrak{so}(3)$ the map $\mathbf{y} \mapsto \mathbf{a} \times \mathbf{y}$ has no real eigenvalue except $0$, since $\mathbf{a} \times \mathbf{y}$ is orthogonal to $\mathbf{y}$. An isomorphism would carry one map to the other with the same eigenvalues.

## Invariant forms

A $k$-form $\omega$ on $G$ is left-invariant if $L_g^* \omega = \omega$ for all $g$. Such a form is determined by its value at $e$, an alternating $k$-form on $\mathfrak{g}$, as for fields. Since $d$ commutes with pullbacks, $d\omega$ is left-invariant too. So the left-invariant forms are a complex of finite dimension inside the de Rham complex. Take a basis $v_1, \dots, v_n$ of $\mathfrak{g}$ with $[v_i, v_j] = \sum_k c^k_{ij} v_k$, and the dual left-invariant $1$-forms $\theta^1, \dots, \theta^n$. The functions $\theta^k(v_j^L)$ are constant, so @eq:dfm-invariant-formula gives $d\theta^k(v_i^L, v_j^L) = -c^k_{ij}$, that is,
$$ d\theta^k = -\sum_{i < j} c^k_{ij} \, \theta^i \wedge \theta^j . $$ {#eq:lgp-maurer-cartan}
For a compact connected Lie group this small complex computes the de Rham groups of Chapter 10: $H^k(G)$ is the cohomology of the left-invariant forms. The idea goes back to Cartan [@cartan1929], and we state it without proof. It reduces a question of topology to linear algebra on $\mathfrak{g}$, as two examples show.

For the torus $T^n$ all $c^k_{ij}$ vanish, so $d = 0$ on the invariant forms, and $H^k(T^n)$ has the dimension $\binom{n}{k}$ of the alternating $k$-forms on $\mathbb{R}^n$. For $n = 2$ this is @prop:drc-torus. For $S^3 = SU(2)$ with the basis $X_1, X_2, X_3$ above, @eq:lgp-maurer-cartan gives $d\theta^1 = -\theta^2 \wedge \theta^3$, $d\theta^2 = -\theta^3 \wedge \theta^1$ and $d\theta^3 = -\theta^1 \wedge \theta^2$. So $d$ is one to one on the invariant $1$-forms and onto the invariant $2$-forms. Then $H^1 = H^2 = 0$ and $H^3 \cong \mathbb{R}$, spanned by the class of $\theta^1 \wedge \theta^2 \wedge \theta^3$, as @thm:drc-spheres found by Mayer-Vietoris.

::: check chk:lgp-lie-algebra
1. Find the left-invariant fields on the group $\mathbb{R}_{>0}$ under multiplication, and the integral curve through $1$ of the field with the value $1$ at $1$.
2. Compute $[\hat{\mathbf{a}}, \hat{\mathbf{b}}]$ for $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (0, 1, 1)$, both as a commutator of matrices and by the cross product.
3. Check $[E, F] = H$ in @eq:lgp-sl2-brackets.
:::
