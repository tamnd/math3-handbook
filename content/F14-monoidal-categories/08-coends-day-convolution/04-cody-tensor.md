---
title: The tensor product of functors
---

A right module and a left module have a tensor product. Do a presheaf and a functor have one too?

## Definition and examples

::: definition def:cody-tensor (Tensor product of functors)
Let $\mathcal{C}$ be a small category, $W \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ a presheaf and $F \colon \mathcal{C} \to \mathcal{E}$ a functor to a cocomplete category. The **tensor product of functors** $W$ and $F$ is the object
$$ W \otimes_{\mathcal{C}} F = \int^c W(c) \cdot F(c) \quad \text{of } \mathcal{E} . $$ {#eq:cody-tensor}
:::

For $\mathcal{E} = \mathsf{Set}$ we write $w \otimes x$ for the class of the pair $(w, x)$. Then @eq:cody-functor-gluing is the rule $w f \otimes x = w \otimes f x$.

::: example ex:cody-tensors (Five tensor products)
1. For $\mathcal{C} = \mathsf{B}G$ and $\mathcal{E} = \mathsf{Set}$ it is the set $X \times_G Y$. @fig:cody-gluing shows $1 \otimes a = 2 \otimes b$, $1 \otimes b = 2 \otimes a$ and $3 \otimes a = 3 \otimes b$.
2. For $W = \mathcal{C}(-, a)$ we have $\mathcal{C}(-, a) \otimes_{\mathcal{C}} F \cong F(a)$, by $h \otimes x \mapsto h x$ (@thm:cody-co-yoneda). In the same way $W \otimes_{\mathcal{C}} \mathcal{C}(a, -) \cong W(a)$. Compare $R \otimes_R N \cong N$ and $M \otimes_R R \cong M$.
3. For $W(c) = \{\ast\}$ the rule becomes $x \sim f x$, so $W \otimes_{\mathcal{C}} F = \operatorname{colim} F$.
4. Let $\mathcal{C}$ have one object with the endomorphism ring $R$, and replace sets by abelian groups, $\times$ by $\otimes_{\mathbb{Z}}$, and functors by additive functors. Then $W$ is a right module, $F$ is a left module, and the coend is $M \otimes_R N$. @exr:cody-ring-tensor asks for the details.
5. For $F = \mathsf{y} \colon \mathcal{C} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ we get $W \otimes_{\mathcal{C}} \mathsf{y} \cong W$, by @eq:cody-co-yoneda-presheaf at each object.
:::

::: proposition prop:cody-tensor-hom (Tensor and Hom)
Let $\mathcal{C}$ be small, and let $\mathcal{E}$ be cocomplete and locally small. For a presheaf $W$, a functor $F \colon \mathcal{C} \to \mathcal{E}$ and an object $Z$ there is a bijection
$$ \mathcal{E}(W \otimes_{\mathcal{C}} F, Z) \cong \operatorname{Nat}\bigl( W, \mathcal{E}(F(-), Z) \bigr) , $$ {#eq:cody-tensor-hom}
natural in $W$ and $Z$. So $- \otimes_{\mathcal{C}} F$ is left adjoint to $Z \mapsto \mathcal{E}(F(-), Z)$, and it keeps colimits.
:::

::: proof
By @prop:cody-hom and @eq:cody-copower the left side is $\int_c \mathcal{E}(W(c) \cdot F(c), Z) \cong \int_c \mathsf{Set}( W(c), \mathcal{E}(F(c), Z) )$. By @prop:kan-end-nat this end is the right side. All steps are natural in $W$ and $Z$. Left adjoints keep colimits (@thm:adj-preserves-limits).
:::

By example 2 the functor $- \otimes_{\mathcal{C}} F$ sends $\mathsf{y}(a)$ to $F(a)$. It is the extension $\operatorname{Lan}_{\mathsf{y}} F$ of @thm:kan-yoneda-extension.

## The trace as a coend

A hom functor is a functor of two variables, so it has a coend. What is it for vector spaces? A cowedge is a family of maps $v_V$ on the endomorphisms of $V$ with $v_V(g \circ f) = v_{V'}(f \circ g)$ for $f \colon V \to V'$ and $g \colon V' \to V$. You know one: the trace. For a check with numbers let
$$ f = \begin{pmatrix} 1 & 2 \\ 0 & 1 \\ 3 & 0 \end{pmatrix} \colon K^2 \to K^3 , \qquad g = \begin{pmatrix} 1 & 0 & 2 \\ 1 & 1 & 0 \end{pmatrix} \colon K^3 \to K^2 . $$
The matrix $g f$ has the diagonal $7, 3$, and $f g$ has the diagonal $3, 1, 6$. Both traces are $10$.

The spaces $K^n$ for $n \ge 0$ form a small full subcategory $\mathcal{M}$ of the finite-dimensional spaces, with one object for each isomorphism class. We take the coend in vector spaces, so the maps $v_V$ are linear.

::: proposition prop:cody-trace (The trace is a universal cowedge)
Let $K$ be a field, and let $T \colon \mathcal{M}^{\mathrm{op}} \times \mathcal{M} \to \mathsf{Vect}_K$ be the functor $T(V', V) = \operatorname{Hom}_K(V', V)$. Then
$$ \int^{V} \operatorname{Hom}_K(V, V) \cong K , $$ {#eq:cody-trace}
and the universal cowedge is the family of the traces $\operatorname{tr}_V \colon \operatorname{Hom}_K(V, V) \to K$.
:::

::: proof
For $f \colon V \to V'$ and $g \in T(V', V)$ we have $T(f, V)(g) = g \circ f$ and $T(V', f)(g) = f \circ g$. So the cowedge condition is
$$ v_V(g \circ f) = v_{V'}(f \circ g) . $$ {#eq:cody-trace-cowedge}
The traces are linear and satisfy it, since both sides are $\sum_{i, j} g_{ij} f_{ji}$.

Let $v_V \colon \operatorname{Hom}_K(V, V) \to Z$ be linear maps with @eq:cody-trace-cowedge. A linear map $u \colon K \to Z$ with $u \circ \operatorname{tr}_V = v_V$ for all $V$ must satisfy $u(1) = v_K(1)$, because $\operatorname{tr}_K$ is the identity of $K$. So $u$ is unique. Put $z = v_K(1)$ and $u(t) = t z$. We have to show $v_V(h) = \operatorname{tr}(h) z$ for $V = K^n$. Both sides are linear in $h$, so we may take for $h$ the matrix unit $E_{ij}$.

It factors through $K$: we have $E_{ij} = \iota_i \circ \pi_j$, with $\iota_i \colon K \to K^n$, $t \mapsto t e_i$, and $\pi_j \colon K^n \to K$ the $j$th coordinate. By @eq:cody-trace-cowedge,
$$ v_V(E_{ij}) = v_V(\iota_i \circ \pi_j) = v_K(\pi_j \circ \iota_i) = v_K(\delta_{ij}) = \delta_{ij} \, z = \operatorname{tr}(E_{ij}) \, z . $$
For $n = 0$ there is nothing to show, since $\operatorname{Hom}_K(0, 0) = 0$.
:::

For one $n$ compare @prop:dual-trace-unique. In $\mathsf{Set}$ the traces are not a universal cowedge of the same functor. The maps $h \mapsto \det(1 + h)$ also satisfy @eq:cody-trace-cowedge: the block matrix with the rows $(1, -f)$ and $(g, 1)$ has the determinant $\det(1 + g f)$ and also $\det(1 + f g)$, by elimination of one block or the other. But $h = 0$ and $h = \operatorname{diag}(1, -1)$ have the trace $0$, and here the values are $1$ and $0$. So these maps do not factor through the trace.

::: check chk:cody-tensor
1. Let $\mathcal{C}$ be the category with one arrow $f \colon 0 \to 1$. Describe $W \otimes_{\mathcal{C}} F$ for sets as a quotient of $W(0) \times F(0) \amalg W(1) \times F(1)$.
2. Compute $\operatorname{tr}(gf)$ and $\operatorname{tr}(fg)$ for $f = (1, 2)^{\top} \colon K \to K^2$ and $g = (3, 4) \colon K^2 \to K$.
3. Where does the proof of @prop:cody-trace use that $v_V$ is linear?
:::
