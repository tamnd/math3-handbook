---
title: Semidirect products
---

A3 built the [[semidirect-product|semidirect product]] of two abstract groups. New here are the smooth version, its Lie algebra, and four groups that return in the whole book.

A motion of the plane is $x \mapsto Rx + b$ with $R \in O(2)$ and $b \in \mathbb{R}^2$. First $x \mapsto R'x + b'$ and then $x \mapsto Rx + b$ gives $x \mapsto RR'x + (b + Rb')$. The rotations act on the translations (@fig:gliea-semidirect).

::: definition def:gliea-semidirect (Semidirect product of Lie groups) {lean="none: Mathlib has the semidirect product of groups, but not of Lie groups"}
Let $N$ and $H$ be Lie groups. For each $h \in H$ let $\alpha_h$ be an automorphism of $N$, with $\alpha_{hh'} = \alpha_h \circ \alpha_{h'}$, such that $(h, n) \mapsto \alpha_h(n)$ is smooth. The **semidirect product of Lie groups** $N \rtimes H$ is the manifold $N \times H$ with the product
$$ (n, h)(n', h') = \big( n \, \alpha_h(n'), \, hh' \big) . $$ {#eq:gliea-semidirect}
:::

A3 checked the group laws (@thm:sdp-semidirect-group). The product is smooth, and so is $(n, h)^{-1} = (\alpha_{h^{-1}}(n^{-1}), h^{-1})$. The elements $(n, e)$ form a closed normal subgroup, the elements $(e, h)$ a closed subgroup, and
$$ (e, h)(n, e)(e, h)^{-1} = (\alpha_h(n), e) . $$ {#eq:gliea-conjugation}

::: figure fig:gliea-semidirect {fig=g12-gliea-semidirect width=0.95}
Two motions of the plane as pairs $(b, R)$, and their product. A flag at the origin marks the identity. The motion $(b, R)$ turns it by $R$ and then moves its foot to $b$. The product $(b, R)(b', R')$ moves the foot to $b + Rb'$: the second translation is turned by $R$.
:::

The differentials $a_h = d(\alpha_h)_e$ are automorphisms of the Lie algebra $\mathfrak{n}$ of $N$, and $a_{hh'} = a_h a_{h'}$. The map $h \mapsto a_hY$ is smooth: $a_hY$ is the value of the differential of $(h, n) \mapsto \alpha_h(n)$ at the vector $(0, Y)$ over $(h, e)$ (@prop:tgt-global-differential). So $a \colon H \to GL(\mathfrak{n})$ is a homomorphism of Lie groups. Let $\delta = da_e \colon \mathfrak{h} \to \mathfrak{gl}(\mathfrak{n})$.

::: proposition prop:gliea-semidirect-algebra (The Lie algebra of a semidirect product) {lean="none: Mathlib has no semidirect product of Lie algebras"}
Each $\delta(A)$ is a [[lie-derivation|derivation]] of $\mathfrak{n}$. The Lie algebra of $N \rtimes H$ is $\mathfrak{n} \oplus \mathfrak{h}$ with the bracket
$$ [(X, A), (Y, B)] = \big( [X, Y] + \delta(A)Y - \delta(B)X, \; [A, B] \big) . $$ {#eq:gliea-semidirect-bracket}
:::

::: proof
Put $h = \exp(tA)$ in $a_h[X, Y] = [a_hX, a_hY]$. The derivative at $t = 0$ is $\delta(A)[X, Y] = [\delta(A)X, Y] + [X, \delta(A)Y]$. So $\delta(A)$ is a derivation.

The inclusions $n \mapsto (n, e)$ and $h \mapsto (e, h)$ are homomorphisms. So the formula holds if $A = B = 0$ or $X = Y = 0$. It remains to show that $[(0, A), (Y, 0)] = (\delta(A)Y, 0)$.

We compute left-invariant fields at $(n, h)$. Since $(n, h)(e, \exp tA) = (n, h\exp tA)$, the field of $(0, A)$ is $(0, A^L)$. Since $(n, h)(\exp tY, e) = (n\alpha_h(\exp tY), h)$, the field of $(Y, 0)$ is $\big( (a_hY)^L(n), 0 \big)$. Choose a basis $Y_i$ of $\mathfrak{n}$ and write $a_hY = \sum_i c_i(h) Y_i$. Then the second field is $\sum_i c_i(h) W_i$, where $W_i$ is the field $(Y_i^L(n), 0)$. The field $(0, A^L)$ and $W_i$ act on different factors, so their bracket is $0$ by @eq:vff-bracket-coordinates. By part 3 of @thm:vff-bracket-jacobi the bracket of $(0, A^L)$ and $\sum_i c_iW_i$ is $\sum_i (A^Lc_i) W_i$. At $(e, e)$ this is
$$ \sum_i \frac{d}{dt}\Big|_{t=0} c_i(\exp tA) \, Y_i = \frac{d}{dt}\Big|_{t=0} a_{\exp tA}Y = \delta(A)Y . $$
:::

If $N$ is a vector space $V$ and $H$ acts by a homomorphism $H \to GL(V)$, then $\alpha_h$ is linear, $\mathfrak{n} = V$ has the bracket $0$, and $\delta(A)$ is the action of $A$ on $V$.

## Four groups

**Motions of $\mathbb{R}^n$.** $E(n) = \mathbb{R}^n \rtimes O(n)$ has the dimension $n + n(n-1)/2$. It is the group of all maps of $\mathbb{R}^n$ that preserve distances: such a map with $f(0) = 0$ preserves scalar products, so it takes $\sum x_ie_i$ to $\sum x_if(e_i)$ and is orthogonal. For $n = 2$ let $P_1, P_2$ be the translations and $\Theta$ the generator of the rotations. Then $[\Theta, P_1] = P_2$, $[\Theta, P_2] = -P_1$ and $[P_1, P_2] = 0$.

**The maps $x \mapsto ax + b$ with $a > 0$.** This is $\mathbb{R} \rtimes \mathbb{R}_{>0}$, where $a$ acts on $\mathbb{R}$ as the product by $a$. We write $(a, b)$ with the scale first, as in G4, where $(a, b)$ is the matrix $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$. The Lie algebra has the basis $v_1$ (scale) and $v_2$ (shift) with $[v_1, v_2] = v_2$. @fig:gliea-axb shows its fields.

::: figure fig:gliea-axb {fig=g12-gliea-axb width=1.0}
The group of the maps $ax + b$ as the half-plane $a > 0$, with $b$ to the right and $a$ upward. (a) The left-invariant fields $v_1^L = a \, \partial_a$ and $v_2^L = a \, \partial_b$ have lengths that grow with $a$. (b) The right-invariant fields are $v_1^R = a \, \partial_a + b \, \partial_b$ and $v_2^R = \partial_b$. At $e = (1, 0)$, the marked point, the two pairs agree.
:::

**The Poincaré group.** Let $\mathbb{R}^{1,3}$ be $\mathbb{R}^4$ with the form $I_{1,3}$ and the coordinates $x_0$ (time), $x_1, x_2, x_3$. The **Poincaré group** is $\mathbb{R}^{1,3} \rtimes O(1, 3)$, of dimension $4 + 6 = 10$. Some books use this name for its identity component.

**The Heisenberg group.** The **Heisenberg group** $\mathrm{Heis}$ is $\mathbb{R}^3$ with
$$ (x, y, z)(x', y', z') = (x + x', \, y + y', \, z + z' + xy') , $$ {#eq:gliea-heisenberg}
which is the product of the matrices $\begin{pmatrix} 1 & x & z \\ 0 & 1 & y \\ 0 & 0 & 1 \end{pmatrix}$. It is $\mathbb{R}^2 \rtimes \mathbb{R}$, where $x$ acts by $\alpha_x(y, z) = (y, z + xy)$. Its Lie algebra is $\mathfrak{n}_3$ of A9 (@def:lalg-heisenberg), with $[x, y] = z$ for the three basis vectors.

::: example ex:gliea-poincare (A boost and a translation)
Let $P_0, \dots, P_3$ be the translations along the axes of $\mathbb{R}^{1,3}$. The boost $B_s$ has the entries $\cosh s$ on the diagonal and $\sinh s$ off it in the coordinates $x_0, x_1$. Its generator $K_1$ takes $e_0$ to $e_1$ and $e_1$ to $e_0$. So @eq:gliea-semidirect-bracket gives
$$ [K_1, P_1] = P_0 , \qquad [K_1, P_0] = P_1 . $$
Let $T_c$ be the translation by $c$. In the group, @eq:gliea-conjugation gives $B_sT_{e_1}B_s^{-1} = T_c$ with $c = (\sinh s, \cosh s, 0, 0)$. The boost turns a shift in space into one with a part in time. In physics $P_1$ stands for the momentum along $x_1$ and $P_0$ for the energy. So the bracket of a boost with the momentum gives the energy.
:::

::: check chk:gliea-semidirect
1. Find $(b, R)^{-1}$ in $E(n)$.
2. For which actions $\alpha$ is $N \rtimes H$ the product $N \times H$ of groups with the identity as isomorphism?
3. Use @eq:gliea-semidirect-bracket to compute $[(b, A), (b', A')]$ in the Lie algebra of $E(n)$.
:::
