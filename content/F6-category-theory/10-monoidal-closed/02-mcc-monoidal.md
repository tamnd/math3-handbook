---
title: Monoidal categories
---

This section defines a monoidal category, gives seven instances, and computes the associators of vector spaces in coordinates.

## The definition

A functor $\otimes \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$ from the product category (@def:cat-product-category) is a functor of two variables (@thm:fnt-bifunctor). It sends objects $A$ and $B$ to an object $A \otimes B$ and morphisms $f \colon A \to A'$ and $g \colon B \to B'$ to a morphism $f \otimes g \colon A \otimes B \to A' \otimes B'$, with
$$ (f' \circ f) \otimes (g' \circ g) = (f' \otimes g') \circ (f \otimes g) , \qquad 1_A \otimes 1_B = 1_{A \otimes B} . $$

::: definition def:mcc-monoidal (Monoidal category)
A **monoidal category** $(\mathcal{C}, \otimes, I, \alpha, \lambda, \rho)$ is a category $\mathcal{C}$ with a functor $\otimes \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$, an object $I$, and natural isomorphisms
$$ \alpha_{A, B, C} \colon (A \otimes B) \otimes C \to A \otimes (B \otimes C) , \qquad \lambda_A \colon I \otimes A \to A , \qquad \rho_A \colon A \otimes I \to A , $$
such that for all objects $A$, $B$, $C$ and $D$ the pentagon and the triangle commute:
$$ (1_A \otimes \alpha_{B, C, D}) \circ \alpha_{A, B \otimes C, D} \circ (\alpha_{A, B, C} \otimes 1_D) = \alpha_{A, B, C \otimes D} \circ \alpha_{A \otimes B, C, D} , $$ {#eq:mcc-pentagon}
$$ (1_A \otimes \lambda_B) \circ \alpha_{A, I, B} = \rho_A \otimes 1_B . $$ {#eq:mcc-triangle}
The functor $\otimes$ is the monoidal product, $I$ is the **unit object**, $\alpha$ is the associator, and $\lambda$ and $\rho$ are the left and the right unitor. The monoidal category is strict when $\alpha$, $\lambda$ and $\rho$ are identities.
:::

::: lean def:mcc-monoidal
:::

The associator is natural in its three variables at once, as in @sec:mcc-opening. The pentagon compares two ways to move the brackets of $((A \otimes B) \otimes C) \otimes D$ to the right, as in @fig:mcc-pentagon. The triangle connects the associator with the unitors.

::: figure fig:mcc-pentagon {fig=f6-mcc-pentagon width=0.95}
The pentagon of a monoidal category, and the pentagon in $\mathsf{Vect}_\mathbb{Q}$ on the dimensions $1$, $2$, $2$ and $3$. Left: the five ways to bracket $A \otimes B \otimes C \otimes D$, written $A B$ for $A \otimes B$, joined by associators. The two paths from $((A \otimes B) \otimes C) \otimes D$ to $A \otimes (B \otimes (C \otimes D))$ are equal. Right: for $U$, $V$, $W$ and $X$ of dimensions $1$, $2$, $2$ and $3$, the basis vector with the indices $(i, k, l, m)$ has the same place in the Kronecker order of each bracketing. So each associator has the identity matrix of size $12$. The program follows the $12$ basis vectors along both paths as nested pairs, and checks that the paths agree and that the five orders agree.
:::

## Instances

Seven instances follow.

1. *Products.* Let $\mathcal{C}$ be a category with a terminal object $1$ and a chosen product $A \times B$ for each pair of objects (@def:lim-terminal, @def:lim-product). The associator $(A \times B) \times C \to A \times (B \times C)$ is the morphism whose components are the three projections onto $A$, $B$ and $C$. The unitor $1 \times A \to A$ is the projection. Both sides of @eq:mcc-pentagon have the four projections as components, so they are equal. The triangle follows in the same way. This is the cartesian monoidal structure. It gives $(\mathsf{Set}, \times, 1)$, $(\mathsf{Top}, \times, 1)$, $(\mathsf{Cat}, \times, 1)$ and $(\mathsf{Vect}_K, \oplus, 0)$.
2. *Coproducts.* Dually, a category with an initial object $0$ and coproducts $A + B$ is monoidal, with $\alpha$ given by the coproduct injections. In $\mathsf{Set}$ this is the disjoint union $A + B$ with the empty set as the unit object (@exr:mcc-set-sum).
3. *Vector spaces.* $(\mathsf{Vect}_K, \otimes, K)$ is monoidal, with the isomorphisms of @sec:mcc-opening and $\rho(v \otimes c) = c v$. Both sides of @eq:mcc-pentagon send $((a \otimes b) \otimes c) \otimes d$ to $a \otimes (b \otimes (c \otimes d))$. In @eq:mcc-triangle both sides send $(a \otimes c) \otimes b$ to $c (a \otimes b)$ for $c \in K$. The pure tensors span the spaces, so both equations hold.
4. *Abelian groups and modules.* $(\mathsf{Ab}, \otimes, \mathbb{Z})$ is monoidal with the tensor product of abelian groups, by the same formulas. For a commutative ring $R$, the $R$-modules with $\otimes_R$ and the unit object $R$ form a monoidal category in the same way. A6 builds the tensor product of modules.
5. *Endofunctors.* For a category $\mathcal{C}$, let $F \otimes G = F \circ G$ for objects of $[\mathcal{C}, \mathcal{C}]$. For natural transformations $\theta \colon F \Rightarrow F'$ and $\psi \colon G \Rightarrow G'$, let $\theta \otimes \psi = \theta \ast \psi \colon F \circ G \Rightarrow F' \circ G'$ be the horizontal composite (@def:fnt-horizontal). The interchange law (@thm:fnt-interchange) says that $\otimes$ is a functor. With $I = 1_{\mathcal{C}}$ this is a strict monoidal category.
6. *A monoid.* Let $(M, \cdot, e)$ be a monoid. The discrete category on the set $M$ (@def:cat-discrete) has only identity morphisms. With $m \otimes n = m \cdot n$, $1_m \otimes 1_n = 1_{m \cdot n}$ and $I = e$ it is a strict monoidal category (@exr:mcc-discrete).
7. *Matrices.* In the category $\mathrm{Mat}_K$ of matrices (@def:cat-matrices), let $m \otimes n = m n$ and let $A \otimes B$ be the Kronecker product. The rule $(A \otimes B)(C \otimes D) = A C \otimes B D$ of @prop:tp-kronecker-rules says that $\otimes$ is a functor. With $I = 1$ this is a strict monoidal category, since $(A \otimes B) \otimes C = A \otimes (B \otimes C)$ and $(1) \otimes A = A = A \otimes (1)$.

In the first four instances the associator is not an identity. A monoidal category whose product is the categorical product is called cartesian, and $(\mathsf{Vect}_K, \otimes, K)$ is not cartesian (@sec:mcc-opening).

## The pentagon in coordinates

The last instance explains the associators of vector spaces in coordinates. Let $U$, $V$ and $W$ have the bases $e_i$, $f_k$ and $g_l$ for $0 \le i < m$, $0 \le k < n$ and $0 \le l < p$. Order the basis of $U \otimes V$ as the Kronecker product does, with $e_i \otimes f_k$ in place $i n + k$. Then $(e_i \otimes f_k) \otimes g_l$ is in place $(i n + k) p + l$ of $(U \otimes V) \otimes W$, and $e_i \otimes (f_k \otimes g_l)$ is in place $i (n p) + (k p + l)$ of $U \otimes (V \otimes W)$. These numbers are equal. So the matrix of $\alpha_{U, V, W}$ is the identity matrix of size $m n p$. The functor $\mathrm{Mat}_K \to \mathsf{Vect}_K$ that sends $n$ to $K^n$ is an equivalence onto the finite-dimensional spaces (@thm:eqv-mat-vect), and it turns the strict structure of $\mathrm{Mat}_K$ into the structure of $\mathsf{Vect}_K$. @fig:mcc-pentagon checks this for four spaces.

The package `monoidal` computes the tensor product of two matrices by the following algorithm.

::: algorithm alg:mcc-kronecker (Tensor product of two matrices)
1. let $A$ be $n \times m$ and $B$ be $p \times q$, and let $C$ be the $n p \times m q$ zero matrix
2. for $0 \le i < n$, $0 \le j < m$, $0 \le k < p$ and $0 \le l < q$
3. | set $c_{i p + k, j q + l} = a_{ij} b_{kl}$
4. return $C$
:::

::: lean alg:mcc-kronecker
:::

The algorithm uses $n m p q$ multiplications. Let $e_i$ and $f_k$ be the bases of the targets of $A$ and $B$, and $e'_j$ and $f'_l$ the bases of their sources. Row $i p + k$ of $C$ belongs to $e_i \otimes f_k$ and column $j q + l$ to $e'_j \otimes f'_l$, so $C$ is the matrix of $A \otimes B$ in the Kronecker order.

```go file=examples/F6/monoidal/monoidal.go region=kronecker
n, m, p, q := a.Rows(), a.Cols(), b.Rows(), b.Cols()
c := Zero(n*p, m*q)
for i := 0; i < n; i++ {
    for j := 0; j < m; j++ {
        for k := 0; k < p; k++ {
            for l := 0; l < q; l++ { // (e_i ⊗ f_k)-th row, (e'_j ⊗ f'_l)-th column
                c[i*p+k][j*q+l].Mul(a[i][j], b[k][l])
            }
        }
    }
}
```

The function `Assoc` builds the matrix of $\alpha_{U, V, W}$ from the places of the basis vectors. The tests check that it is the identity, and they check the rules of @prop:tp-kronecker-rules on random rational matrices.

::: check chk:mcc-monoidal
1. In $(\mathsf{Set}, \times, 1)$, write $\alpha$, $\lambda$ and $\rho$ on elements, and check the triangle on the element $((a, \ast), b)$.
2. Compute $A \otimes B$ by @alg:mcc-kronecker for $A = \begin{pmatrix} 1 & 2 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Which objects of $\mathrm{Mat}_K$ are its source and its target?
3. In the monoidal category of a monoid $M$, what are $\alpha_{a, b, c}$, $\lambda_a$ and $\rho_a$?
:::
