---
title: R-matrices
---

The flip $V \otimes W \to W \otimes V$ is a map of modules over a bialgebra $A$ for all $V$ and $W$ only if $\Delta$ is cocommutative. If it is not, we can act with an element of $A \otimes A$ before we flip. Which elements give a braiding?

## From elements to braidings

Let $\tau$ be the flip of vector spaces. For $R = \sum_i a_i \otimes b_i \in A \otimes A$ put
$$ R_{12} = R \otimes 1 , \qquad R_{23} = 1 \otimes R , \qquad R_{13} = \sum_i a_i \otimes 1 \otimes b_i , \qquad R_{21} = \sum_i b_i \otimes a_i . $$
Let $\Delta^{\mathrm{op}} = \tau \circ \Delta$ be the *opposite coproduct*.

::: definition def:rphf-quasitriangular (Quasitriangular bialgebra)
Let $A$ be a bialgebra over $K$. A **universal R-matrix** for $A$ is an invertible element $R$ of the algebra $A \otimes A$ with
$$ R \, \Delta(a) = \Delta^{\mathrm{op}}(a) \, R \qquad (a \in A) , $$ {#eq:rphf-r-intertwiner}
$$ (\Delta \otimes 1)(R) = R_{13} R_{23} , \qquad (1 \otimes \Delta)(R) = R_{13} R_{12} . $$ {#eq:rphf-r-hexagons}
A **quasitriangular Hopf algebra** is a Hopf algebra with a universal R-matrix. If also $R_{21} R = 1$, then it is *triangular*.
:::

If $A$ is cocommutative, then $R = 1 \otimes 1$ is a universal R-matrix. The first equation says that $v \otimes w \mapsto \tau(R(v \otimes w))$ is a map of modules. The other two are the hexagons (@fig:rphf-r-matrix).

::: theorem thm:rphf-braidings (Braidings are R-matrices)
Let $A$ be a bialgebra over $K$. The formula
$$ c_{V, W}(v \otimes w) = \tau(R (v \otimes w)) $$ {#eq:rphf-r-braiding}
gives a one to one correspondence between the universal R-matrices for $A$ and the braidings of the monoidal category $\mathsf{Mod}_A$ of all left $A$-modules. The braiding is a symmetry if and only if $R_{21} R = 1$.
:::

::: proof
*From a braiding to $R$.* Let $c$ be a braiding and put $R = \tau(c_{A, A}(1 \otimes 1)) \in A \otimes A$. For $v \in V$ and $w \in W$ the maps $r_v \colon A \to V$, $b \mapsto bv$, and $r_w$ are maps of modules. By naturality
$$ c_{V, W}(v \otimes w) = (r_w \otimes r_v)(c_{A, A}(1 \otimes 1)) = (r_w \otimes r_v)(\tau(R)) = \tau(R (v \otimes w)) . $$
So $c$ is given by @eq:rphf-r-braiding, and $R$ is determined by $c$.

*The equations.* Let $R$ be any element of $A \otimes A$, and define $c$ by @eq:rphf-r-braiding. It is natural, since maps of modules commute with the action of $A \otimes A$. We compare the two sides of each axiom.

1. The map $c_{V, W}$ is one of modules exactly if $\tau(R \, \Delta(a) (v \otimes w)) = \Delta(a) \, \tau(R (v \otimes w))$. The right side is $\tau(\Delta^{\mathrm{op}}(a) R (v \otimes w))$. For $V = W = A$ and $v = w = 1$ we get @eq:rphf-r-intertwiner, and this equation is enough for all $V$ and $W$.
2. If $R$ is invertible, then $c_{V, W}$ has the inverse $w \otimes v \mapsto R^{-1} (v \otimes w)$. Conversely let all $c_{V, W}$ be isomorphisms of modules. The inverses are natural. So with $R' = c_{A, A}^{-1}(1 \otimes 1)$ we get $c_{V, W}^{-1}(w \otimes v) = R' (v \otimes w)$, as in the first step. The two composites at $1 \otimes 1$ give $R' R = 1$ and $R R' = 1$.
3. The first hexagon of @eq:brcr-hexagons is $c_{U, V \otimes W} = (1 \otimes c_{U, W}) (c_{U, V} \otimes 1)$. Take $u \otimes v \otimes w$. The left side acts with $(1 \otimes \Delta)(R)$ and then moves $u$ to the last place. The right side acts with $R_{12}$, moves $u$ over $v$, acts with $R$ on the factors $u$ and $w$, and moves $u$ over $w$. If we do all moves at the end, this is the action of $R_{13} R_{12}$ and then the same move. For $u = v = w = 1$ in $A$ we see that the hexagon is equivalent to $(1 \otimes \Delta)(R) = R_{13} R_{12}$.
4. The second hexagon is $c_{U \otimes V, W} = (c_{U, W} \otimes 1) (1 \otimes c_{V, W})$. Here $R_{23}$ acts first and then $R_{13}$. So it is equivalent to $(\Delta \otimes 1)(R) = R_{13} R_{23}$.

So the elements $R$ for which $c$ is a braiding are the universal R-matrices.

*Symmetry.* We have $c_{W, V}(c_{V, W}(v \otimes w)) = \tau(R \, \tau(R (v \otimes w))) = R_{21} R (v \otimes w)$. This is $v \otimes w$ for all $V$, $W$, $v$, $w$ exactly if $R_{21} R = 1$.
:::

::: figure fig:rphf-r-matrix {fig=f14-rphf-r-matrix width=0.95}
Left: the braiding as the action of $R$ followed by the flip of vector spaces. Right: the hexagon $(1 \otimes \Delta)(R) = R_{13} R_{12}$. The strand of $U$ meets $V \otimes W$ with one box, or first $V$ and then $W$.
:::

::: corollary cor:rphf-yang-baxter (The equation of Yang and Baxter)
Let $R$ be a universal R-matrix for a bialgebra $A$. Then
$$ R_{12} R_{13} R_{23} = R_{23} R_{13} R_{12} . $$ {#eq:rphf-yang-baxter}
For each $A$-module $V$ the group $B_n$ acts on $V^{\otimes n}$ by maps of modules, where $s_i$ acts as $c_{V, V}$ on the factors $i$ and $i + 1$.
:::

::: proof
By @eq:rphf-r-intertwiner and @eq:rphf-r-hexagons, $R_{12} R_{13} R_{23} = R_{12} (\Delta \otimes 1)(R) = (\Delta^{\mathrm{op}} \otimes 1)(R) R_{12}$. If we exchange the first two factors in $(\Delta \otimes 1)(R) = R_{13} R_{23}$, we get $(\Delta^{\mathrm{op}} \otimes 1)(R) = R_{23} R_{13}$. For the second claim let $c$ be the braiding of @thm:rphf-braidings. We check the relations @eq:brcr-braid-relations. The first one is @thm:brcr-yang-baxter for three copies of $V$. If $|i - j| \geq 2$, then $s_i$ and $s_j$ act on different factors, so they commute.
:::

So each quasitriangular Hopf algebra gives a representation of the [[braid-group|braid group]] on each $V^{\otimes n}$. If $R_{21} R = 1$, then it is a representation of the symmetric group. Drinfeld introduced quasitriangular Hopf algebras in his work on quantum groups [@etingof2015].

## Examples

::: proposition prop:rphf-super (Super vector spaces from the group algebra)
Let the characteristic of $K$ be different from 2. The algebra $K[\mathbb{Z}/2]$ with the generator $g$ has the universal R-matrix
$$ R = \tfrac{1}{2} (1 \otimes 1 + 1 \otimes g + g \otimes 1 - g \otimes g) , $$ {#eq:rphf-super}
and $R_{21} R = 1$. The category $\mathsf{Mod}_{K[\mathbb{Z}/2]}$ with its braiding is the category $\mathsf{sVect}_K$ of [[super-vector-space|super vector spaces]].
:::

::: proof
A module $V$ is the sum of the spaces $V_0$ and $V_1$, on which $g$ acts by $1$ and $-1$. This is the grading of a super vector space, and the tensor product adds the degrees. On $V_i \otimes W_j$ the element $R$ acts by the number
$$ \tfrac{1}{2} (1 + (-1)^j + (-1)^i - (-1)^{i + j}) = (-1)^{ij} . $$
So @eq:rphf-r-braiding is $v \otimes w \mapsto (-1)^{ij} w \otimes v$, the symmetry of @def:brcr-super. By @thm:rphf-braidings $R$ is a universal R-matrix with $R_{21} R = 1$.
:::

For two odd lines the braiding is $-1$ times the flip. The same Hopf algebra also has $R = 1 \otimes 1$ with the flip. So the braiding is an extra structure, and the algebra does not determine it. @exr:rphf-z2-matrices shows that there are no others.

An R-matrix need not exist. If $K^G$ has one for a finite group $G$, then $V \otimes W \cong W \otimes V$ for all $G$-graded spaces, so $G$ is abelian. For Sweedler's algebra the element @eq:rphf-super is still a universal R-matrix, but it is not the only one. @exr:rphf-sweedler-r finds a family with one parameter.

::: check chk:rphf-r-matrices
1. Apply $\varepsilon$ to the first factor of $(\Delta \otimes 1)(R) = R_{13} R_{23}$. What do you get for $(\varepsilon \otimes 1)(R)$?
2. Let $A$ be commutative with a universal R-matrix. What follows for $\Delta$?
3. For which of the two R-matrices of $K[\mathbb{Z}/2]$ does the transposition of $S_2$ act on $K_- \otimes K_-$ by $1$? Here $g$ acts on the line $K_-$ by $-1$.
:::
