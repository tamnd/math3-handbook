---
title: Plumbing
---

Milnor's bundles have $H^4(W) = \mathbb{Z}$, so the signature of $W$ is only $\pm 1$. The proof needed the class $p_1$ to reach a number that is not $0$ modulo $7$. In this section we build a manifold $W$ with $p_1 = 0$ and the signature $8$. Then the equation says $45 \cdot 8 = 360 = 7p_2$, and $7$ does not divide $360$.

For this we look for a unimodular form with signature $8$ and even numbers on the diagonal. Its rank is at least $8$. We know such a form of rank $8$: the matrix $E_8$ of @ex:hndl-e8. There a diagram of eight knots gave a 4-manifold with this form. Here we do the same with 4-spheres.

## Two bundles and a square

Let $E_1$ and $E_2$ be the disc bundles of two oriented vector bundles of rank $m$ over $S^m$, $m \geq 2$. The fibre is $D^m$. Choose a disc in each base, and coordinates over it that keep the orientations of base and fibre and the length in the fibre. So $E_i$ contains a square $D^m \times D^m$ with points $(x, y)$, where $x$ lies in the base and $y$ in the fibre.

::: definition def:exot-plumbing (Plumbing) {lean="none: Mathlib has no gluing of manifolds with boundary"}
The **plumbing** of $E_1$ and $E_2$ is the space $E_1 \cup E_2$ in which the two squares are identified by
$$ (x, y) \in E_1 \quad \sim \quad (y, x) \in E_2 . $$ {#eq:exot-plumbing}
For a tree with a disc bundle over $S^m$ at each vertex we do this for each edge. The discs in one base that belong to different edges are disjoint.
:::

So the base directions of one bundle are the fibre directions of the other, as in @fig:exot-plumbing. The two zero sections cross in one point, the centre of the square, and they cross transversally.

::: figure fig:exot-plumbing {fig=g9-exot-plumbing width=1.0}
Plumbing in the lowest dimension, with intervals in the place of $m$-discs. (a) Two disc bundles, each with a square over a disc in its base. (b) The squares are identified after a change of the two factors. The zero sections $S_1$ and $S_2$ meet in one point. (c) The second bundle outside of the square is a handle on the first bundle. Its attaching sphere is the boundary of a fibre.
:::

*The smooth structure.* The space has a corner where the boundaries meet. We do not need a new smoothing, since the second bundle is a handle. Its base is $S^m = D_- \cup D_+$, where $D_-$ is the disc of the square. Then $E_2$ is $D_- \times D^m$ and $D_+ \times D^m$, glued by $(s, z) \sim (s, c(s)z)$ for $s \in S^{m-1}$, with a map $c \colon S^{m-1} \to SO(m)$. The first part is the square, and it lies in $E_1$ already. So
$$ E_1 \cup E_2 = E_1 \cup_\varphi (D_+ \times D^m) , \qquad \varphi(s, c(s)z) = (x, y) = (z, s) . $$ {#eq:exot-plumbing-handle}
The image of $\varphi$ is $D^m \times S^{m-1}$, a part of the boundary of $E_1$. So the plumbing is $E_1$ with an $m$-handle, and @lem:hndl-side gives the smooth structure. We take the collar in $E_1$ along the rays of its fibres, and the collar in the handle along the rays of $D_+$. The zero section of $E_2$ consists of the fibre of $E_1$ over the centre of the disc and of the core of the handle. With these collars it is a smooth sphere in the plumbing, and its normal bundle is $E_2$ without the boundary. The attaching sphere is the boundary of the fibre over the centre of the disc.

*Orientation.* Let $m$ be even. The map $(x, y) \mapsto (y, x)$ of $\mathbb{R}^m \times \mathbb{R}^m$ exchanges $m$ pairs of coordinates, so its determinant is $(-1)^m = 1$. So if $E_1$ and $E_2$ are oriented by base and fibre, the plumbing has an orientation that agrees with both.

*Trees.* Order the vertices of a tree such that each new vertex is joined to exactly one earlier one. The first bundle is $D_- \times D^m$ with one $m$-handle. Each further bundle is one more $m$-handle. By @ex:tubn-disc-product a plumbing along a tree with $r$ vertices is a disc $D^{2m}$ with $r$ handles of index $m$.

## The manifold with the form $E_8$

Now we plumb along the graph $E_8$ of @fig:exot-e8. The bundle at each vertex is the tangent bundle of $S^4$. It has the Euler number $\chi(S^4) = 2$. It is not trivial, but $TS^4 \oplus \varepsilon^1$ is.

::: proposition prop:exot-e8-plumbing (The $E_8$ plumbing) {lean="none: Mathlib has the determinant of the matrix but no plumbing of bundles"}
Let $W$ be the plumbing of eight copies of the unit disc bundle of $TS^4$ along the graph $E_8$, with the orientation above. Let $\Sigma_E = \partial W$.

1. $W$ is a compact simply connected 8-manifold. The eight zero sections are a basis of $H_4(W)$. In this basis the intersection form has the matrix $E_8$, and $\sigma(W) = 8$.
2. $p_1(TW) = 0$.
3. $\Sigma_E$ is a homotopy sphere of dimension $7$.
4. $\ell(\Sigma_E) = 6$. So $\Sigma_E$ is an exotic sphere.
:::

::: proof
*Part 1.* $W$ is $D^8$ with eight handles of index $4$. By @lem:hndl-core it is simply connected, and $H_k(W) = 0$ for $k \neq 0, 4$. Let $W_i$ be the plumbing of the first $i$ bundles. Since $H_3(W_{i-1}) = 0$, we have $H_4(W_i)/H_4(W_{i-1}) \cong H_4(W_i, W_{i-1}) \cong \mathbb{Z}$, and the core of the new handle is a generator. The zero section $S_i$ meets this handle exactly in the core. So the class of $S_i$ is a generator of the quotient. By induction $[S_1], \dots, [S_8]$ are a basis of $H_4(W)$.

By @lem:hndl-form-count the form counts crossings. A push of $S_i$ along a section of $TS^4$ gives $S_i \cdot S_i = \chi(S^4) = 2$, by @eq:oint-euler-zeros and @thm:oint-poincare-hopf. For an edge between $i$ and $j$ the spheres cross once, in the centre of a square. There $S_i$ is the $x$-plane, $S_j$ is the $y$-plane, and $W$ has the orientation of $(x, y)$. So $S_i \cdot S_j = 1$. Without an edge the spheres are disjoint. This is the matrix of @ex:hndl-e8. Its determinant is $1$, all its pivots are positive, and the signature is $8$.

*Part 2.* Since $H_3(W) = 0$, we have $H^4(W) = \operatorname{Hom}(H_4(W), \mathbb{Z})$. So a class of degree $4$ is $0$ if its restriction to each $S_i$ is $0$. Along $S_i$ the bundle $TW$ is the sum of $TS_i$ and the normal bundle, and both are $TS^4$. By @exr:vbd-tsn-sum $TS^4$ is trivial after we add a trivial line bundle. So $p_1(TS^4 \oplus TS^4) = 0$.

*Part 3, the homology.* By duality $H^k(W, \partial W) \cong H_{8-k}(W)$. This is $0$ except for $k = 4$ and $k = 8$. The groups $H^k(W)$ are $0$ except for $k = 0$ and $k = 4$. By @prop:hndl-radical the map $J \colon H^4(W, \partial W) \to H^4(W)$ has the matrix of the form in dual bases. The determinant is $1$, so $J$ is an isomorphism. The sequence of the pair now gives $H^k(\Sigma_E) = 0$ for $0 < k < 7$ and $H^7(\Sigma_E) \cong H^8(W, \partial W) = \mathbb{Z}$. With $H^0(\Sigma_E) = \mathbb{Z}$, duality in $\Sigma_E$ shows that it has the homology of $S^7$.

*Part 3, the fundamental group.* Turn the decomposition around. By @prop:hndl-dual $W$ comes from $\Sigma_E \times [0, 1]$ by eight handles of index $4$ and one handle of index $8$. By @lem:hndl-core and @thm:svk-van-kampen a handle of index at least $3$ does not change the fundamental group. So $\pi_1(\Sigma_E) \cong \pi_1(W) = 1$.

*Part 4.* By parts 1 and 2, $\ell(\Sigma_E) = 2 \cdot 0 - 8 \equiv 6$ modulo $7$. So $\Sigma_E$ is not diffeomorphic to $S^7$, with either orientation. By @thm:hcob-poincare it is homeomorphic to $S^7$.
:::

::: figure fig:exot-e8 {fig=g9-exot-e8 width=0.9}
The $E_8$ plumbing. (a) The graph: a middle vertex and three arms of the lengths $1$, $2$ and $4$. The number at each vertex is the Euler number of the bundle. (b) The eight zero sections. Two of them meet in one point if their vertices are joined by an edge.
:::

@fig:exot-e8 shows the graph and the eight spheres. We can also argue without the number $\ell$. Let $\Sigma_E$ be diffeomorphic to $S^7$. Then a disc $D^8$ closes $W$ to a smooth manifold $N$ with $\sigma(N) = 8$. By @lem:exot-signature-gluing $p_1^2[N] = 0$. The signature theorem says $360 = 45 \cdot 8 = 7p_2[N]$. But $360 = 7 \cdot 51 + 3$.

*The same graph one step lower.* With $TS^2$ in the place of $TS^4$ the construction gives the 4-manifold of @ex:hndl-e8. Its boundary has the homology of $S^3$, but it is not simply connected. The last part of the proof fails, since a handle of index $2$ changes the fundamental group.

*Which one is it?* So we have two constructions, and we can ask whether $\Sigma_E$ is one of Milnor's bundles. The numbers $\ell$ do not exclude it: $\ell(M_{4,-3}) = 48 \equiv 6$, with $k = 7$. In @sec:exot-table a finer number decides the question.

::: check chk:exot-plumbing
1. Plumb two copies of the disc bundle of $TS^4$ along the graph with one edge. What is the matrix of the form, and what is $H_3$ of the boundary?
2. Why is the plumbing along a graph with a cycle not simply connected?
3. Why is @prop:exot-e8-plumbing not true for the disc bundles of $\varepsilon^4$ in the place of $TS^4$? Which parts fail?
:::
