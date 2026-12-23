---
title: The Chevalley-Eilenberg complex
---

## Invariants and their derived functors

Let $\mathfrak{g}$ be a Lie algebra of finite dimension $n$, and let $M$ be a $\mathfrak{g}$-module. The *invariants* of $M$ are
$$ M^{\mathfrak{g}} = \{m \in M : xm = 0 \text{ for all } x \in \mathfrak{g}\} = \operatorname{Hom}_{U(\mathfrak{g})}(k, M) . $$ {#eq:lieh-invariants}
The functor $M \mapsto M^{\mathfrak{g}}$ is left exact.

::: definition def:lieh-cohomology (Lie algebra cohomology) {lean="none: Mathlib has the Chevalley Eilenberg cochains in low degrees, but not Lie algebra cohomology in all degrees as Ext"}
The **Lie algebra cohomology** of $\mathfrak{g}$ with values in $M$ is $H^q(\mathfrak{g}, M) = \operatorname{Ext}^q_{U(\mathfrak{g})}(k, M)$ for $q \geq 0$, the right derived functors of the invariants.
:::

To compute it we need a projective resolution of $k$ over $U = U(\mathfrak{g})$. If $\mathfrak{g}$ is abelian with the basis $x_1, \dots, x_n$, then $U = k[x_1, \dots, x_n]$, and the Koszul complex $U \otimes \Lambda^\bullet(\mathfrak{g})$ is a free resolution (@thm:exto-koszul-regular). For a general $\mathfrak{g}$ one correction is enough. Put $V_q = U \otimes_k \Lambda^q(\mathfrak{g})$ and
$$ \begin{aligned} d(u \otimes x_1 \wedge \dots \wedge x_q) = {} & \sum_{i} (-1)^{i+1} ux_i \otimes x_1 \wedge \dots \widehat{x_i} \dots \wedge x_q \\ & + \sum_{i<j} (-1)^{i+j} u \otimes [x_i, x_j] \wedge x_1 \wedge \dots \widehat{x_i} \dots \widehat{x_j} \dots \wedge x_q . \end{aligned} $$ {#eq:lieh-ce-d}
The hat means that the factor is left out. If two neighbors $x_i$ and $x_{i+1}$ are equal, then the terms on the right are $0$ or cancel in pairs, so $d$ is well defined on $\Lambda^q(\mathfrak{g})$. It is a homomorphism of left $U$-modules. @fig:lieh-complex shows the terms for $n = 3$.

::: figure fig:lieh-complex {fig=a10-lieh-complex width=0.95}
The complex for a Lie algebra with the basis $x, y, z$. Each arrow takes one factor out of the exterior product and puts it into $U$. The dashed arrow is the correction by the bracket $[x, y] = z$. The other brackets are $0$.
:::

::: lemma lem:lieh-homotopy (Two operators) {lean="none: the statement uses Lie algebra cohomology as Ext over the enveloping algebra, which Mathlib does not have"}
For $y \in \mathfrak{g}$ let $e_y(u \otimes \omega) = u \otimes y \wedge \omega$ and $L_y(u \otimes \omega) = uy \otimes \omega - u \otimes \operatorname{ad}_y\omega$, where $\operatorname{ad}_y(x_1 \wedge \dots \wedge x_q) = \sum_j x_1 \wedge \dots \wedge [y, x_j] \wedge \dots \wedge x_q$. Then
$$ de_y + e_yd = L_y, \qquad dL_y = L_yd, \qquad d^2 = 0 . $$ {#eq:lieh-cartan}
:::

::: proof
In $d(u \otimes y \wedge \omega)$ the factor $y$ stands first. The term that moves it to $U$ is $uy \otimes \omega$. The terms with a bracket $[y, x_j]$ have the sign $(-1)^{1 + (j+1)} = (-1)^j$, and they add up to $-u \otimes \operatorname{ad}_y\omega$. In all other terms $y$ stays, and each index is one larger than in $d(u \otimes \omega)$. The signs of the first sum change, but there is no change in $(-1)^{i+j}$. In these last terms $[x_i, x_j]$ stands before $y$, and to move $y$ to the front gives $-1$ again. So they add up to $-e_yd(u \otimes \omega)$. This is the first equation.

A direct computation, with the Jacobi identity for the second one, gives
$$ L_ye_z - e_zL_y = -e_{[y,z]}, \qquad L_yL_z - L_zL_y = -L_{[y,z]} . $$ {#eq:lieh-operators}
Put $D = dL_y - L_yd$. It is $0$ on $V_0$. By the first equation and @eq:lieh-operators
$$ \begin{aligned} De_z &= d(e_zL_y - e_{[y,z]}) - L_y(L_z - e_zd) \\ &= (L_z - e_zd)L_y - L_{[y,z]} + e_{[y,z]}d - L_yL_z + (e_zL_y - e_{[y,z]})d \\ &= (L_zL_y - L_yL_z - L_{[y,z]}) - e_z(dL_y - L_yd) = -e_zD . \end{aligned} $$
The elements $e_z(u \otimes \omega)$ span $V_{q+1}$, so $D = 0$ on all $V_q$ by induction on $q$. Then
$$ d^2e_y = d(L_y - e_yd) = L_yd - (L_y - e_yd)d = e_yd^2 , $$
and $d^2 = 0$ follows by the same induction, since $d^2 = 0$ on $V_0$.
:::

::: theorem thm:lieh-resolution (Chevalley-Eilenberg resolution) {lean="none: the statement uses Lie algebra cohomology as Ext over the enveloping algebra, which Mathlib does not have"}
The complex $0 \to V_n \xrightarrow{d} \cdots \xrightarrow{d} V_1 \xrightarrow{d} V_0 \xrightarrow{\varepsilon} k \to 0$ is exact. So $V$ is a resolution of $k$ by free $U(\mathfrak{g})$-modules of finite rank.
:::

::: proof
Let $F_pV$ be the subcomplex with the terms $F_{p-q} \otimes \Lambda^q(\mathfrak{g})$ in degree $q$, where $F_p \subseteq U$ is as in @eq:lieh-graded. In $F_pV/F_{p-1}V$ the second sum of @eq:lieh-ce-d is $0$, because it does not raise the degree in $U$. By @eq:lieh-graded the direct sum of the complexes $F_pV/F_{p-1}V$ is $k[x_1, \dots, x_n] \otimes \Lambda^\bullet(\mathfrak{g})$ with the differential of the Koszul complex of $x_1, \dots, x_n$. The variables are a regular sequence, so the homology is $k$ in degree $0$ (@thm:exto-koszul-regular), and this $k$ comes from $p = 0$. So $F_pV/F_{p-1}V$ is acyclic for $p \geq 1$, and $F_0V = k$. By the long exact sequence $F_{p-1}V \to F_pV$ is a quasi-isomorphism for $p \geq 1$. The complex $V$ is the union of the $F_pV$, so $k = F_0V \to V$ is a quasi-isomorphism by @prop:lexh-filtered. Hence $H_q(V) = 0$ for $q > 0$. The map $k \to H_0(V) \xrightarrow{\varepsilon} k$ is the identity, so $\varepsilon$ is an isomorphism on $H_0(V)$.
:::

## The formula for cochains

A $U$-linear map $V_q \to M$ is a linear map $\Lambda^q(\mathfrak{g}) \to M$, that is, an alternating map $f$ of $q$ variables in $\mathfrak{g}$ with values in $M$. Let $C^q(\mathfrak{g}, M)$ be the space of these maps. By @eq:lieh-ce-d the differential becomes
$$ \begin{aligned} (df)(x_1, \dots, x_{q+1}) = {} & \sum_{i} (-1)^{i+1} x_i f(\dots \widehat{x_i} \dots) \\ & + \sum_{i<j} (-1)^{i+j} f([x_i, x_j], \dots \widehat{x_i} \dots \widehat{x_j} \dots) . \end{aligned} $$ {#eq:lieh-ce}
This is the **Chevalley-Eilenberg complex** $C^\bullet(\mathfrak{g}, M)$, and its cohomology is $H^\bullet(\mathfrak{g}, M)$. As for groups, we use cochains without a sign. The map $f \mapsto \varepsilon_qf$ of @eq:exto-epsilon compares them with the cochains of Chapter 5. In low degrees, for $m \in M$ and maps $f$ of one and two variables:
$$ \begin{aligned} (dm)(x) &= xm, \\ (df)(x, y) &= x f(y) - y f(x) - f([x, y]), \\ (df)(x, y, z) &= x f(y, z) - y f(x, z) + z f(x, y) \\ &\quad - f([x, y], z) + f([x, z], y) - f([y, z], x) . \end{aligned} $$ {#eq:lieh-low}

::: corollary cor:lieh-vanishing (Vanishing above the dimension) {lean="none: the statement uses Lie algebra cohomology as Ext over the enveloping algebra, which Mathlib does not have"}
$H^q(\mathfrak{g}, M) = 0$ for $q > \dim \mathfrak{g}$. If $\dim M$ is finite, then $\dim C^q(\mathfrak{g}, M) = \binom{n}{q}\dim M$.
:::

This is @thm:talg-exterior-basis.

::: example ex:lieh-affine (The algebra of dimension 2)
Take $\mathfrak{b}$ with $[x, y] = y$, and let $k_\lambda$ be the module of dimension $1$ with $x$ acting as $\lambda \in k$ and $y$ as $0$. The complex is $k \to k^2 \to k$. For $m \in k_\lambda$ we have $(dm)(x) = \lambda m$ and $(dm)(y) = 0$. For $f \in C^1$ we have $(df)(x, y) = \lambda f(y) - f(y) = (\lambda - 1)f(y)$. So the dimensions of $H^0, H^1, H^2$ are $1, 1, 0$ for $\lambda = 0$, then $0, 1, 1$ for $\lambda = 1$, and $0, 0, 0$ for all other $\lambda$.
:::

::: algorithm alg:lieh-ce (Cohomology of a Lie algebra)
Input: the numbers $c_{ij}^l$ with $[e_i, e_j] = \sum_l c_{ij}^le_l$, the matrices of $e_1, \dots, e_n$ on $M$, and the field $\mathbb{Q}$ or $\mathbb{F}_p$. Output: $\dim H^q(\mathfrak{g}, M)$ for all $q$.

1. For each $q$ number the subsets $S \subseteq \{1, \dots, n\}$ with $q$ elements. A cochain $f$ is the list of its values $f(e_S) \in M$.
2. For each $T$ with $q + 1$ elements write $(df)(e_T)$ by @eq:lieh-ce. In the second sum write $[e_i, e_j]$ in the basis and sort each exterior product. The sign is $(-1)^r$ if $r$ elements of the rest are smaller than the new index. The term is $0$ if the rest contains that index.
3. Let $r_q$ be the rank of the matrix of $d$ on $C^q$, with $r_{-1} = 0$. Return $\binom{n}{q}\dim M - r_q - r_{q-1}$.
:::

The function `Cochains` of the package `examples/A10/lieh` does steps 1 and 2, and `Betti` does step 3.

::: check chk:lieh-complex
1. Check $d^2(1 \otimes x \wedge y) = 0$ in $V_0$.
2. Show that $df = 0$ for all $f \in C^2(\mathfrak{sl}_2, k)$.
3. Find $\dim H^n(\mathfrak{g}, k)$ for an abelian $\mathfrak{g}$ of dimension $n$.
:::
