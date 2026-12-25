---
title: Complex structures that fit
---

The standard form has the partner $J_0$, and $\omega_0(v, J_0w)$ is the usual inner product. On a general symplectic vector space there is no preferred partner, but there are many. This section shows that the set of all partners has the shape of a convex set. So a choice can be made in each tangent space of a manifold without a conflict, and Chapter 9 does this.

## Tamed and compatible

::: definition def:slin-compatible (Tamed and compatible structures)
Let $(V, \omega)$ be a symplectic vector space. A complex structure on $V$ is a linear map $J \colon V \to V$ with $J^2 = -1$. It is a **tamed complex structure** if $\omega(v, Jv) > 0$ for all $v \ne 0$. It is a **compatible complex structure** if
$$ g_J(v, w) = \omega(v, Jw) $$ {#eq:slin-metric}
is an inner product on $V$.
:::

A compatible structure is tamed. The condition that is added is the symmetry of $g_J$. If $g_J$ is symmetric, then $\omega(v, w) = -\omega(v, J(Jw)) = -\omega(Jw, Jv) = \omega(Jv, Jw)$, so $J$ is a symplectic map. The same equations read backward show that a tamed $J$ that is symplectic is compatible. So $J$ is compatible exactly if it is tamed and symplectic.

::: lemma lem:slin-unitary-basis (A unitary basis) {lean="none: Mathlib has no compatible complex structures"}
Let $J$ be compatible with $\omega$. Then $V$ has a symplectic basis $e_1, \dots, e_n, f_1, \dots, f_n$ with $f_j = Je_j$. In particular, a structure $J$ on $\mathbb{R}^{2n}$ is compatible with $\omega_0$ exactly if $J = PJ_0P^{-1}$ for some $P \in \operatorname{Sp}(2n)$.
:::

::: proof
Let $n \ge 1$. Choose $e_1$ with $g_J(e_1, e_1) = 1$ and put $f_1 = Je_1$. Then $\omega(e_1, f_1) = 1$. The plane $S$ of $e_1$ and $f_1$ is symplectic, and $J$ maps it to itself. Since $J$ is a symplectic map, it also maps $S^\omega$ to itself. The space $S^\omega$ is symplectic of dimension $2n - 2$, and $J$ is compatible with $\omega$ on it. So induction on $n$ gives the basis. For the last statement let $P$ be the matrix with the columns $e_1, \dots, f_n$. It is symplectic, and $PJ_0 = JP$. Conversely, for such a $P$ we have $\omega_0(v, PJ_0P^{-1}w) = \omega_0(P^{-1}v, J_0P^{-1}w)$, and this is an inner product.
:::

## The transform of Cayley

The next theorem gives coordinates on the set of all tamed structures. In dimension $2$ it is the map from a half plane to a disc. We write $\lVert W \rVert$ for the largest value of $|Wu|$ with $|u| = 1$.

::: theorem thm:slin-cayley (The Cayley transform) {lean="none: planned for the Lean file of this chapter"}
The formula
$$ W = (J + J_0)^{-1}(J - J_0) $$ {#eq:slin-cayley}
defines a homeomorphism from the set of the structures $J$ on $\mathbb{R}^{2n}$ that $\omega_0$ tames onto the set of the real matrices $W$ with $\lVert W \rVert < 1$ and $WJ_0 = -J_0W$. The inverse map is $J = J_0(1 + W)(1 - W)^{-1}$. The structure $J$ is compatible exactly if $W$ is symmetric.
:::

::: proof
Let $J$ be tamed. If $(J + J_0)v = 0$, then $\omega_0(v, Jv) = -\omega_0(v, J_0v) = -|v|^2$, and so $v = 0$. So $J + J_0$ has an inverse. Put $A = -J_0J$, so that $J = J_0A$ and
$$ W = (A + 1)^{-1}(A - 1) , \qquad 1 - W = 2(A + 1)^{-1} , \qquad A = (1 + W)(1 - W)^{-1} . $$ {#eq:slin-cayley-a}
The matrices $A$ and $W$ commute. The last formula shows that $W$ determines $A$, and so also $J$.

Now let $A$ be any invertible matrix for which $A + 1$ is invertible, and let $J = J_0A$ and $W$ be as above. We have $J^2 = -1$ exactly if $J_0AJ_0A = -1$, that is, if $J_0^{-1}AJ_0 = A^{-1}$. The formula for $W$ turns $J_0^{-1}AJ_0$ into $J_0^{-1}WJ_0$, and it turns $A^{-1}$ into $(1 + A)^{-1}(1 - A) = -W$. It is injective, so $J^2 = -1$ exactly if $J_0^{-1}WJ_0 = -W$. This is the condition $WJ_0 = -J_0W$.

For $v = (1 - W)u$ we have $Jv = J_0(1 + W)u$, and so
$$ \omega_0(v, Jv) = \langle (1 - W)u, (1 + W)u \rangle = |u|^2 - |Wu|^2 . $$ {#eq:slin-cayley-identity}
The vector $v$ runs through all of $\mathbb{R}^{2n}$ when $u$ does. So $J$ is tamed exactly if $|Wu| < |u|$ for all $u \ne 0$, and this means $\lVert W \rVert < 1$.

Conversely let $\lVert W \rVert < 1$ and $WJ_0 = -J_0W$. Then $1 - W$ and $1 + W$ are invertible, and so are $A = (1 + W)(1 - W)^{-1}$ and $A + 1 = 2(1 - W)^{-1}$. By the two steps above $J = J_0A$ is a tamed structure, and its transform is $W$. Both maps are given by rational formulas, so they are continuous.

Finally $\omega_0(v, Jw) = \omega_0(v, J_0Aw) = \langle v, Aw \rangle$. So $g_J$ is symmetric exactly if $A$ is symmetric. By @eq:slin-cayley-a this holds exactly if $W$ is symmetric.
:::

::: corollary cor:slin-contractible (Contractible sets of structures) {lean="none: follows from the theorem in the text"}
The set of the tamed structures on $(V, \omega)$ and the set of the compatible ones are contractible. In particular they are not empty.
:::

::: proof
A symplectic basis reduces the claim to $(\mathbb{R}^{2n}, \omega_0)$. Both sets of matrices $W$ in @thm:slin-cayley contain $0$, which belongs to $J_0$. If $W$ is in one of them, then $(1 - t)W$ is in the same set for $0 \le t \le 1$. The map $(W, t) \mapsto (1 - t)W$ is continuous and shrinks the set to the point $0$.
:::

A real matrix $W$ with $WJ_0 = -J_0W$ has the form $Wz = C\bar z$ with a complex $n \times n$ matrix $C$, and $W$ is symmetric exactly if $C$ is. So the tamed structures form a manifold of dimension $2n^2$, and the compatible ones a manifold of dimension $n(n + 1)$. For $n = 1$ both are the same, and @fig:slin-cayley shows them.

::: example ex:slin-plane-structures (Structures of the plane)
Let $n = 1$ and $Je_1 = (a, c)$ with $e_1 = (1, 0)$. Then $\omega_0(e_1, Je_1) = c$, and each tamed structure has $c > 0$. From $J^2 = -1$ we get $J = \begin{pmatrix} a & -(1 + a^2)/c \\ c & -a \end{pmatrix}$. Put $\sigma = (i - a)/c$, a point in the upper half plane. The function $q + \sigma p$ satisfies $f(Jv) = if(v)$, so it is the complex coordinate of $J$. The matrix $W$ is $z \mapsto w\bar z$ with
$$ w = \frac{i - \sigma}{i + \sigma} . $$ {#eq:slin-half-plane}
This maps the half plane onto the unit disc and $i$ to $0$. The structure $J_0$ belongs to $\sigma = i$ and $w = 0$. If $a = 0$ and $c \to 0$, then $w = \frac{c - 1}{c + 1} \to -1$, and $J$ has no limit.
:::

::: figure fig:slin-cayley {fig=g16-slin-cayley width=0.95}
The tamed complex structures of the plane in two pictures. (a) The upper half plane of the numbers $\sigma$. (b) The unit disc of the numbers $w$ in @eq:slin-half-plane. The colored curves of the two pictures correspond, and the marked point is $J_0$.
:::

## From an inner product to a structure

A second route starts from an inner product $g$ on $V$. It is useful on a manifold, where a Riemannian metric is easy to find.

::: proposition prop:slin-polar-structure (Structure from an inner product) {lean="none: Mathlib has no compatible complex structures"}
Let $g$ be an inner product on $(V, \omega)$, and let $A$ be the linear map with $\omega(v, w) = g(Av, w)$. Then $A$ is invertible and skew for $g$, and
$$ J = A(-A^2)^{-1/2} $$ {#eq:slin-polar-structure}
is a complex structure compatible with $\omega$. It depends smoothly on $g$. If $P \colon V \to V'$ is a symplectic isomorphism and $g = P^*g'$, then the structures satisfy $J = P^{-1}J'P$. If $g = g_K$ for a compatible structure $K$, then $J = K$.
:::

::: proof
We have $g(Av, w) = \omega(v, w) = -\omega(w, v) = -g(v, Aw)$, so $A$ is skew. It is injective because $\omega$ is not degenerate. Then $g(-A^2v, v) = g(Av, Av) > 0$ for $v \ne 0$, so $-A^2$ is positive for $g$ and has a positive square root $R$ by @thm:spec-square-root. The map $A$ sends each eigenspace of $-A^2$ to itself, and $R$ is a number on this space. So $A$ and $R$ commute, and $J = AR^{-1}$ satisfies $J^2 = A^2R^{-2} = -1$. As a product of a skew map and a symmetric map that commute, $J$ is skew for $g$. This gives
$$ \omega(v, Jw) = g(Av, Jw) = -g(JAv, w) = g(Rv, w) , $$ {#eq:slin-polar-metric}
since $JA = A^2R^{-1} = -R$. The right side is an inner product, so $J$ is compatible.

For the smooth dependence we show first that $H \mapsto H^{1/2}$ is smooth on the open set of the positive symmetric matrices. It is the inverse of the bijection $H \mapsto H^2$ of this set. The derivative of this bijection at $H$ is $X \mapsto HX + XH$. Suppose that $HX + XH = 0$ and $Hx = hx$. Then $H(Xx) = -hXx$, and $-h$ is not an eigenvalue of $H$, so $Xx = 0$. The eigenvectors of $H$ span the space, so $X = 0$. By @thm:inverse-function the square root is smooth. Now choose a basis of $V$ and let $G$ be the matrix of $g$. Then $A$ is a smooth function of $G$. The matrix $B = G^{1/2}AG^{-1/2}$ is skew, and $R = G^{-1/2}(-B^2)^{1/2}G^{1/2}$. So $R$ and $J$ are smooth functions of $G$.

The construction uses only $\omega$ and $g$, so a symplectic isomorphism carries it along. If $g = g_K$, then $g(Kv, w) = \omega(Kv, Kw) = \omega(v, w)$. So $A = K$ and $-A^2 = 1$, and $J = K$.
:::

The inner products on $V$ form a convex set, and this proposition maps it onto the compatible structures. This gives a second proof that the compatible structures form a contractible set, by the homotopy that sends $J$ and $t$ to the structure of $(1 - t)g_J + tg_0$ with a fixed $g_0$.

::: check chk:slin-compatible
1. Which of $J_0$, $-J_0$ and $\begin{pmatrix} 0 & -4 \\ \frac14 & 0 \end{pmatrix}$ are compatible with $\omega_0$ on $\mathbb{R}^2$?
2. Find $w$ for the structure with $Je_1 = 3e_2$, where $e_2 = (0, 1)$.
3. For $g = 4dq^2 + dp^2$ on $\mathbb{R}^2$ find $A$ and $J$ in @eq:slin-polar-structure.
:::
