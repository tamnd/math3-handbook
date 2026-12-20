---
title: Products that behave like multiplication
---

This section collects products of objects that are associative and have a unit up to natural isomorphism, starting with the tensor product of vector spaces.

## The tensor product of vector spaces

Let $K$ be a field. A2 builds the tensor product $V \otimes W$ of two vector spaces over $K$, and proves in @thm:tp-isomorphisms that there are unique linear isomorphisms
$$ \alpha \colon (U \otimes V) \otimes W \to U \otimes (V \otimes W) , \qquad \lambda \colon K \otimes V \to V , \qquad \sigma \colon V \otimes W \to W \otimes V $$
with $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$, $\lambda(c \otimes v) = c v$ and $\sigma(v \otimes w) = w \otimes v$. A2 says that each of these is a natural isomorphism. The tensor product is a functor $\otimes \colon \mathsf{Vect}_K \times \mathsf{Vect}_K \to \mathsf{Vect}_K$, which sends a pair of linear maps $f \colon V \to V'$ and $g \colon W \to W'$ to the map $f \otimes g$ with $(f \otimes g)(v \otimes w) = f(v) \otimes g(w)$ (@prop:tp-map-product). So $(U \otimes V) \otimes W$ and $U \otimes (V \otimes W)$ are two functors $\mathsf{Vect}_K^3 \to \mathsf{Vect}_K$, and $\alpha$ is a family of maps between them, one for each triple of spaces.

The family $\alpha$ is a natural transformation (@def:fnt-natural). For linear maps $f \colon U \to U'$, $g \colon V \to V'$ and $h \colon W \to W'$, the square
$$ \alpha_{U', V', W'} \circ ((f \otimes g) \otimes h) = (f \otimes (g \otimes h)) \circ \alpha_{U, V, W} $$
commutes, since both sides send $(u \otimes v) \otimes w$ to $f(u) \otimes (g(v) \otimes h(w))$, and these vectors span $(U \otimes V) \otimes W$. Each $\alpha_{U, V, W}$ is an isomorphism, so $\alpha$ is a [[natural-isomorphism|natural isomorphism]] (@def:fnt-natural-iso). The same computation on $c \otimes v$ and $v \otimes w$ shows that $\lambda$ and $\sigma$ are natural.

In coordinates, with the bases in the order of the Kronecker product (@def:tp-kronecker), the matrix of $\alpha_{U, V, W}$ is an identity matrix (@sec:mcc-monoidal). The swap $\sigma$ has a permutation matrix, which is not an identity matrix when both spaces have dimension at least $2$.

## Three more products

The same pattern appears in other categories.

1. *Sets.* In $\mathsf{Set}$, the map $((a, b), c) \mapsto (a, (b, c))$ is a bijection $(A \times B) \times C \to A \times (B \times C)$. For a one-point set $1 = \{\ast\}$, the map $(\ast, a) \mapsto a$ is a bijection $1 \times A \to A$. These bijections are natural, by the computation above with elements in place of pure tensors. The same maps are homeomorphisms in $\mathsf{Top}$, for the product topologies.
2. *Direct sums.* In $\mathsf{Vect}_K$ the direct sum $V \oplus W$ is also associative up to the natural isomorphism $((u, v), w) \mapsto (u, (v, w))$, and the zero space is a unit. It is the product of $\mathsf{Vect}_K$ (@ex:lim-products), and the tensor product is not, since $\dim (V \otimes W) = \dim V \cdot \dim W$.
3. *Endofunctors.* Let $\mathcal{C}$ be a category. The functors $\mathcal{C} \to \mathcal{C}$ form the functor category $[\mathcal{C}, \mathcal{C}]$ (@def:fnt-functor-category). Composition is a product on its objects, with the identity functor $1_{\mathcal{C}}$ as the unit. Here $(H \circ G) \circ F = H \circ (G \circ F)$ and $1_{\mathcal{C}} \circ F = F$ hold as equations, and no isomorphisms are needed. Composition also acts on the morphisms of $[\mathcal{C}, \mathcal{C}]$, by the horizontal composition of @def:fnt-horizontal.

Unlike the other three cases, the endofunctors have no natural isomorphism $G \circ F \cong F \circ G$ in general. For the functors $F(X) = X \times X$ and $G(X) = X + X$ on $\mathsf{Set}$, a two-point set gives $|G(F(X))| = 8$ and $|F(G(X))| = 16$. So a monoidal category does not ask for a swap, and @sec:mcc-braided adds it as more structure.

## Why isomorphisms and not equations

In $\mathsf{Set}$ we could identify $(A \times B) \times C$ with $A \times (B \times C)$, as many texts do. But the two sets are different, and a calculation that identifies them uses the bijection $\alpha$ at each step. A monoidal category records $\alpha$ as data, asks that it is natural, and asks that two ways to rebracket four factors agree. The coherence theorem of @sec:mcc-coherence then justifies the identification.

::: check chk:mcc-opening
1. Show that $\lambda \colon K \otimes V \to V$ is natural in $V$.
2. Write the matrix of the swap $\sigma \colon K^2 \otimes K^2 \to K^2 \otimes K^2$ in the basis $e_1 \otimes e_1, e_1 \otimes e_2, e_2 \otimes e_1, e_2 \otimes e_2$.
3. Find two functors $F, G \colon \mathsf{Set} \to \mathsf{Set}$, other than those above, with $G \circ F \not\cong F \circ G$.
:::
