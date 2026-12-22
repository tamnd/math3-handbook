---
title: Maps as tensors
---

The outer product $w a^{\mathsf T}$ of a column $w$ and a row $a^{\mathsf T}$ is the linear map $v \mapsto (a^{\mathsf T} v) w$, and the row is a linear functional. This section shows that every linear map is a sum of such products, and reads the trace and composition as operations on tensors.

## Linear maps from tensors

Let $V$ and $W$ be vector spaces over $F$, and $V^{*}$ the dual space of $V$ (@def:dual-space). For $\alpha \in V^{*}$ and $w \in W$, the map $v \mapsto \alpha(v) w$ is linear from $V$ to $W$, and its image is the line through $w$ when $\alpha \ne 0$ and $w \ne 0$. It depends bilinearly on the pair $(\alpha, w)$. By the universal property there is exactly one linear map
$$ \Phi : V^{*} \otimes W \to \operatorname{Hom}(V, W), \qquad \Phi(\alpha \otimes w)(v) = \alpha(v)\, w. $$ {#eq:tp-hom-map}

::: theorem thm:tp-hom (Linear maps are tensors)
If $V$ and $W$ are finite-dimensional, the map $\Phi$ of @eq:tp-hom-map is an isomorphism $V^{*} \otimes W \cong \operatorname{Hom}(V, W)$.
:::

::: proof
Let $e_1, \dots, e_n$ be a basis of $V$ with dual basis $\varepsilon_1, \dots, \varepsilon_n$ (@thm:dual-basis), and $f_1, \dots, f_m$ a basis of $W$. By @thm:tp-basis the tensors $\varepsilon_j \otimes f_i$ form a basis of $V^{*} \otimes W$. The map $\Phi(\varepsilon_j \otimes f_i)$ sends $e_j$ to $f_i$ and the other $e_k$ to 0, so its matrix is the matrix $E_{ij}$ with a single 1 in place $(i, j)$. These $mn$ matrices form a basis of the matrices of size $m \times n$, so the maps $\Phi(\varepsilon_j \otimes f_i)$ form a basis of $\operatorname{Hom}(V, W)$. A linear map that sends a basis to a basis is an isomorphism.
:::

::: lean thm:tp-hom
:::

The proof also says how to go back. A map $T$ with the matrix $[a_{ij}]$ in the two bases is
$$ T = \Phi\Bigl(\sum_{i, j} a_{ij}\, \varepsilon_j \otimes f_i\Bigr). $$ {#eq:tp-hom-coordinates}

The theorem fails in infinite dimension. The map $\Phi$ is still injective, but a finite sum $\sum_k \alpha_k \otimes w_k$ gives a map whose image lies in the span of the $w_k$, a map of finite rank. The identity map of $F[x]$ has infinite rank, so it is not in the image of $\Phi$.

The rank of a tensor in $V^{*} \otimes W$ now has a meaning for maps. A tensor $\sum_{k=1}^{r} \alpha_k \otimes w_k$ gives a map whose image lies in the span of $w_1, \dots, w_r$. By @prop:tp-rank-matrix and @eq:tp-hom-coordinates, the tensor rank of $\Phi^{-1}(T)$ is the rank of the matrix of $T$, which is the [[rank-of-map|rank]] of $T$. So a map of rank $r$ is a sum of $r$ maps of rank 1,
$$ T v = \alpha_1(v) w_1 + \dots + \alpha_r(v) w_r, $$
and no fewer terms will do. For real matrices the singular value decomposition $A = \sum_k \sigma_k u_k v_k^{\mathsf T}$ of A1 (@thm:svd) is such a sum, with orthonormal $u_k$ and $v_k$.

## Contraction

A tensor in $V^{*} \otimes V$ has a slot for a functional and a slot for a vector, and the functional can eat the vector. The bilinear map $(\alpha, v) \mapsto \alpha(v)$ gives a linear map on $V^{*} \otimes V$.

::: definition def:tp-contraction (Contraction)
The **tensor contraction** of $V^{*} \otimes V$ is the linear map $c : V^{*} \otimes V \to F$ with $c(\alpha \otimes v) = \alpha(v)$. More generally, in a tensor product of several factors that contains $V^{*}$ and $V$, the contraction of these two factors applies $c$ to them and does not change the other factors.
:::

::: lean def:tp-contraction
:::

On an operator $T$ of $V$, read as a tensor by @thm:tp-hom, the contraction gives a familiar number.

::: proposition prop:tp-trace-contraction (The trace is a contraction)
Let $V$ be finite-dimensional and $T \in \operatorname{End}(V)$. Then $\operatorname{tr} T = c(\Phi^{-1}(T))$.
:::

::: proof
Choose a basis $e_1, \dots, e_n$ of $V$ and let $[a_{ij}]$ be the matrix of $T$. By @eq:tp-hom-coordinates with $f_i = e_i$, $\Phi^{-1}(T) = \sum_{i, j} a_{ij}\, \varepsilon_j \otimes e_i$, and
$$ c\Bigl(\sum_{i, j} a_{ij}\, \varepsilon_j \otimes e_i\Bigr) = \sum_{i, j} a_{ij}\, \varepsilon_j(e_i) = \sum_i a_{ii} = \operatorname{tr} T. $$
:::

::: lean prop:tp-trace-contraction
:::

The contraction $c$ and the map $\Phi$ are defined without bases, so this gives the trace of an operator with no choice of basis. In A1 that independence needed the rule $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ (@prop:similar-trace).

The composition of maps is a contraction too. Take $\alpha \otimes w \in V^{*} \otimes W$ and $\gamma \otimes u \in W^{*} \otimes U$. Then
$$ \Phi(\gamma \otimes u) \circ \Phi(\alpha \otimes w) \colon v \mapsto \gamma(\alpha(v) w)\, u = \gamma(w)\, \alpha(v)\, u, $$
so the composite is $\Phi(\gamma(w)\, \alpha \otimes u)$. The functional $\gamma$ of the second map has eaten the vector $w$ of the first map. By linearity, composition is the contraction of the middle factors $W$ and $W^{*}$ in $V^{*} \otimes W \otimes W^{*} \otimes U$.

In coordinates, a contraction is a sum over a repeated index: $\operatorname{tr} A = \sum_i a_{ii}$ and $(AB)_{ik} = \sum_j a_{ij} b_{jk}$. @fig:tp-contraction shows the same operations in pictures, as quantum physics and machine learning draw them. A tensor is a box with one string for each slot, and a contraction joins two strings.

::: figure fig:tp-contraction {fig=a2-tp-contraction width=1}
Tensors as boxes and strings. (a) A map $T : V \to W$ as a tensor in $V^{*} \otimes W$, with a string $V$ in and a string $W$ out. (b) The composite $ST$: the $W$ string of $T$ runs into $S$, which contracts the $W$ slot of $T$ with the $W^{*}$ slot of $S$. (c) The trace of $T \in \operatorname{End}(V)$: the out string is joined to the in string, no free string is left, and the result is a number.
:::

The picture (c) gives a proof of $\operatorname{tr}(ST) = \operatorname{tr}(TS)$ for $S : W \to V$ and $T : V \to W$: both are the closed loop through the two boxes, read from different starting points. @exr:tp-trace-cyclic asks for the same proof in symbols.

::: check chk:tp-hom
1. Which matrix is $\Phi(\varepsilon_1 \otimes e_2 + \varepsilon_2 \otimes e_2)$ for $V = W = F^2$ with the standard basis?
2. Find $c\bigl((\varepsilon_1 + 2\varepsilon_2) \otimes (3e_1 - e_2)\bigr)$.
3. What is the rank of the tensor $\Phi^{-1}(I_n)$ in $V^{*} \otimes V$ for $V = F^n$?
:::
