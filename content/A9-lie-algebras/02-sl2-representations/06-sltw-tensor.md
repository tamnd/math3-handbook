---
title: Tensor products
---

## The weights of a tensor product

By @prop:lalg-new-modules the [[tensor-product|tensor product]] of two modules is a module, with $z(v \otimes w) = zv \otimes w + v \otimes zw$ for $z \in \mathfrak{sl}_2$. If $hv = \lambda v$ and $hw = \mu w$, then
$$ h(v \otimes w) = (\lambda + \mu)\, v \otimes w . $$ {#eq:sltw-tensor-weight}
So weights add. In $V(m) \otimes V(n)$ let $v_0, \dots, v_m$ and $w_0, \dots, w_n$ be the standard bases. The vectors $v_i \otimes w_j$ form a basis of weight vectors, and the weight of $v_i \otimes w_j$ is $m - 2i + n - 2j$. On a grid with $i$ down and $j$ across, the weight is constant on the lines where $i + j$ is constant (@fig:sltw-tensor-grid).

::: figure fig:sltw-tensor-grid {fig=a9-sltw-tensor-grid width=0.85}
The weights of $V(3) \otimes V(2)$. The cell in row $i$ and column $j$ holds the weight $5 - 2(i + j)$ of $v_i \otimes w_j$. The lines join cells of equal weight. The weights $5, 3, 1, -1, -3, -5$ have the multiplicities $1, 2, 3, 3, 2, 1$, as the dots show.
:::

By @prop:sltw-complete-reducibility, proved in Section 2.7 without this section, the module is a direct sum of irreducible modules. From the figure and @eq:sltw-multiplicity we can read off $a_5 = 1$, $a_3 = 2 - 1 = 1$ and $a_1 = 3 - 2 = 1$. So $V(3) \otimes V(2) = V(5) \oplus V(3) \oplus V(1)$, with the dimensions $12 = 6 + 4 + 2$. We write $=$ for an isomorphism of modules here, as is usual in such formulas.

::: theorem thm:sltw-clebsch-gordan (Clebsch-Gordan formula) {lean="none: needs tensor products of the modules V(m) and complete reducibility, which Mathlib does not have for sl2"}
Let $m \ge n \ge 0$ be integers. As modules over $\mathfrak{sl}_2(\mathbb{C})$,
$$ V(m) \otimes V(n) \cong V(m + n) \oplus V(m + n - 2) \oplus \dots \oplus V(m - n) . $$ {#eq:sltw-clebsch-gordan}
There are $n + 1$ summands, one $V(k)$ for each $k = m + n - 2s$ with $0 \le s \le n$.
:::

This is the **Clebsch-Gordan formula**. Since $V(m) \otimes V(n) \cong V(n) \otimes V(m)$ by $v \otimes w \mapsto w \otimes v$, for $m < n$ the last summand is $V(n - m)$. So in general it is $V(\lvert m - n \rvert)$.

::: proof
By @prop:sltw-complete-reducibility, which Section 2.7 proves without this section, the module is a direct sum of irreducible modules. So it is enough to find its multiplicities. All weights have the form $m + n - 2s$ with $0 \le s \le m + n$, and the multiplicity of this weight is the number of pairs $(i, j)$ with $i + j = s$, $0 \le i \le m$ and $0 \le j \le n$.

Let $0 \le 2s \le m + n$. If $s \le n$, then $s \le m$ too, and $j$ can be each of $0, \dots, s$. This gives $s + 1$ pairs. If $n < s$, then $s \le (m + n)/2 \le m$, and $j$ can be each of $0, \dots, n$. This gives $n + 1$ pairs.

Put $k = m + n - 2s \ge 0$. By @eq:sltw-multiplicity the number of summands $V(k)$ is the multiplicity for $s$ minus the multiplicity for $s - 1$. It is $(s + 1) - s = 1$ for $0 \le s \le n$, and $(n + 1) - (n + 1) = 0$ for $s > n$. The values $s = 0, \dots, n$ give $k = m + n, m + n - 2, \dots, m - n$.
:::

The hooks in @fig:sltw-clebsch-gordan prove the count again by a picture: the outer hook goes along the first row and down the last column. It has $m + n + 1$ cells, and what remains is the grid for $V(m - 1) \otimes V(n - 1)$. But a hook need not span a submodule. For example $f(v_0 \otimes w_0) = v_1 \otimes w_0 + v_0 \otimes w_1$ is not in the span of the first row and the last column. @exr:sltw-clebsch-gordan-vectors finds vectors that generate the summands.

::: figure fig:sltw-clebsch-gordan {fig=a9-sltw-clebsch-gordan width=0.9}
The grid of @fig:sltw-tensor-grid cut into hooks. The outer hook runs through the weights $5, 3, 1, -1, -3, -5$ of $V(5)$, the next one through $3, 1, -1, -3$, and the last one through $1, -1$. On the right each hook is a string.
:::

::: example ex:sltw-small-tensors (Small tensor products)
The formula gives $V(1) \otimes V(1) = V(2) \oplus V(0)$, with the dimensions $4 = 3 + 1$. By @ex:sltw-primitive-adjoint the primitive vectors are $x \otimes x$ and $x \otimes y - y \otimes x$. The summand $V(2)$ has the basis $x \otimes x$, $x \otimes y + y \otimes x$, $y \otimes y$, the symmetric tensors. The summand $V(0)$ is spanned by the antisymmetric tensor.

For three factors we apply the formula twice. Since $V(2) \otimes V(2) = V(4) \oplus V(2) \oplus V(0)$,
$$ \begin{aligned} V(2) \otimes V(2) \otimes V(1) &= (V(4) \otimes V(1)) \oplus (V(2) \otimes V(1)) \oplus (V(0) \otimes V(1)) \\ &= V(5) \oplus V(3) \oplus V(3) \oplus V(1) \oplus V(1) . \end{aligned} $$
The dimension is $3 \cdot 3 \cdot 2 = 18 = 6 + 4 + 4 + 2 + 2$.
:::

## Symmetric powers

Let $V$ be a module over $\mathfrak{sl}_2$, and let $k \ge 0$. On the [[symmetric-power|symmetric power]] $S^kV$ of @def:wedge-symmetric-power put
$$ z(u_1 u_2 \cdots u_k) = \sum_{i=1}^{k} u_1 \cdots (zu_i) \cdots u_k \qquad (z \in \mathfrak{sl}_2,\ u_i \in V) . $$ {#eq:sltw-symmetric-action}
The right side is linear in each $u_i$ and does not change when the $u_i$ are permuted, so it defines a linear operator on $S^kV$. In $z(z'(u_1 \cdots u_k))$ the terms where $z$ and $z'$ act on different factors are symmetric in $z$ and $z'$, so they cancel in $zz' - z'z$. The terms where both act on $u_i$ give $[z, z']u_i$. So $S^kV$ is a module. The same rule with $u_1 \wedge \dots \wedge u_k$ is $0$ when two factors are equal, since $zu \wedge u + u \wedge zu = 0$, and it makes the [[exterior-power|exterior power]] $\Lambda^kV$ a module.

::: proposition prop:sltw-symmetric-powers (Symmetric powers of $V(1)$) {lean="none: needs symmetric powers as modules of sl2 and the classification of its modules; Mathlib has neither"}
For every $k \ge 0$, $S^kV(1) \cong V(k)$ as modules over $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: proof
$V(1)$ has the basis $x, y$ with the action @eq:sltw-on-xy. By @thm:wedge-symmetric-basis, $S^kV(1)$ is isomorphic to the space of homogeneous polynomials of degree $k$ in $x$ and $y$, where the product $u_1 \cdots u_k$ goes to the product of the polynomials. Under this isomorphism @eq:sltw-symmetric-action is the product rule. So $e$, $h$ and $f$ act as the derivations with the values @eq:sltw-on-xy on $x$ and $y$. These are the operators @eq:sltw-operators, and the space with these operators is $V(k)$ by @def:sltw-irreducible-module.
:::

A symmetric power of another module need not be irreducible: $S^2V(2) = V(4) \oplus V(0)$, by @exr:sltw-square-of-v2.

::: check chk:sltw-tensor
1. Decompose $V(4) \otimes V(1)$ and check the dimension.
2. How many summands does $V(7) \otimes V(3)$ have, and which one is the smallest?
3. Which $V(k)$ occur in $V(1) \otimes V(1) \otimes V(1)$, and how often?
:::
