---
title: Varifolds
---

Let $\mathbf{G}(n, m)$ be the set of the $m$-dimensional subspaces of $\mathbb{R}^n$. For $S \in \mathbf{G}(n, m)$ let $P_S$ be the orthogonal projection onto $S$. We identify $S$ with the matrix $P_S$. The matrices $P$ with $P^T = P$, $P^2 = P$ and trace $m$ form a closed and bounded set of matrices, so $\mathbf{G}(n, m)$ is a compact metric space. We use the norm $|A| = \sqrt{\operatorname{tr}(A^T A)}$. Then $|P_S|^2 = m$, and
$$ |P_S - P_T|^2 = 2m - 2 \operatorname{tr}(P_S P_T) = 2 \operatorname{tr}(P_S P_{T^\perp}) . $$ {#eq:vrfd-plane-distance}
For two lines in the plane with the angle $\beta$ this is $2 \sin^2 \beta$.

::: definition def:vrfd-varifold (Varifold) {lean="none: Mathlib has no varifolds"}
An $m$-dimensional **varifold** in $U$ is a Radon measure $V$ on $U \times \mathbf{G}(n, m)$. Its *weight* is the Radon measure $\lVert V \rVert$ on $U$ with
$$ \lVert V \rVert(A) = V(A \times \mathbf{G}(n, m)) . $$ {#eq:vrfd-weight}
A sequence $V_j$ converges to $V$ if $\int \psi \, dV_j \to \int \psi \, dV$ for every $\psi \in C_c(U \times \mathbf{G}(n, m))$.
:::

The weight of a set is its *mass*. The support of $\lVert V \rVert$ is the smallest relatively closed set in $U$ that carries the weight. The factor $\mathbf{G}(n, m)$ is compact, so $\lVert V_j \rVert \to \lVert V \rVert$ weak-star when $V_j \to V$: take functions $\psi$ that do not depend on $S$.

Surfaces give varifolds. Let $M \subset U$ be $m$-rectifiable, and let $\theta \colon M \to (0, \infty)$ be measurable with $\int_{M \cap K} \theta \, d\mathcal{H}^m < \infty$ for every compact $K \subset U$. The set $M$ has a tangent plane at almost every point. To see this, cut $M$ into countably many parts that lie in compact subsets of $U$ and have $\theta \ge \frac1i$ for some $i$. Each part has finite measure, and @thm:rcfb-tangent applies to it; the parts have the same planes where they overlap by @cor:rcfb-locality.

::: definition def:vrfd-rectifiable (Rectifiable and integral varifolds) {lean="none: Mathlib has no varifolds"}
Let $M$ and $\theta$ be as above. The measure $V = \mathbf{v}(M, \theta)$ with
$$ \int \psi \, dV = \int_M \psi(x, T_xM) \, \theta(x) \, d\mathcal{H}^m(x) \qquad \text{for } \psi \in C_c(U \times \mathbf{G}(n, m)) $$ {#eq:vrfd-rectifiable}
is a **rectifiable varifold** with the *multiplicity* $\theta$. It is an *integral varifold* if $\theta(x)$ is a positive integer for $\mathcal{H}^m$-almost every $x \in M$. We write $\mathbf{v}(M)$ for $\theta = 1$.
:::

The weight is $\lVert V \rVert = \theta \, \mathcal{H}^m \llcorner M$. It determines the varifold. By @thm:rcfb-tangent and the Lebesgue points of $\theta$ the density $\Theta^m(\lVert V \rVert, x)$ of @def:hcov-density is $\theta(x)$ at almost every $x \in M$. So $M$ is up to a null set the set of points with a positive density. A rectifiable varifold contains no more than a surface with multiplicities. A general varifold does contain more, and limits lead to such varifolds.

::: example ex:vrfd-zigzag (The limit of zigzags)
Let $Z_k \subset \mathbb{R}^2$ be the graph over $[0, 1]$ of the zigzag function with the slopes $\pm 1$ and $k$ teeth of the height $\frac{1}{2k}$, as in @fig:vrfd-zigzag. Let $S_+$ and $S_-$ be the lines through $0$ with the angles $45°$ and $-45°$. The sets $Z_k$ come close to the segment $I = [0, 1] \times \{0\}$. Each of them has the length $\sqrt2$, half of it in the direction $S_+$ and half in the direction $S_-$. For $\psi \in C_c(\mathbb{R}^2 \times \mathbf{G}(2, 1))$ we get
$$ \int \psi \, d\mathbf{v}(Z_k) \to \int_I \sqrt2 \cdot \frac{\psi(x, S_+) + \psi(x, S_-)}{2} \, d\mathcal{H}^1(x) , $$ {#eq:vrfd-zigzag}
because $\psi$ is uniformly continuous. So the limit $V$ has the weight $\sqrt2 \, \mathcal{H}^1 \llcorner I$, and at each point of $I$ it has the two directions $S_+$ and $S_-$ with equal shares. The number $\sqrt2$ and the two directions remember the zigzags. The limit is not rectifiable, since at almost every point a rectifiable varifold has only one direction, the tangent of its set. Here this would be the direction of $I$, which has the share $0$.
:::

::: figure fig:vrfd-zigzag {fig=n20-vrfd-zigzag width=0.95}
Three zigzags with $2$, $4$ and $8$ teeth and the slopes $\pm 1$, and their limit. The sets tend to the segment, but every zigzag has the length $\sqrt2$. In the limit each point of the segment carries both directions.
:::

Compare this with other limits. The function of the zigzag tends to $0$ uniformly, and its derivative has only a weak limit. As sets of finite perimeter, the regions below the zigzags tend to the region below $I$, and the perimeter of the limit is smaller by the factor $\sqrt2$. A varifold keeps the full mass. For compact $K \subset U$ and open $W \Subset U$ @prop:hcov-weak-limits gives
$$ \limsup_j \lVert V_j \rVert(K) \le \lVert V \rVert(K) , \qquad \liminf_j \lVert V_j \rVert(W) \ge \lVert V \rVert(W) , $$ {#eq:vrfd-weights-limit}
and equality in both cases if the boundary of the set has the weight $0$ for $V$.

::: pitfall pit:vrfd-cancel (Varifolds do not cancel)
Take a disc twice, with the two opposite orientations. The sum of the two currents is $0$. The sum of the two varifolds is the disc with multiplicity $2$. This is right for a film with two layers. The price is that a varifold has no boundary operator. We find the edge of a varifold by its first variation, in the next section.
:::

## The image under a diffeomorphism

Let $\varphi \colon U \to U'$ be a diffeomorphism of class $C^1$. At a point $x$ it maps the plane $S$ to the plane $D\varphi(x) S$, and it multiplies the $m$-dimensional volume in $S$ by
$$ J_S \varphi(x) = \sqrt{\det \big( D\varphi(x) \tau_i \cdot D\varphi(x) \tau_j \big)_{i, j \le m}} , $$ {#eq:vrfd-jacobian}
where $\tau_1, \dots, \tau_m$ is an orthonormal basis of $S$ (@def:arco-jacobian). The *image* $\varphi_\# V$ is the varifold in $U'$ with
$$ \int \psi \, d(\varphi_\# V) = \int \psi \big( \varphi(x), D\varphi(x) S \big) \, J_S \varphi(x) \, dV(x, S) . $$ {#eq:vrfd-image}

::: proposition prop:vrfd-image (Images of surfaces) {lean="none: Mathlib has no varifolds"}
If $V = \mathbf{v}(M, \theta)$ is rectifiable, then $\varphi_\# V = \mathbf{v}(\varphi(M), \theta \circ \varphi^{-1})$.
:::

::: proof
Cut $M$ into countably many parts of finite measure in compact subsets of $U$. On each part $\varphi$ is Lipschitz, and it extends to a Lipschitz map on $\mathbb{R}^n$ (@thm:lipf-kirszbraun). So $\varphi(M)$ is $m$-rectifiable, and we can use the area formula on each part. By @thm:rcfb-c1 we can cover $M$, up to a null set, by countably many submanifolds $M_i$ of class $C^1$. By @thm:rcfb-tangent the tangent plane of $M$ is $T_xM_i$ at almost every $x \in M \cap M_i$. The submanifold $\varphi(M_i)$ has the tangent plane $D\varphi(x) T_xM_i$ at $\varphi(x)$. So the tangent plane of $\varphi(M)$ at $\varphi(x)$ is $D\varphi(x) T_xM$ for almost every $x \in M$. For $S = T_xM$ the number $J_S\varphi(x)$ is the Jacobian $J^M\varphi(x)$ of @thm:rcfb-area. Since $\varphi$ is injective, this theorem with $h(x) = \theta(x) \psi(\varphi(x), D\varphi(x)T_xM)$ is the claim; for a function $\psi$ with both signs use its positive and its negative part.
:::

For a dilation $\eta_{x,r}(y) = \frac{y - x}{r}$ the planes stay the same and $J_S \eta_{x,r} = r^{-m}$. The varifolds $(\eta_{x,r})_\# V$ are magnified pictures of $V$ at the point $x$.

::: check chk:vrfd-varifolds
1. Find $|P_S - P_T|$ for two orthogonal lines in the plane. Is a larger value possible for $m = 1$?
2. Let the zigzags have the slopes $\pm a$ instead of $\pm 1$. Which mass has the limit?
3. The varifold $V = \mathcal{H}^1 \llcorner I \otimes \delta_S$ has the segment $I$ of @ex:vrfd-zigzag as weight and the vertical line $S$ as direction at each point. Is it a varifold? Is it rectifiable?
:::
