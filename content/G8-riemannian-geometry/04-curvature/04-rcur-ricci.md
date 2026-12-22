---
title: Ricci curvature and the decomposition
---

The tensor $R$ has $20$ free components for $n = 4$. Averages of sectional curvatures are easier to use, and they govern volumes.

::: definition def:rcur-ricci (Ricci and scalar curvature)
The **Ricci curvature** is the bilinear form $\operatorname{Ric}(Y, Z) = \operatorname{tr} \big( X \mapsto R(X, Y) Z \big)$, and the **scalar curvature** is its trace. In an orthonormal basis of $T_pM$
$$ \operatorname{Ric}(Y, Z) = \sum_i \langle R(e_i, Y) Z, e_i \rangle , \qquad \operatorname{scal} = \sum_j \operatorname{Ric}(e_j, e_j) . $$ {#eq:rcur-ricci}
An **Einstein metric** is a metric with $\operatorname{Ric} = \lambda g$ for a constant $\lambda$.
:::

By part 3 of @prop:rcur-symmetries the form $\operatorname{Ric}$ is symmetric. If $e_1 = v$ is a unit vector, then
$$ \operatorname{Ric}(v, v) = \sum_{i \ge 2} K(e_i, v) , \qquad \operatorname{scal} = \sum_{i \ne j} K(e_i, e_j) . $$ {#eq:rcur-averages}
So $\operatorname{Ric}(v, v)$ is $n - 1$ times the average of $K$ over the planes that contain $v$, and the scalar curvature is a sum over all pairs. For $n = 2$ these are $\operatorname{Ric} = K g$ and $\operatorname{scal} = 2K$. For constant curvature $k$ we get $\operatorname{Ric} = (n-1) k \, g$ and $\operatorname{scal} = n(n-1) k$.

::: example ex:rcur-einstein-product (An Einstein metric with different planes)
In $S^2 \times S^2$ take an orthonormal basis $e_1, e_2, f_1, f_2$ from the two factors. Only the planes of $e_1, e_2$ and of $f_1, f_2$ have curvature $1$, and the four others have $0$. So $\operatorname{Ric}(e_i, e_i) = \operatorname{Ric}(f_i, f_i) = 1$. The mixed terms vanish too, because $R$ is the sum of the tensors of the factors. Hence $\operatorname{Ric} = g$. The metric is Einstein, but the sectional curvature takes all values from $0$ to $1$. For $n = 3$ this cannot happen (@exr:rcur-einstein-three).
:::

## The second Bianchi identity

The derivative $\nabla R$ is defined by the product rule of @prop:lcc-induced:
$$ (\nabla_X R)(Y, Z)W = \nabla_X \big( R(Y, Z) W \big) - R(\nabla_X Y, Z) W - R(Y, \nabla_X Z) W - R(Y, Z) \nabla_X W . $$
For $\operatorname{Ric}$ the rule is the same. Its divergence is the $1$-form $(\operatorname{div} \operatorname{Ric})(Z) = \sum_i (\nabla_{e_i} \operatorname{Ric})(e_i, Z)$.

::: theorem thm:rcur-bianchi (Second Bianchi identity)
For all vectors $X, Y, Z, W$ at a point
$$ (\nabla_X R)(Y, Z) W + (\nabla_Y R)(Z, X) W + (\nabla_Z R)(X, Y) W = 0 . $$ {#eq:rcur-bianchi}
Consequently $\operatorname{div} \operatorname{Ric} = \frac{1}{2} \, d \operatorname{scal}$.
:::

::: proof
Take normal coordinates at $p$ (Section 3.3). There $g_{ij} = \delta_{ij}$ and $\nabla_i \partial_j = 0$ at $p$. By linearity let $X, Y, Z, W$ be $\partial_i, \partial_j, \partial_k, \partial_l$. At $p$ the last three terms in the definition of $\nabla R$ vanish, so
$$ (\nabla_i R)(\partial_j, \partial_k) \partial_l = \nabla_i \nabla_j \nabla_k \partial_l - \nabla_i \nabla_k \nabla_j \partial_l \quad \text{at } p . $$
Add the two cyclic terms, and collect the six products by their last index. The two that end with $\nabla_k$ are $\nabla_i \nabla_j \nabla_k \partial_l - \nabla_j \nabla_i \nabla_k \partial_l = R(\partial_i, \partial_j)(\nabla_k \partial_l)$. This is $0$ at $p$, because $R$ is a tensor and $\nabla_k \partial_l = 0$ at $p$. The other two pairs vanish for the same reason.

For the second claim write $R_{ijkl;m}$ for the components of $\nabla_{\partial_m} R$ at $p$. By @eq:rcur-ricci, $\operatorname{Ric}_{jk} = \sum_i R_{ijki}$. In $R_{jkli;i} + R_{kili;j} + R_{ijli;k} = 0$ put $l = k$, and sum over $i$ and $k$. The covariant derivative commutes with traces, because $\nabla g = 0$. By the symmetries $\sum_k R_{jkki} = \operatorname{Ric}_{ji}$, $\sum_{i,k} R_{kiki} = -\operatorname{scal}$ and $\sum_i R_{ijki} = \operatorname{Ric}_{jk}$. So
$$ \sum_i \operatorname{Ric}_{ij;i} - \partial_j \operatorname{scal} + \sum_k \operatorname{Ric}_{jk;k} = 0 . $$
The two sums are equal, and each is the $j$-th component of $\operatorname{div} \operatorname{Ric}$.
:::

A function $\lambda$ in place of the constant changes nothing for $n \ge 3$. This is **Schur's theorem on curvature**.

::: theorem thm:rcur-schur (Schur's theorem)
Let $M$ be connected with $n \ge 3$.

1. If $\operatorname{Ric} = \lambda g$ for a function $\lambda \colon M \to \mathbb{R}$, then $\lambda$ is constant, and $g$ is an Einstein metric.
2. If at each point all planes have the same sectional curvature $k(p)$, then $k$ is constant.
:::

::: proof
For 1, take traces: $\operatorname{scal} = n\lambda$. Since $\nabla g = 0$, we have $(\operatorname{div}(\lambda g))(Z) = \sum_i (e_i \lambda) \langle e_i, Z \rangle = d\lambda(Z)$. So @thm:rcur-bianchi reads $d\lambda = \frac{n}{2} \, d\lambda$. For $n \ne 2$ this gives $d\lambda = 0$, and on a connected manifold $\lambda$ is constant.

For 2, @cor:rcur-constant gives $\operatorname{Ric} = (n-1) k \, g$. By 1 the function $(n-1)k$ is constant.
:::

Both conditions are needed. For $n = 2$ the hypothesis of 2 is empty, and $K$ can be any function. On two disjoint spheres of different radii $k$ is not constant.

## The curvature operator

By the symmetries 1 and 3 there is one linear map $\hat{R} \colon \Lambda^2 T_pM \to \Lambda^2 T_pM$ with
$$ \langle \hat{R}(x \wedge y), z \wedge w \rangle = R(x, y, w, z) , \qquad \langle x \wedge y, z \wedge w \rangle = \langle x, z \rangle \langle y, w \rangle - \langle x, w \rangle \langle y, z \rangle . $$ {#eq:rcur-operator}
This is the **curvature operator**. It is symmetric, so it has an orthonormal basis of eigenvectors. For orthonormal $x, y$ we have $K(x, y) = \langle \hat{R}(x \wedge y), x \wedge y \rangle$. So the sectional curvatures at $p$ lie between the smallest and the largest eigenvalue of $\hat{R}$. For constant curvature $\hat{R} = k \cdot 1$. In $S^2 \times S^2$ the eigenvalues are $1, 1, 0, 0, 0, 0$. For $n \ge 4$ not every unit element of $\Lambda^2 T_pM$ is a product $x \wedge y$, so the sectional curvatures need not reach the two extreme eigenvalues.

## Three parts of the tensor

How much of $R$ does $\operatorname{Ric}$ know? For symmetric bilinear forms $h, k$ on $V$ let
$$ (h \odot k)(x, y, z, w) = h(x, w) k(y, z) + h(y, z) k(x, w) - h(x, z) k(y, w) - h(y, w) k(x, z) . $$ {#eq:rcur-odot}
You can check that $h \odot k \in \mathcal{R}(V)$. Constant curvature $k$ means $R = \frac{k}{2} \, g \odot g$.

::: proposition prop:rcur-decomposition (Scalar part, Ricci part and Weyl part)
Let $n \ge 3$. There is exactly one symmetric form $P$ and one $W \in \mathcal{R}(T_pM)$ whose Ricci form is $0$, with
$$ R = P \odot g + W , \qquad P = \frac{1}{n-2} \Big( \operatorname{Ric} - \frac{\operatorname{scal}}{2(n-1)} \, g \Big) . $$ {#eq:rcur-decomposition}
The forms $W$ of this kind are a space of dimension $\frac{1}{12} n(n+1)(n+2)(n-3)$. It is $0$ for $n = 3$ and $10$ for $n = 4$.
:::

::: proof
Let $\operatorname{Ric}(T)$ be the Ricci form of $T \in \mathcal{R}(T_pM)$. For symmetric $h$, put $x = w = e_i$ in $h \odot g$ and sum. This gives
$$ \operatorname{Ric}(h \odot g) = (\operatorname{tr} h) \, g + n h - h - h = (\operatorname{tr} h) \, g + (n-2) h . $$ {#eq:rcur-ricci-odot}
If this is $0$, then its trace $(2n - 2) \operatorname{tr} h$ is $0$, so $\operatorname{tr} h = 0$ and $h = 0$ for $n \ge 3$. Hence $h \mapsto \operatorname{Ric}(h \odot g)$ is an injective linear map from the symmetric forms to themselves, and it is bijective. So exactly one $P$ has $\operatorname{Ric}(P \odot g) = \operatorname{Ric}$, and then $W = R - P \odot g$. The given $P$ has $\operatorname{tr} P = \frac{\operatorname{scal}}{2(n-1)}$, and @eq:rcur-ricci-odot confirms it.

The map $\operatorname{Ric}$ from $\mathcal{R}(T_pM)$ to the symmetric forms is therefore onto, and its kernel has the dimension
$$ \frac{n^2(n^2 - 1)}{12} - \frac{n(n+1)}{2} = \frac{n(n+1)}{12} (n^2 - n - 6) = \frac{n(n+1)(n+2)(n-3)}{12} . $$
:::

The part $W$ is the **Weyl curvature tensor**. We can split $P$ once more, into a multiple of $g$ and a form of trace $0$. With $\operatorname{Ric}_0 = \operatorname{Ric} - \frac{\operatorname{scal}}{n} \, g$
$$ R = \frac{\operatorname{scal}}{2n(n-1)} \, g \odot g + \frac{1}{n-2} \operatorname{Ric}_0 \odot \, g + W . $$ {#eq:rcur-three-parts}
The first part is constant curvature, and a metric is Einstein exactly if the second part is $0$ and $\operatorname{scal}$ is constant. For $n = 3$ we have $W = 0$, so $\operatorname{Ric}$ determines $R$. For $n \ge 4$ it does not: $S^2 \times S^2$ and a sphere of the right radius both have $\operatorname{Ric} = g$. For $n = 2$ all of $R$ is in the first part. Section 4.7 shows that $W$ is not changed by $g \mapsto e^{2u} g$, up to the same factor.

::: check chk:rcur-ricci
1. Compute $\operatorname{Ric}$ and $\operatorname{scal}$ of $S^2 \times \mathbb{R}$. Is it Einstein?
2. Which radius has a sphere $S^4(r)$ with $\operatorname{Ric} = g$?
3. Where does the proof of @thm:rcur-schur use $n \ne 2$?
:::
