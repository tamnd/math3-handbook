---
title: Gauss's definition
---

Gauss did not start from the shape operator. He moved the normals of a region $R$ of a surface to the centre of the unit sphere, so that their tips fill a region $\mathbf{N}(R)$ of the sphere. He called its area the total curvature of $R$, and the ratio of the two areas at a point the measure of curvature. This section proves that his measure is $\lvert K \rvert$, and that its sign comes from the orientation.

## The area of the Gauss image

::: lemma lem:gcv-normal-cross (The cross product of the normal derivatives)
In a chart with the chart normal, $\mathbf{N}_u \times \mathbf{N}_v = K\,\mathbf{x}_u \times \mathbf{x}_v$.
:::

::: proof
Let $L$ be a linear map of the plane $T_{\mathbf{p}}S$, with the matrix $(l_{ij})$ in an orthonormal basis $\mathbf{e}_1$, $\mathbf{e}_2$. Then $L\mathbf{e}_1 \times L\mathbf{e}_2 = (l_{11}l_{22} - l_{21}l_{12})\,\mathbf{e}_1 \times \mathbf{e}_2 = \det L\;\mathbf{e}_1 \times \mathbf{e}_2$. Both sides of $L\mathbf{a} \times L\mathbf{b} = \det L\;\mathbf{a} \times \mathbf{b}$ are bilinear and alternating in $\mathbf{a}$, $\mathbf{b}$, so it holds for all $\mathbf{a}, \mathbf{b} \in T_{\mathbf{p}}S$. Apply it with $L = -W$, $\mathbf{a} = \mathbf{x}_u$ and $\mathbf{b} = \mathbf{x}_v$. Then $L\mathbf{x}_u = \mathbf{N}_u$, $L\mathbf{x}_v = \mathbf{N}_v$, and $\det(-W) = \det W = K$ for a $2 \times 2$ matrix.
:::

::: lean lem:gcv-normal-cross
:::

The unit sphere $S^2$ has the outward normal $\mathbf{y}$ at the point $\mathbf{y}$, so its normal at $\mathbf{N}(\mathbf{p})$ is $\mathbf{N}(\mathbf{p})$. By the lemma, $\langle \mathbf{N}_u \times \mathbf{N}_v, \mathbf{N} \rangle = K\,\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$. So where $K > 0$ the Gauss map keeps the orientation, and where $K < 0$ it reverses it.

::: theorem thm:gcv-area-ratio (Gauss curvature as a ratio of areas)
Let $\mathbf{x} \colon U \to S$ be a chart, let $\mathbf{p} = \mathbf{x}(u_0, v_0)$ with $K(\mathbf{p}) \ne 0$, and let $Q_1, Q_2, \ldots$ be regions in $U$ that contain $(u_0, v_0)$ and whose diameters tend to $0$. Put $R_n = \mathbf{x}(Q_n)$. Then for large $n$ the Gauss map is one to one on $R_n$, and
$$ \lim_{n \to \infty} \frac{A(\mathbf{N}(R_n))}{A(R_n)} = \lvert K(\mathbf{p}) \rvert . $$
:::

::: proof
The differential $d\mathbf{N}_{\mathbf{p}} = -W_{\mathbf{p}}$ has the determinant $K(\mathbf{p}) \ne 0$, so it is an isomorphism. By @thm:rsf-inverse-function, $\mathbf{N}$ is a diffeomorphism from a neighbourhood $V$ of $\mathbf{p}$ onto an open set of $S^2$. Choose an open disc $D$ about $(u_0, v_0)$ with $\mathbf{x}(D) \subseteq V$. On $D$ the map $\mathbf{y} = \mathbf{N} \circ \mathbf{x}$ is one to one, and $\mathbf{y}_u \times \mathbf{y}_v = \mathbf{N}_u \times \mathbf{N}_v \ne \mathbf{0}$ by the lemma. By @prop:rsf-injective-regular it is a chart of $S^2$.

For large $n$, $Q_n \subseteq D$. By @eq:ffm-area for the chart $\mathbf{y}$ and the lemma,
$$ A(\mathbf{N}(R_n)) = \iint_{Q_n} \lVert \mathbf{N}_u \times \mathbf{N}_v \rVert \, du\,dv = \iint_{Q_n} \lvert K \rvert \, \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert \, du\,dv . $$
Let $m_n$ and $M_n$ be the smallest and the largest value of $\lvert K \circ \mathbf{x} \rvert$ on $Q_n$. Then $m_n A(R_n) \le A(\mathbf{N}(R_n)) \le M_n A(R_n)$. The function $\lvert K \circ \mathbf{x} \rvert$ is continuous and the diameters of the $Q_n$ tend to $0$, so $m_n$ and $M_n$ tend to $\lvert K(\mathbf{p}) \rvert$.
:::

The same computation shows that on a region where $\mathbf{N}$ is one to one, the total curvature $\iint_R K\,dA$ is the area of $\mathbf{N}(R)$ with a sign: plus where $K > 0$ and minus where $K < 0$. This is the definition of Gauss [@gauss1827, Article 6]. @fig:gcv-area-ratio shows two small regions of the torus and their images.

::: figure fig:gcv-area-ratio {fig=g3-gcv-area-ratio width=1.0}
Left: two small regions of the torus with $A = 2$ and $R = 0.8$, one on the outer half and one on the inner half. Right: their images under the Gauss map on the unit sphere. Each ratio of areas is within $3$ percent of $\lvert K \rvert$ at the centre of the region. The image of the outer region keeps the orientation, and that of the inner region reverses it.
:::

## Total curvature as an area

The Gauss map of the sphere of radius $r$ with the outward normal is $\mathbf{p} \mapsto \mathbf{p}/r$, a one to one map onto $S^2$. So the total curvature of each sphere is the area of $S^2$, which is $4\pi$. This agrees with $K = 1/r^2$ times the area $4\pi r^2$.

On the torus, the Gauss map $\mathbf{N}(u, v) = (\cos v\cos u, \cos v\sin u, \sin v)$ maps the outer half one to one onto $S^2$ without its two poles. The image has the area $4\pi$, and the orientation is kept. The inner half is mapped onto the same set, with the orientation reversed. This explains @prop:gcv-torus-total: the torus covers the sphere twice, with opposite signs.

A cylinder or a cone maps onto a curve of $S^2$, which has area $0$, and $K = 0$ at all its points. In general, where $K = 0$ the lemma gives $\mathbf{N}_u \times \mathbf{N}_v = \mathbf{0}$. There the Gauss map is not a local diffeomorphism, and near a parabolic circle, as in @fig:gmap-opening, it folds the surface over.

::: check chk:gcv-area-ratio
1. A region of the sphere of radius $2$ has the area $0.1$. Find the area of its Gauss image.
2. The outer half of the torus contains the region $0 \le v \le \pi/2$. Find its total curvature, and describe its Gauss image.
:::
