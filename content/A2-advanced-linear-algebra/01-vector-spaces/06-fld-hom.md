---
title: The space of linear maps
---

A1 studied one linear map at a time. The linear maps from $V$ to $W$ can also be added and multiplied by scalars, and then they form a space of their own. Duality in Chapter 3, the operators of Part II and the tensors of Part IV all live in such spaces. Linear maps are defined over any field as in @def:linear-map: $T(u + v) = Tu + Tv$ and $T(cv) = cTv$ for all vectors $u$, $v$ and scalars $c$ in $F$.

## Hom(V, W)

::: definition def:fld-hom-space (The space of linear maps)
Let $V$ and $W$ be spaces over $F$. The set $\operatorname{Hom}(V, W)$ of the linear maps from $V$ to $W$, with the operations
$$ (S + T)v = Sv + Tv , \qquad (cT)v = c(Tv) , $$
is the **space of linear maps** from $V$ to $W$. We write $\operatorname{End}(V)$ for $\operatorname{Hom}(V, V)$, the space of the operators on $V$.
:::

::: lean def:fld-hom-space
:::

Sums and multiples of linear maps are linear, and the zero map $v \mapsto 0$ is linear, so $\operatorname{Hom}(V, W)$ is a subspace of the space $W^V$ of all functions from $V$ to $W$. The name comes from "homomorphism", a map that keeps the operations. In $\operatorname{End}(V)$ there is also a product, the composition $ST$, and Part II of this volume is about it.

## A map is free on a basis

A1 showed that a linear map on $F^n$ is fixed by the images of the basis vectors, and that these images can be chosen at will (@prop:map-from-basis). The same holds for any basis.

::: theorem thm:fld-free-on-basis (A linear map is free on a basis)
Let $(v_i)_{i \in I}$ be a basis of $V$, and let $(w_i)_{i \in I}$ be any family in $W$ with the same index set. There is exactly one linear map $T \colon V \to W$ with $Tv_i = w_i$ for all $i$.
:::

::: proof
Each $v$ in $V$ is $\sum c_i v_i$ for exactly one family $(c_i)$ of finite support. Define $Tv = \sum c_i w_i$, a finite sum. The coordinates of $u + v$ are the sums of the coordinates of $u$ and $v$, and those of $cv$ are $c$ times those of $v$, so $T$ is linear. It sends $v_i$, whose coordinates are 1 at $i$ and 0 elsewhere, to $w_i$. If $S$ is linear with $Sv_i = w_i$ for all $i$, then $Sv = \sum c_i Sv_i = \sum c_i w_i = Tv$ by linearity, so $S = T$.
:::

::: lean thm:fld-free-on-basis
:::

In other words, the map $T \mapsto (Tv_i)_{i \in I}$ is an isomorphism from $\operatorname{Hom}(V, W)$ to the space $W^I$ of all families in $W$ indexed by $I$. The families need not have finite support. This is the source of an asymmetry that Chapter 3 meets: a basis of $V$ gives a basis of $\operatorname{Hom}(V, F)$ only when $V$ is finite-dimensional.

::: example ex:fld-hom-polynomials (Linear maps on the polynomials)
A linear map $T \colon F[x] \to F$ is fixed by the numbers $a_k = T(x^k)$, and these can be any sequence. The sequence $a_k = 1$ for all $k$ gives the map $p \mapsto p(1)$, the value at 1. The sequence $a_k = k$ gives $p \mapsto p'(1)$. So $\operatorname{Hom}(F[x], F)$ is a copy of $F^{\mathbb{N}}$, while $F[x]$ is a copy of $F^{(\mathbb{N})}$, and these spaces are not the same.
:::

## The dimension of Hom(V, W)

In finite dimension, the matrices of A1 give $\operatorname{Hom}(V, W)$ coordinates. Fix a basis $v_1, \dots, v_n$ of $V$ and a basis $w_1, \dots, w_m$ of $W$. The matrix of $T$ has in its column $j$ the coordinates of $Tv_j$. The map from $T$ to its matrix is linear, since the coordinates of $(S + T)v_j$ are the sums of the coordinates. By @thm:fld-free-on-basis it is one to one and onto, since the columns can be chosen at will. So it is an isomorphism from $\operatorname{Hom}(V, W)$ to $F^{m \times n}$.

::: proposition prop:fld-dim-hom (The dimension of the space of linear maps)
If $V$ and $W$ are finite-dimensional, then $\dim \operatorname{Hom}(V, W) = \dim V \cdot \dim W$. A basis is given by the maps $E_{ij}$, for $1 \le i \le m$ and $1 \le j \le n$, with $E_{ij} v_j = w_i$ and $E_{ij} v_k = 0$ for $k \neq j$.
:::

::: proof
The isomorphism to $F^{m \times n}$ sends $E_{ij}$ to the matrix with 1 at the place $(i, j)$ and 0 elsewhere. These $mn$ matrices form a basis of $F^{m \times n}$: the matrix $A$ is the combination $\sum_{i, j} a_{ij}E_{ij}$, and this combination is zero only when all $a_{ij}$ are zero. An isomorphism takes a basis to a basis.
:::

::: lean prop:fld-dim-hom
:::

@fig:fld-hom-grid shows the six maps for $V = F^3$ and $W = F^2$. Over a finite field $\mathbb{F}_q$ the proposition counts linear maps: there are $q^{mn}$ linear maps from $\mathbb{F}_q^n$ to $\mathbb{F}_q^m$, one for each matrix. For instance $\mathbb{F}_2^2$ has $2^4 = 16$ operators, and @exr:fld-dim-hom finds how many of them are invertible.

::: figure fig:fld-hom-grid {fig=a2-fld-hom-grid width=0.95}
The basis of $\operatorname{Hom}(F^3, F^2)$. The map $E_{ij}$ sends the basis vector $e_j$ of $F^3$ to the basis vector $e_i$ of $F^2$ and the other two basis vectors to 0. Its matrix has one entry 1. Every $2 \times 3$ matrix is a combination of these six.
:::

::: pitfall pit:fld-hom-infinite (The dimension formula fails in infinite dimension)
For an infinite-dimensional $V$ the formula $\dim \operatorname{Hom}(V, W) = \dim V \cdot \dim W$ is false. By @ex:fld-hom-polynomials, $\operatorname{Hom}(\mathbb{Q}[x], \mathbb{Q})$ is a copy of $\mathbb{Q}^{\mathbb{N}}$, which has no countable basis (@prop:fld-sequences-no-countable-basis). But $\dim \mathbb{Q}[x] \cdot \dim \mathbb{Q}$ is countable.
:::

::: check chk:fld-hom
1. What is $\dim \operatorname{Hom}(\mathbb{R}^3, \mathbb{R}^4)$? What is $\dim \operatorname{End}(\mathcal{P}_2)$, where $\mathcal{P}_2$ is the space of real polynomials of degree at most 2?
2. Write the matrix $\begin{bmatrix} 1 & 2 & 0 \\ 0 & -1 & 3 \end{bmatrix}$ as a combination of the $E_{ij}$.
3. Is there a linear map $T$ from $\mathbb{R}^2$ to $\mathbb{R}$ with $T(1, 0) = 2$, $T(0, 1) = 5$ and $T(1, 1) = 6$?
:::
