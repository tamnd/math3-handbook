---
title: Constructions
---

The constructions of linear algebra make new representations from old ones. Let $(V, \rho)$ and $(W, \sigma)$ be representations of $G$ over $k$. The direct sum $V \oplus W$ of @sec:rgal-modules is the first construction.

## The dual

::: definition def:rgal-dual (Dual representation)
The **dual representation** of $V$ is the dual space $V^{*} = \operatorname{Hom}(V, k)$ with $(\rho^{*}(g)\alpha)(v) = \alpha(\rho(g^{-1})v)$.
:::

::: lean def:rgal-dual
:::

The inverse is needed for the order of products: $\rho^{*}(g)\rho^{*}(h)\alpha$ sends $v$ to $\alpha(\rho(h^{-1})\rho(g^{-1})v) = \alpha(\rho((gh)^{-1})v)$, so $\rho^{*}(g)\rho^{*}(h) = \rho^{*}(gh)$. As a vector space $V^{*}$ is the dual module of A6, @def:hadj-dual-module, over the field $k$. In the dual basis $e_1^{*}, \dots, e_n^{*}$, the matrix of $\rho^{*}(g)$ is $\rho(g^{-1})^{\mathsf{T}}$. Indeed, $(\rho^{*}(g)e_j^{*})(e_i) = e_j^{*}(\rho(g^{-1})e_i)$ is the entry $(j, i)$ of $\rho(g^{-1})$.

The representation $g \mapsto \omega$ of $C_3$ has the dual $g \mapsto \omega^{-1} = \omega^2$, which is not equivalent to it (@fig:rgal-dual). The real plane of the rotation through $120^\circ$ is equal to its dual, since a rotation matrix $R$ has $(R^{-1})^{\mathsf{T}} = R$.

::: figure fig:rgal-dual {fig=a8-rgal-dual width=0.95}
A representation of $C_3$ and its dual. On the left the generator acts on $\mathbb{C}$ by $\omega$, and the arrows run counterclockwise through $1, \omega, \omega^2$. On the right it acts by $\omega^2 = \omega^{-1}$, and the arrows run clockwise.
:::

## The tensor product

::: definition def:rgal-tensor (Tensor product of representations)
The **tensor product of representations** $V$ and $W$ is $V \otimes W$ with $g(v \otimes w) = \rho(g)v \otimes \sigma(g)w$. In bases, the matrix of $g$ is the Kronecker product $\rho(g) \otimes \sigma(g)$ (A2, @def:tp-kronecker).
:::

::: lean def:rgal-tensor
:::

It is a representation, since $(A \otimes B)(C \otimes D) = AC \otimes BD$. Its degree is $\dim V \cdot \dim W$, and its trace at $g$ is $\operatorname{tr}\rho(g) \cdot \operatorname{tr}\sigma(g)$, since the diagonal blocks of $A \otimes B$ are $a_{ii}B$. For example, the sign representation of $S_3$ tensored with the plane of the triangle has the matrices $\operatorname{sgn}(g)\rho(g)$.

## Linear maps

The **representation on a Hom space** $\operatorname{Hom}(V, W)$ is $(gf)(v) = \sigma(g)f(\rho(g^{-1})v)$, that is, $gf = \sigma(g) f \rho(g)^{-1}$. It is a representation by the same computation as for the dual, which is the case $W = k$ with the trivial action.

::: proposition prop:rgal-dual-tensor-hom (Hom as a tensor product)
The map $\Phi: V^{*} \otimes W \to \operatorname{Hom}(V, W)$ with $\Phi(\alpha \otimes w)(v) = \alpha(v)w$ is an equivalence of representations.
:::

::: proof
By A2, @thm:tp-hom, $\Phi$ is a linear isomorphism. It remains to show that it is an intertwining map, and it is enough to check this on the tensors $\alpha \otimes w$, which span $V^{*} \otimes W$. For $v \in V$,
$$ \Phi\bigl(g(\alpha \otimes w)\bigr)(v) = \alpha(\rho(g^{-1})v)\,\sigma(g)w = \sigma(g)\bigl(\Phi(\alpha \otimes w)(\rho(g^{-1})v)\bigr) = \bigl(g\Phi(\alpha \otimes w)\bigr)(v). $$
:::

::: lean prop:rgal-dual-tensor-hom
:::

## The two squares

On $V \otimes V$ the swap $\tau(u \otimes v) = v \otimes u$ commutes with every $\rho(g) \otimes \rho(g)$. So $\mathrm{Sym} = \ker(\tau - 1)$ and $\mathrm{Alt} = \ker(\tau + 1)$ are subrepresentations, by @prop:rgal-kernel-image, and if $1 + 1 \ne 0$ in $k$ then $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$ (A2, @prop:wedge-tensor-square, and @exr:rgal-tensor-square). For the plane $V$ of the triangle, $\mathrm{Alt}$ is the line of $e_1 \otimes e_2 - e_2 \otimes e_1$, and $g$ acts on it by $\det\rho(g)$. This is $1$ on rotations and $-1$ on reflections, so $\mathrm{Alt}$ is the sign representation. The traces of $V \otimes V$ at $1$, $r$ and $s_1$ are $4 = 3 + 1$, $1 = 0 + 1$ and $0 = 1 + (-1)$, split between $\mathrm{Sym}$ and $\mathrm{Alt}$.

## Restriction and lifting

If $H$ is a subgroup of $G$, then $\rho$ restricted to $H$ is a representation $\operatorname{Res}^G_H V$ of $H$. If $N$ is a normal subgroup and $\bar\rho$ is a representation of $G/N$, then $\rho(g) = \bar\rho(gN)$ is a representation of $G$, the lift of $\bar\rho$, with $N$ in its kernel. For example, $S_4$ permutes the three ways to split $\{1, 2, 3, 4\}$ into two pairs. This is a homomorphism onto $S_3$, since $(1\ 2)$ swaps two of the splittings and $(1\ 2\ 3)$ permutes them in a cycle. Its kernel holds the subgroup $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$, and it has order $24/6 = 4$, so it is $V_4$. The plane of the triangle lifts to a representation of $S_4$ of degree $2$ (@exr:rgal-lift-s4).

::: check chk:rgal-constructions
1. Write the matrix of the dual of the representation $g \mapsto \operatorname{diag}(i, -i)$ of $C_4$.
2. Find the degree and the trace at $r$ of $V \otimes V \otimes V$ for the plane $V$ of the triangle.
3. Show that the identity map of $V$ is an invariant element of $\operatorname{Hom}(V, V)$.
:::
