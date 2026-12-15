---
title: The tensor product
---

The outer product of the last section solves the problem for $F^m$ and $F^n$, but it uses coordinates. We now state the property that we want, with no bases, and then build a space that has it.

::: definition def:tp-tensor-product (Tensor product)
Let $V$ and $W$ be vector spaces over $F$. A **tensor product** of $V$ and $W$ is a vector space $V \otimes W$ with a bilinear map $V \times W \to V \otimes W$, written $(v, w) \mapsto v \otimes w$, such that for every vector space $U$ and every bilinear map $\beta : V \times W \to U$ there is exactly one linear map $\tilde\beta : V \otimes W \to U$ with
$$ \tilde\beta(v \otimes w) = \beta(v, w) \quad \text{for all } v \in V, \ w \in W. $$ {#eq:tp-universal}
The elements of $V \otimes W$ are called tensors.
:::

This is a universal property, as for the quotient space in Chapter 2: the space is described by the maps out of it. @fig:tp-universal draws it as a triangle. The bilinear map $\otimes$ is the most general bilinear map on $V \times W$, in the sense that every other one factors through it.

::: figure fig:tp-universal {fig=a2-tp-universal width=0.7}
The universal property. Every bilinear map $\beta$ on $V \times W$ factors as $\beta = \tilde\beta \circ \otimes$, with exactly one linear map $\tilde\beta$ on $V \otimes W$.
:::

::: theorem thm:tp-universal (The tensor product exists and is unique)
Let $V$ and $W$ be vector spaces over $F$.

1. A tensor product of $V$ and $W$ exists.
2. If $(T, \otimes)$ and $(T', \otimes')$ are two tensor products of $V$ and $W$, there is exactly one linear map $\varphi : T \to T'$ with $\varphi(v \otimes w) = v \otimes' w$ for all $v$ and $w$, and $\varphi$ is an isomorphism.
:::

::: proof
*Uniqueness.* The map $\otimes'$ is bilinear, so the universal property of $T$ gives exactly one linear $\varphi : T \to T'$ with $\varphi(v \otimes w) = v \otimes' w$. In the same way the universal property of $T'$ gives a linear $\psi : T' \to T$ with $\psi(v \otimes' w) = v \otimes w$. Now $\psi \circ \varphi : T \to T$ is linear and sends $v \otimes w$ to $v \otimes w$. The identity of $T$ does the same. Apply the universal property of $T$ to the bilinear map $\otimes$ itself: there is only one linear map $\lambda : T \to T$ with $\lambda(v \otimes w) = v \otimes w$, so $\psi \circ \varphi$ is the identity. In the same way $\varphi \circ \psi$ is the identity of $T'$, and $\varphi$ is an isomorphism.

