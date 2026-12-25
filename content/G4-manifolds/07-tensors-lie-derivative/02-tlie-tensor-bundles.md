---
title: Tensor bundles
---

A covector takes one tangent vector and returns a number, linearly. An inner product takes two vectors, and it is linear in each. This section collects the functions of $k$ vectors that are linear in each vector into vector bundles over $M$, and defines the tensor fields as their sections.

## Covariant tensors on a vector space

Let $V$ be a real vector space of dimension $n$. A **covariant tensor** of order $k$ on $V$, or a covariant $k$-tensor, is a [[multilinear-map|multilinear]] function $A \colon V^k \to \mathbb{R}$ (@def:wedge-multilinear). The covariant $k$-tensors on $V$ form a vector space $T^k(V^*)$. A $1$-tensor is a covector, so $T^1(V^*) = V^*$, and a $2$-tensor is a [[bilinear-form|bilinear form]] (@def:form-bilinear). We put $T^0(V^*) = \mathbb{R}$.

The tensor product of $A \in T^k(V^*)$ and $B \in T^l(V^*)$ is the $(k + l)$-tensor
$$ (A \otimes B)(v_1, \dots, v_{k + l}) = A(v_1, \dots, v_k) \, B(v_{k + 1}, \dots, v_{k + l}) . $$
It is bilinear in $(A, B)$ and associative. Let $e_1, \dots, e_n$ be a basis of $V$ with the dual basis $\varepsilon^1, \dots, \varepsilon^n$. A $k$-tensor $A$ is fixed by its components $A_{i_1 \dots i_k} = A(e_{i_1}, \dots, e_{i_k})$, since $A$ is multilinear, and
$$ A = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, \varepsilon^{i_1} \otimes \dots \otimes \varepsilon^{i_k} . $$ {#eq:tlie-tensor-basis}
Both sides take the same value on each list $(e_{j_1}, \dots, e_{j_k})$ of basis vectors, since $\varepsilon^i(e_j) = \delta^i_j$. So the $n^k$ tensors $\varepsilon^{i_1} \otimes \dots \otimes \varepsilon^{i_k}$ span $T^k(V^*)$. Their values on the lists of basis vectors show that they are independent, so they are a basis, and $\dim T^k(V^*) = n^k$. By @thm:tp-basis, $T^k(V^*)$ is the [[tensor-product|tensor product]] $V^* \otimes \dots \otimes V^*$ with $k$ factors.

A $k$-tensor is symmetric when it does not change if two of its arguments are swapped. For $k = 2$, the matrix of $A$ in the basis (@def:form-matrix) is the matrix $(A_{ij})$, and $A$ is symmetric exactly when this matrix is symmetric. The symmetric product of two covectors is the symmetric tensor
$$ \alpha \beta = \tfrac{1}{2} (\alpha \otimes \beta + \beta \otimes \alpha) , \qquad \alpha^2 = \alpha\alpha = \alpha \otimes \alpha . $$ {#eq:tlie-symmetric-product}
A symmetric $2$-tensor is $A = \sum_{i, j} A_{ij} \, \varepsilon^i \varepsilon^j$, and the products $\varepsilon^i \varepsilon^j$ with $i \le j$ are a basis of the symmetric $2$-tensors, which have the dimension $n(n + 1)/2$. In this notation the dot product of $\mathbb{R}^2$ is $dx^2 + dy^2$, and the first fundamental form $E \, du^2 + 2F \, du \, dv + G \, dv^2$ of G3 is a symmetric $2$-tensor at each point.

When the basis changes to $\tilde{e}_j = \sum_i P^i_j e_i$, the components change to
$$ \tilde{A}_{j_1 \dots j_k} = A(\tilde{e}_{j_1}, \dots, \tilde{e}_{j_k}) = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, P^{i_1}_{j_1} \cdots P^{i_k}_{j_k} , $$ {#eq:tlie-tensor-change}
by multilinearity. For $k = 2$ this is $\tilde{A} = P^{\mathsf T} A P$, the rule for the matrix of a bilinear form.

## The bundles of tensors

Let $M$ be a smooth $n$-manifold. Apply the construction to each tangent space. The **tensor bundle** of covariant $k$-tensors on $M$ is
$$ T^k T^*M = \bigsqcup_{p \in M} T^k(T_p^*M) , $$
with the projection that sends a tensor on $T_pM$ to $p$. A chart $(U, (x^i))$ gives the basis $\partial/\partial x^i|_p$ of $T_pM$, and so the components of each tensor at $p$. Its natural chart sends a tensor $A$ at $p$ to $(x^1(p), \dots, x^n(p))$ and the $n^k$ components $A_{i_1 \dots i_k}$. The next proposition is @eq:tlie-tensor-change for the bases of two charts.

::: proposition prop:tlie-change-of-components (Change of components) {lean="none: this library has not stated it yet"}
Let $(U, (x^i))$ and $(\tilde{U}, (\tilde{x}^j))$ be charts of $M$, and let $A$ be a covariant $k$-tensor at $p \in U \cap \tilde{U}$. Its components in the two charts are related by
$$ \tilde{A}_{j_1 \dots j_k} = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, \frac{\partial x^{i_1}}{\partial \tilde{x}^{j_1}}(p) \cdots \frac{\partial x^{i_k}}{\partial \tilde{x}^{j_k}}(p) . $$ {#eq:tlie-change-of-components}
For $k = 2$ this reads $\tilde{A} = J^{\mathsf T} A J$, where $J$ is the matrix with the entries $J^i_j = \partial x^i/\partial \tilde{x}^j(p)$.
:::

::: proof
By @prop:tgt-change-of-coordinates with the roles of the charts exchanged, $\partial/\partial \tilde{x}^j|_p = \sum_i (\partial x^i/\partial \tilde{x}^j)(p) \, \partial/\partial x^i|_p$. So the matrix $P$ of @eq:tlie-tensor-change has the entries $P^i_j = \partial x^i/\partial \tilde{x}^j(p)$, which is $J$.
:::

For $k = 1$ this is the rule @eq:tgt-covector-change for covectors, read from the other side. The entries of $J$ are smooth functions of $p$, and $J$ is invertible, with the inverse $(\partial \tilde{x}^j/\partial x^i)$. So the change of components is a smooth family of invertible linear maps of $\mathbb{R}^{n^k}$: it is the tensor power $(J^{\mathsf T}) \otimes \dots \otimes (J^{\mathsf T})$ of the transition function of $T^*M$. These maps satisfy the cocycle condition, so by @thm:vbd-cocycle and @sec:vbd-constructions, $T^kT^*M$ is a vector bundle of rank $n^k$, the tensor power $T^*M \otimes \dots \otimes T^*M$. The symmetric tensors form a subbundle, since the change of components keeps symmetry. Its rank is $\binom{n + k - 1}{k}$, which is $n(n + 1)/2$ for $k = 2$.

::: definition def:tlie-tensor-field (Tensor field)
A covariant **tensor field** of order $k$ on $M$ is a section $A$ of $T^kT^*M$: it assigns to each point $p$ a $k$-tensor $A_p$ on $T_pM$. It is smooth when it is smooth as a map $M \to T^kT^*M$, and symmetric when each $A_p$ is symmetric.
:::

::: lean def:tlie-tensor-field
:::

In a chart a tensor field is
$$ A = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, dx^{i_1} \otimes \dots \otimes dx^{i_k} , \qquad A_{i_1 \dots i_k} = A\Big( \frac{\partial}{\partial x^{i_1}}, \dots, \frac{\partial}{\partial x^{i_k}} \Big) , $$ {#eq:tlie-tensor-components}
and $A$ is smooth exactly when the component functions are smooth in each chart of an atlas. A $1$-tensor field is a covector field, and a $0$-tensor field is a function.

A tensor field and $k$ vector fields give a function $A(X_1, \dots, X_k)$, with the value $A_p(X_{1,p}, \dots, X_{k,p})$ at $p$. If $A$ and the $X_i$ are smooth, this function is smooth, since in a chart it is $\sum A_{i_1 \dots i_k} X_1^{i_1} \cdots X_k^{i_k}$. Conversely, if $A(X_1, \dots, X_k)$ is smooth for all smooth fields $X_i$, then $A$ is smooth. To see this near a point $p$ of a chart, let $\psi$ be a bump function that is $1$ near $p$ and supported in the chart (@prop:pou-cutoff). The fields $\psi \, \partial/\partial x^i$ extend by $0$ to smooth fields on $M$, and near $p$ the function $A(\psi \, \partial/\partial x^{i_1}, \dots)$ is the component $A_{i_1 \dots i_k}$.

The function $A(X_1, \dots, X_k)$ is linear over $C^\infty(M)$ in each field: $A(\dots, fX_i, \dots) = f A(\dots, X_i, \dots)$, since the value at $p$ depends only on the vectors at $p$. The bracket fails this test, since $[X, fY] = f[X, Y] + (Xf) Y$ by the derivation rule. So the map $(X, Y) \mapsto \omega([X, Y])$ is not a tensor field, unless $\omega = 0$.

## Pulling back tensor fields

Let $F \colon M \to N$ be a smooth map, and let $A$ be a covariant $k$-tensor field on $N$. Its pullback is the tensor field on $M$ with
$$ (F^*A)_p(v_1, \dots, v_k) = A_{F(p)}\big( dF_p(v_1), \dots, dF_p(v_k) \big) . $$ {#eq:tlie-pullback-tensor}
For $k = 1$ this is @eq:tlie-pullback-covector. The definition gives $F^*(A \otimes B) = F^*A \otimes F^*B$ and $F^*(hA) = (h \circ F) \, F^*A$. With @eq:tlie-pullback-rules, the pullback in coordinates is a substitution: replace $y^j$ by $F^j(\mathbf{x})$ and each $dy^j$ by $\sum_i (\partial F^j/\partial x^i) \, dx^i$, and multiply out. So $F^*A$ is smooth when $A$ is. For $k = 2$, the matrix of $F^*A$ is $DF^{\mathsf T} \, (A \circ F) \, DF$, which is @prop:tlie-change-of-components when $F$ is a change of chart.

::: example ex:tlie-polar-metric (The plane in polar coordinates)
Let $g = dx^2 + dy^2$ on $\mathbb{R}^2$, and let $P(r, t) = (r\cos t, r\sin t)$ as in @ex:tlie-polar-pullback. With $dx = \cos t \, dr - r\sin t \, dt$ and $dy = \sin t \, dr + r\cos t \, dt$, the terms with $dr \, dt$ cancel, and
$$ P^*g = (\cos t \, dr - r\sin t \, dt)^2 + (\sin t \, dr + r\cos t \, dt)^2 = dr^2 + r^2 \, dt^2 . $$ {#eq:tlie-polar-metric}
The matrix is $\operatorname{diag}(1, r^2)$, which is $J^{\mathsf T} J$ for the matrix $J = DP$ with the columns $(\cos t, \sin t)$ and $(-r\sin t, r\cos t)$.
:::

::: check chk:tlie-tensor-bundles
1. What is the dimension of $T^3(V^*)$ when $\dim V = 2$? What is the dimension of the space of symmetric $2$-tensors on $\mathbb{R}^3$?
2. Is $dx \otimes dy$ symmetric? Write it as the sum of a symmetric tensor and a tensor that changes sign when its arguments are swapped.
3. Let $c(s) = (\cos s, \sin s)$ from $\mathbb{R}$ to $\mathbb{R}^2$. Compute $c^*(dx^2 + dy^2)$ and $c^*(x \, dx + y \, dy)$.
:::
