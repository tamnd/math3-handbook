---
title: The tautological bundle
---

A point of $\mathbb{R}P^n$ is a line through the origin of $\mathbb{R}^{n+1}$. So each point of $\mathbb{R}P^n$ carries a line with it, the point itself seen as a subspace. These lines form a line bundle over $\mathbb{R}P^n$, and the Möbius band is its first case.

::: definition def:vbd-tautological (Tautological bundle)
The **tautological bundle** over $\mathbb{R}P^n$ is
$$ \gamma^1_n = \{ ([\mathbf{x}], \mathbf{v}) \in \mathbb{R}P^n \times \mathbb{R}^{n+1} : \mathbf{v} \in \mathbb{R}\mathbf{x} \} , \qquad ([\mathbf{x}], \mathbf{v}) \mapsto [\mathbf{x}] . $$ {#eq:vbd-tautological}
The fibre over $[\mathbf{x}]$ is the line $\mathbb{R}\mathbf{x}$ itself. More generally, the tautological bundle $\gamma^k(\mathbb{R}^n)$ over the Grassmannian $\mathrm{Gr}(k, \mathbb{R}^n)$ of @def:smf-grassmannian has the fibre $S$ over the point $S$.
:::

The bundle $\gamma^1_n$ is a line subbundle of the product $\mathbb{R}P^n \times \mathbb{R}^{n+1}$. On the affine chart $U_i = \{ x^i \ne 0 \}$ of @eq:smf-affine-chart, the section
$$ s_i[\mathbf{x}] = \Big( [\mathbf{x}], \ \frac{\mathbf{x}}{x^i} \Big) $$
does not depend on the choice of $\mathbf{x}$ on the line, and it spans the fibre. In the chart, $\mathbf{x}/x^i$ is the vector $\mathbf{v}$ of @thm:smf-projective, with the entry $1$ at the place $i$ and the chart coordinates elsewhere, so $s_i$ is smooth. By @thm:vbd-frame-trivial it gives the local trivialization $\Phi_i([\mathbf{x}], \mathbf{v}) = ([\mathbf{x}], v^i)$ over $U_i$, since $\mathbf{v} = v^i \, \mathbf{x}/x^i$. The transition functions follow: if $\mathbf{v} = c\,\mathbf{x}/x^j$, then $v^i = c\,x^i/x^j$. So
$$ g_{ij}[\mathbf{x}] = \frac{x^i}{x^j} , \qquad [\mathbf{x}] \in U_i \cap U_j . $$ {#eq:vbd-tautological-transition}
This quotient does not depend on the choice of $\mathbf{x}$, and it is never $0$ on $U_i \cap U_j$. The cocycle condition is $(x^i/x^j)(x^j/x^l) = x^i/x^l$.

## The case n = 1

The space $\mathbb{R}P^1$ is a circle. The map $h(\cos t, \sin t) = [\cos\tfrac{t}{2} : \sin\tfrac{t}{2}]$ is a diffeomorphism $S^1 \to \mathbb{R}P^1$: a change of $t$ by $2\pi$ changes the vector $(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})$ to its negative, which is the same line. As the point goes once round $S^1$, the line turns through half a revolution. The fibre of $\gamma^1_1$ turns with it, so it comes back flipped, as in the Möbius band.

::: proposition prop:vbd-tautological-mobius (The tautological bundle over the projective line)
The map
$$ [t, v] \mapsto \Big( \big[ \cos\tfrac{t}{2} : \sin\tfrac{t}{2} \big], \ v \big( \cos\tfrac{t}{2}, \sin\tfrac{t}{2} \big) \Big) $$ {#eq:vbd-tautological-mobius}
is a bundle isomorphism from the Möbius band $E_1$ to $\gamma^1_1$ over the diffeomorphism $h$. So $\gamma^1_1$ is a Möbius band.
:::

::: proof
The map is well defined: the other name $[t + 2\pi, -v]$ of the point goes to the line of $-(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})$, the same line, and to the vector $-v \cdot (-(\cos\tfrac{t}{2}, \sin\tfrac{t}{2}))$, the same vector. Write $F$ for the map. It is linear on each fibre, and on the fibre over $(\cos t, \sin t)$ it is $v \mapsto v\,\mathbf{x}$ with $\mathbf{x} = (\cos\tfrac{t}{2}, \sin\tfrac{t}{2}) \ne \mathbf{0}$, a linear isomorphism of $\mathbb{R}$ onto the line $\mathbb{R}\mathbf{x}$. Since $h$ is bijective, $F$ is bijective. Near a point with $\cos\tfrac{t}{2} \ne 0$, use the trivialization @eq:vbd-mobius-chart of $E_1$ and the trivialization $\Phi_1$ of $\gamma^1_1$. In these, $F$ reads $(t, v) \mapsto (h(t), \, v\cos\tfrac{t}{2})$, with $h$ read in a chart. This is smooth, and its Jacobian matrix is triangular with the diagonal entries $h'(t) \ne 0$ and $\cos\tfrac{t}{2} \ne 0$. Near a point with $\sin\tfrac{t}{2} \ne 0$, use $\Phi_2$ in the same way. So $F$ is a bijective local diffeomorphism by @thm:tgt-inverse-function, and its inverse is smooth.
:::

@exr:vbd-tautological-rp1 checks the same fact with the transition function @eq:vbd-tautological-transition. @fig:vbd-tautological draws the lines of $\gamma^1_1$ and the band that they form.

::: figure fig:vbd-tautological {fig=g4-vbd-tautological width=1.0}
(a) Lines through the origin of $\mathbb{R}^2$ at the angles $\tfrac{t}{2}$ for $t = 0, \tfrac{\pi}{6}, \dots, \tfrac{11\pi}{6}$, the fibres of $\gamma^1_1$. (b) The same lines, of length $2$, placed over the points $(2\cos t, 2\sin t)$ of a circle, with the line at the angle $\tfrac{t}{2}$ in the plane of the radius and the vertical. Together they form a Möbius band.
:::

## No section without a zero

::: proposition prop:vbd-tautological-nontrivial (The tautological bundle is not trivial)
For $n \ge 1$, each continuous section of $\gamma^1_n$ has a zero. So $\gamma^1_n$ is not trivial.
:::

::: proof
Let $s$ be a continuous section, and write $s[\mathbf{x}] = ([\mathbf{x}], \lambda(\mathbf{x})\,\mathbf{x})$ for $\mathbf{x} \in S^n$. Then $\lambda(\mathbf{x}) = \langle s[\mathbf{x}], \mathbf{x} \rangle$, with the second component of $s$, so $\lambda$ is a continuous function on $S^n$. The points $\mathbf{x}$ and $-\mathbf{x}$ give the same line, so $\lambda(-\mathbf{x})(-\mathbf{x}) = \lambda(\mathbf{x})\,\mathbf{x}$, and $\lambda(-\mathbf{x}) = -\lambda(\mathbf{x})$. Join $\mathbf{x}$ to $-\mathbf{x}$ by a path in $S^n$, which is connected for $n \ge 1$. Along the path $\lambda$ goes from $\lambda(\mathbf{x})$ to $-\lambda(\mathbf{x})$, so it is $0$ somewhere, by the intermediate value theorem. At that point $s$ is zero. By @thm:vbd-frame-trivial, a trivial line bundle has a section with no zero.
:::

The sections of $\gamma^1_n$ are the odd functions on $S^n$, in this sense. The same argument for $n = 1$ is the argument of @ex:vbd-mobius-section.

## The Grassmannian

The bundle $\gamma^k(\mathbb{R}^n)$ over $\mathrm{Gr}(k, \mathbb{R}^n)$ is a subbundle of $\mathrm{Gr}(k, \mathbb{R}^n) \times \mathbb{R}^n$ of rank $k$. On the chart $U_Q$ of a splitting $\mathbb{R}^n = P \oplus Q$, a subspace $S$ is the graph of a linear map $A \colon P \to Q$, by @eq:smf-grassmann-graph. For a basis $\mathbf{e}_1, \dots, \mathbf{e}_k$ of $P$, the vectors $s_i(S) = \mathbf{e}_i + A\mathbf{e}_i$ are a basis of $S$, and they are smooth in $S$, since the entries of $A$ are the chart coordinates. So $s_1, \dots, s_k$ is a local frame of $\gamma^k(\mathbb{R}^n)$ over $U_Q$. The orthogonal complements $S^\perp$ form a second subbundle, of rank $n - k$, and $\gamma^k(\mathbb{R}^n) \oplus (\gamma^k(\mathbb{R}^n))^\perp$ is the trivial bundle $\mathrm{Gr}(k, \mathbb{R}^n) \times \mathbb{R}^n$, as for $TM$ and $NM$ in @prop:vbd-normal-subbundle.

The tautological bundles are universal in the following sense. Let $M \subseteq \mathbb{R}^n$ be an embedded submanifold of dimension $k$. The Gauss map $G \colon M \to \mathrm{Gr}(k, \mathbb{R}^n)$, $G(p) = T_pM$, is smooth, and $G^*\gamma^k(\mathbb{R}^n) \cong TM$, since both have the fibre $T_pM$ at $p$. In the same way $G^*(\gamma^k(\mathbb{R}^n))^\perp \cong NM$. For a surface in $\mathbb{R}^3$, the plane $T_pM$ is fixed by its unit normal up to sign, and $G$ is the Gauss map of G3, read in $\mathbb{R}P^2 = \mathrm{Gr}(1, \mathbb{R}^3)$ through the normal line. Each vector bundle over a compact manifold is a pullback of some $\gamma^k(\mathbb{R}^n)$, for $n$ large, by a map that is unique up to homotopy when $n$ is large enough. This is the start of the theory of characteristic classes, in [@milnorstasheff1974].

::: check chk:vbd-tautological
1. Give the transition function $g_{12}$ of $\gamma^1_2$, as in @eq:vbd-tautological-transition, at the point $[1 : -2 : 3]$.
2. Is the section $[\mathbf{x}] \mapsto ([\mathbf{x}], \, x^1 \mathbf{x} / \lvert \mathbf{x} \rvert^2)$ of $\gamma^1_n$ well defined? Where is it zero?
3. What is the rank of $\gamma^2(\mathbb{R}^4)$, and the dimension of its base?
:::