*Existence.* Let $E$ be the vector space with one basis vector $\delta_{(v, w)}$ for each pair $(v, w) \in V \times W$: its elements are the finite sums $\sum_k c_k \delta_{(v_k, w_k)}$, and two such sums are equal only when they have the same coefficient at each pair. Let $R$ be the subspace of $E$ spanned by all vectors of the four forms
$$ \delta_{(v + v', w)} - \delta_{(v, w)} - \delta_{(v', w)}, \quad \delta_{(cv, w)} - c\,\delta_{(v, w)}, \quad \delta_{(v, w + w')} - \delta_{(v, w)} - \delta_{(v, w')}, \quad \delta_{(v, cw)} - c\,\delta_{(v, w)}. $$
Put $T = E / R$ (@def:quo-quotient-space) and let $v \otimes w$ be the class of $\delta_{(v, w)}$. The map $\otimes$ is bilinear because $R$ contains the four differences: for example $(v + v') \otimes w - v \otimes w - v' \otimes w$ is the class of an element of $R$, which is zero.

Let $\beta : V \times W \to U$ be bilinear. By @thm:fld-free-on-basis there is exactly one linear map $L : E \to U$ with $L(\delta_{(v, w)}) = \beta(v, w)$. Since $\beta$ is bilinear, $L$ sends each of the four kinds of generators of $R$ to zero, so $L$ vanishes on $R$. By the universal property of the quotient (@thm:quo-universal) there is a linear map $\tilde\beta : T \to U$ with $\tilde\beta(v \otimes w) = L(\delta_{(v, w)}) = \beta(v, w)$. It is the only one: the vectors $\delta_{(v, w)}$ span $E$, so their classes $v \otimes w$ span $T$, and a linear map is fixed by its values on a spanning set.
:::

By the uniqueness part, we can speak of *the* tensor product, and we write $V \otimes W$ for any space with the property. The space $E$ of the proof is enormous: for $V = W = \mathbb{R}^2$ it has one basis vector for each pair of points of the plane. The subspace $R$ is enormous too, and the quotient is small. The next section shows that $\dim (V \otimes W) = \dim V \cdot \dim W$. In practice no one computes in $E$. The construction is used once, to know that the space exists, and from then on we use only the universal property and the basis of @thm:tp-basis.

When the field matters we write $V \otimes_F W$. This happens in @sec:tp-extension, where $\mathbb{C}$ is a vector space over $\mathbb{R}$ and over $\mathbb{C}$, and the two tensor products differ.

## Pure tensors

::: definition def:tp-pure-tensor (Pure tensor)
A tensor of the form $v \otimes w$ with $v \in V$ and $w \in W$ is a **pure tensor**. Other books say simple or decomposable tensor.
:::

Since $\otimes$ is bilinear, pure tensors obey the rules
$$ (v + v') \otimes w = v \otimes w + v' \otimes w, \qquad v \otimes (w + w') = v \otimes w + v \otimes w', \qquad (cv) \otimes w = c\,(v \otimes w) = v \otimes (cw), $$
and in particular $0 \otimes w = v \otimes 0 = 0$. The last part of the proof above shows that the pure tensors span $V \otimes W$. Since a multiple of a pure tensor is pure, this means:

::: proposition prop:tp-sum-of-pure (Every tensor is a sum of pure tensors)
Every element of $V \otimes W$ is a finite sum $v_1 \otimes w_1 + \dots + v_r \otimes w_r$ of pure tensors.
:::

::: proof
The pure tensors span $V \otimes W$, so every tensor is a combination $\sum_k c_k (v_k \otimes w_k)$, and $c_k(v_k \otimes w_k) = (c_k v_k) \otimes w_k$ is pure.
:::

::: pitfall pit:tp-not-pure (Not every tensor is pure)
A sum of pure tensors is not pure in general. In $F^2 \otimes F^2$ the tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ is not of the form $v \otimes w$; @sec:tp-bases proves this with the rank of a matrix. Some sums do collapse: $e_1 \otimes e_1 + e_1 \otimes e_2 = e_1 \otimes (e_1 + e_2)$. A tensor also has many ways to be written as a sum of pure tensors, and none of them is the preferred one.
:::

The last remark of the pitfall leads to the main error with tensor products. To define a linear map on $V \otimes W$, it is tempting to give its value on each pure tensor $v \otimes w$ by a formula in $v$ and $w$. But one tensor can be written as $v \otimes w$ in many ways, and as a sum of pure tensors in many more ways, and the formula has to give the same value for all of them.

::: pitfall pit:tp-well-defined (Define maps through bilinear maps)
"The linear map with $v \otimes w \mapsto v$" does not exist for $V \otimes W \to V$ with $W \ne 0$: take $w \ne 0$, then $(2v) \otimes w = v \otimes (2w)$, but the formula gives $2v$ for the left side and $v$ for the right side. The safe way is always the same. Write down a map $\beta$ on pairs $(v, w)$, check that $\beta$ is bilinear, and let the universal property give the linear map $\tilde\beta$ with $\tilde\beta(v \otimes w) = \beta(v, w)$. The map $(v, w) \mapsto v$ is not bilinear, and this is the reason it fails.
:::

Here is the safe way at work on the simplest example.

::: example ex:tp-f-tensor-v (A tensor product with the field)
The space $F \otimes V$ is isomorphic to $V$, by $c \otimes v \mapsto cv$. The map $(c, v) \mapsto cv$ from $F \times V$ to $V$ is bilinear, so there is a linear map $\mu : F \otimes V \to V$ with $\mu(c \otimes v) = cv$. In the other direction, $\nu(v) = 1 \otimes v$ is linear, because $\otimes$ is linear in its second slot. Then $\mu(\nu(v)) = \mu(1 \otimes v) = v$, and $\nu(\mu(c \otimes v)) = 1 \otimes cv = c \otimes v$. So $\nu \circ \mu$ agrees with the identity on pure tensors. Both maps are linear and the pure tensors span $F \otimes V$, so $\nu \circ \mu$ is the identity, and $\mu$ is an isomorphism with inverse $\nu$.
:::

::: check chk:tp-construction
1. Write $(2e_1 + e_2) \otimes (e_1 - e_2)$ as a combination of the four tensors $e_i \otimes e_j$ in $F^2 \otimes F^2$.
2. Is $3e_1 \otimes e_2 + 6 e_2 \otimes e_2$ a pure tensor? If so, write it as $v \otimes w$.
3. Which of these define a linear map on $V \otimes V$: "$v \otimes w \mapsto v + w$", "$v \otimes w \mapsto w \otimes v$"?
:::
