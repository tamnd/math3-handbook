---
title: Solutions
---

## Check yourself

::: answer chk:lef-examples
1. $z^{-2} = z$ means $z^3 = 1$, so there are $3$ fixed points, and $1 - d = 1 - (-2) = 3$.
2. Let $\sigma \colon S^2 \setminus \{ N \} \to \mathbb{R}^2$ be the stereographic projection, and $c \neq 0$. Put $f(x) = \sigma^{-1}(\sigma(x) + c)$ and $f(N) = N$. It is continuous, homotopic to the identity through the same maps for $s c$, and $N$ is its only fixed point.
3. On $W$ the matrix is $\begin{pmatrix} 1 & 0 \\ 1 & 2 \end{pmatrix}$, with trace $3$. On $V / W$, $e_3 \mapsto e_1 + e_3 \equiv e_3$, with trace $1$. So $\operatorname{tr} \varphi = 4 = 1 + 2 + 1$.
:::

::: answer chk:lef-number
1. On $H_1 \cong \mathbb{Z}^2$ the matrix is $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$, with trace $2$, and $H_0$ gives $1$. So $L(f) = 1 - 2 = -1$.
2. For $n = 1$, @eq:lef-sphere reads $L(f) = 1 + (-1) \deg f$.
3. $X$ has the homology of a point, and each $f_*$ is the identity on $H_0(X; \mathbb{Q}) \cong \mathbb{Q}$. So $L(f) = 1$.
:::

::: answer chk:lef-simplicial-approximation
1. In the tetrahedron, $\operatorname{St} v$ is the sphere minus the closed triangle opposite $v$. In the subdivision, the star of $v$ is the open hexagon made of the $6$ small triangles at $v$, two in each of the $3$ triangles at $v$.
2. No: a simplicial map sends vertices to vertices. The map $g(0) = g(1) = 0$ is an approximation, since the midpoint has $x_0 = \frac{1}{2} > 0$ and lies in $\operatorname{St} 0$.
3. The image is a finite union of closed simplices of $\mathcal{S}^n$ of dimension at most $k < n$. It contains no point inside an $n$-simplex.
:::

::: answer chk:lef-theorem
1. A rotation by an angle that is not a multiple of $2 \pi$ has no fixed point. It is homotopic to the identity, so $L = 1 - 1 = 0$.
2. Collapse the circle $a$ to the base point and then rotate the circle $b$ by half a turn. Points of $b$ move, and the rest goes to the antipode of the base point in $b$. On $H_1$ the map sends $a \mapsto 0$ and $b \mapsto b$, so $L = 1 - 1 = 0$.
3. The maps of degree $1 = (-1)^{3+1}$. The antipodal map of $S^3$ has degree $1$ and no fixed point.
:::

::: answer chk:lef-tori
1. $\det(I + I) = 4$. The fixed points satisfy $2 x \in \mathbb{Z}^2$: they are $(0, 0)$, $(\frac{1}{2}, 0)$, $(0, \frac{1}{2})$ and $(\frac{1}{2}, \frac{1}{2})$.
2. $I - A = \begin{pmatrix} 0 & -1 \\ 0 & 0 \end{pmatrix}$ has determinant $0$. The point $(x, y)$ is fixed when $(x + y, y) - (x, y) \in \mathbb{Z}^2$, that is, $y \in \mathbb{Z}$. So the fixed points form the circle $y = 0$.
3. $(1 - a)(1 - d) - b c = 1 - (a + d) + (a d - b c)$. For $A^2$ this is $1 - 7 + 1 = -5$.
:::

::: answer chk:lef-euler
1. Only the torus. The surface $M_g$ has $\chi = 2 - 2 g$, which is $0$ only for $g = 1$, and the torus has the flows $x + t c$.
2. The group has order $4 > 2$, so part 3 of @prop:lef-free-action excludes it.
3. $\chi(X) = 3 \chi(X / G)$ by part 2 of @prop:lef-free-action.
:::

## Exercises

::: solution exr:lef-sphere-identity
1. $H_0$ and $H_n$ are $\mathbb{Q}$ and the identity acts by $1$, so $L(\mathrm{id}) = 1 + (-1)^n = \chi(S^n)$.
2. By @prop:cell-rpn, $H_k(\mathbb{R}P^n; \mathbb{Q})$ is $\mathbb{Q}$ for $k = 0$, and for $k = n$ when $n$ is odd. So $L(\mathrm{id})$ is $1$ for even $n$ and $0$ for odd $n$. For $\mathbb{C}P^n$, $L(\mathrm{id}) = n + 1$ by @prop:cell-cpn.
3. The theorem only says that $L(f) \neq 0$ forces a fixed point. When $L(f) = 0$ it says nothing.
:::

::: solution exr:lef-antipodal
1. $\deg a = (-1)^{n+1}$, so $L(a) = 1 + (-1)^n (-1)^{n+1} = 0$ for all $n$.
2. For odd $n$, view $S^n \subseteq \mathbb{C}^{(n+1)/2}$ and put $h_t(z) = e^{i \pi t} z$. Then $L(a) = L(\mathrm{id}) = 1 + (-1)^n = 0$, as in part 1.
3. $\deg r = -1$, so $L(r) = 1 - (-1)^n$: $0$ for even $n$ and $2$ for odd $n$. The fixed points are the points with that coordinate $0$, a sphere $S^{n-1}$.
:::

::: solution exr:lef-power-map
1. With one vertex at $1$ and one edge, $f_d$ is cellular, with $f_0 = (1)$ and $f_1 = (d)$. So $L(f_d) = 1 - d$.
2. Put the vertices at the $(d-1)$-th roots of unity, which $f_d$ fixes. An edge of angle $\frac{1}{d - 1}$ turns maps to an arc of $\frac{d}{d - 1} = 1 + \frac{1}{d - 1}$ turns from its first end. So $f_1(e_j) = e_j + \sum_i e_i$, with the diagonal entries $2$. Then $L(f_d) = (d - 1) - 2(d - 1) = 1 - d$.
3. A map homotopic to $f_d$ has $L = 1 - d \neq 0$.
:::

::: solution exr:lef-stars
1. $\operatorname{St} 0 = \{ x : x_0 > 0 \}$ is the closed triangle minus the closed edge $\{ 1, 2 \}$. The intersection is the set where all three coordinates are positive, the open triangle.
2. The images of the simplices are $\{ 0, 1 \}$, $\{ 0 \}$, $\{ 0, 1 \}$, $\{ 0, 1 \}$ and vertices, all simplices. The image of $|g|$ is the closed edge $|\{ 0, 1 \}|$.
3. $|f|(x_0, x_1, x_2) = (x_2, x_0, x_1)$, which is $x$ only at the barycenter $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$.
:::

::: solution exr:lef-rp2
1. $S^2$ is simply connected, so $f p \colon S^2 \to \mathbb{R}P^2$ lifts through the covering $p$, by the lifting criterion of Chapter 4.
2. If $\tilde{f}(x) = \pm x$, then $f(p(x)) = p(\tilde{f}(x)) = p(x)$.
3. The characteristic polynomial has degree $3$ and real coefficients, so it has a real root, with a real eigenvector $v$. The line of $v$ is fixed by the induced map.
:::

::: solution exr:lef-torus-matrix
1. $\det \begin{pmatrix} 0 & -2 \\ -3 & -3 \end{pmatrix} = -6$, so $L(f_A) = -6$.
2. $(A - I)(x, y) = (2 y, 3 x + 3 y)$ must be integral. So $y \in \{ 0, \frac{1}{2} \}$ and $x + y \in \frac{1}{3} \mathbb{Z}$. The $6$ points are $(0, 0)$, $(\frac{1}{3}, 0)$, $(\frac{2}{3}, 0)$, $(\frac{1}{6}, \frac{1}{2})$, $(\frac{1}{2}, \frac{1}{2})$, $(\frac{5}{6}, \frac{1}{2})$.
3. $\operatorname{tr} A^2 = 29$ and $\det A^2 = 4$, so $L(f_A^2) = 1 - 29 + 4 = -24$, and $f_A^2$ has $24$ fixed points.
:::

::: solution exr:lef-free-z3
1. $3 > 2$.
2. $\chi(S^{2n}) = 2$ would be $3 \chi(X / G)$, which is impossible for an integer $\chi(X / G)$.
3. On $S^1$ use the rotation by a third of a turn, and on $S^3$ the map $(z_1, z_2) \mapsto (\zeta z_1, \zeta z_2)$ with $\zeta = e^{2 \pi i / 3}$. Both are homotopic to the identity, so $L(g) = 1 - 1 = 0$ in both cases.
:::

::: solution exr:lef-contractible
1. $L(f) = 1$ by part 3 of @prop:lef-homotopy-invariance.
2. If $f = h g$ with $g \colon X \to C$ and $C$ contractible, then $g = \mathrm{id}_C \circ g$ is homotopic to a constant, and so is $f$. Use part 1.
3. If $f$ misses $y$, it factors through $S^n \setminus \{ y \} \cong \mathbb{R}^n$, which is contractible.
:::

::: solution exr:lef-klein
1. By @prop:shom-klein, $H_1(K) \cong \mathbb{Z} \oplus \mathbb{Z}/2$ and $H_2(K) = 0$. So $L(f) = 1 - t$.
2. Write $K = \mathbb{R}^2 / G$ for the group $G$ of the maps $(x, y) \mapsto ((-1)^n x + m, y + n)$. The map $s(x, y) = (x + \frac{1}{2}, y)$ satisfies $s g s^{-1} \in G$ for $g \in G$, so it induces a map of $K$. A fixed point needs $g(x, y) = (x + \frac{1}{2}, y)$ for some $g \in G$, so $n = 0$ and $m = \frac{1}{2}$, which is impossible. The loop $b$ goes to a loop of class $b - a$, so $t = 1$ and $L = 0$.
3. $L(f) = L(\mathrm{id}) = \chi(K) = 0$. The maps $(x, y) \mapsto (x, y + c)$ commute with $G$ for every $c$, so they induce a homotopy from the identity to the map with $c = \frac{1}{2}$. That map has no fixed point, since a fixed point would need $n = \frac{1}{2}$.
:::

::: solution exr:lef-surface-maps
1. The rational groups are $H_0 \cong \mathbb{Q}$, $H_1 \cong \mathbb{Q}^{2g}$ and $H_2 \cong \mathbb{Q}$, and $f_*$ is the identity on $H_0$, since $M_g$ is path-connected. So $L(f) = 1 - \operatorname{tr} B + d$.
2. The rotation preserves the orientation of $\mathbb{R}^3$ and sends the outward normal of $M_g$ at each point to the outward normal at the image, so it preserves the orientation of $M_g$ and $d = 1$. With $B = -I$, $\operatorname{tr} B = -2g$ and $L(f) = 2g + 2$. This is the number of fixed points, the points of $M_g$ on the line. Near each of them $f$ turns the tangent plane by $\pi$, and each counts with the index $1$.
3. Then $L(f) = 2 - 2g \neq 0$, and @thm:lef-lefschetz applies, since $M_g$ is a finite CW complex.
:::

::: solution exr:lef-degree-square
1. The vertex $k$ of $\operatorname{Sd} \mathcal{S}$ has the star of angles between $\frac{k-1}{6}$ and $\frac{k+1}{6}$. The map $z \mapsto z^{-2}$ sends it onto the arc between $-\frac{k+1}{3}$ and $-\frac{k-1}{3}$, the star of the vertex $-k$ modulo $3$.
2. Each edge of $\mathcal{S}$ is covered by two edges against the orientation, so $p = 0$, $q = 2$ and $\deg = -2$.
3. The star of a vertex of $\operatorname{Sd}^r \mathcal{S}$ at the angle $\frac{k}{3 \cdot 2^r}$ maps to the arc of half-width $\frac{1}{2^r}$ about $\frac{k}{2^r}$. It lies in the star of a vertex $\frac{j}{3}$ when $|\frac{k}{2^r} - \frac{j}{3}| \le \frac{1}{3} - \frac{1}{2^r}$. For $r = 1$ the arc is the whole circle minus a point. For $r = 2$ and $k = 2$ the centre $\frac{1}{2}$ has the distance $\frac{1}{6} > \frac{1}{12}$ from each vertex. For $r = 3$ every point is within $\frac{1}{6} \le \frac{5}{24}$ of a vertex, so a nearest vertex works.
:::

::: solution exr:lef-hopf-trace-proof
1. The vectors are independent, and there are $\dim Z_k + \dim B_{k-1} = \dim C_k$ of them. The map $\varphi_k$ preserves $B_k$ and $Z_k$, so its matrix is block upper triangular. The diagonal blocks are $\varphi_k|_{B_k}$, $\varphi_*$ on $Z_k / B_k = H_k(C)$, and the map on $C_k / Z_k$, which $\partial$ conjugates to $\varphi_{k-1}|_{B_{k-1}}$. The sum telescopes as in the proof of @lem:lef-chain-trace.
2. The matrices of $f_k \otimes \mathbb{Z}/p$ are those of $f_k$ modulo $p$. By part 1 over $\mathbb{Z}/p$, the sum of traces on $H_k(X; \mathbb{Z}/p)$ is $\sum_k (-1)^k \operatorname{tr} f_k$ modulo $p$, which is $L(f)$ by @thm:lef-hopf-trace.
3. The sum is $1 - 1 + 1 = 1 = L(\mathrm{id})$.
:::

::: solution exr:lef-approximation-proof
1. $|\mathcal{K}| \subseteq \mathbb{R}^{m+1}$, and $x_v$ is a coordinate. The closure of an open simplex is the closed simplex, and $\operatorname{St} v$ is a finite union of open simplices.
2. The open stars of $\mathcal{L}$ cover $|\mathcal{L}|$, and they are open by part 1, so their preimages form an open cover. The space $|\mathcal{K}|$ is a compact metric space, so @thm:cpt-lebesgue-number gives $\delta$, with each ball $B(x, \delta)$ in one set of the cover. A set $A$ of diameter less than $\delta$ that contains a point $a$ lies in $B(a, \delta)$.
3. By @lem:exc-diameter, $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K} \le (\frac{n}{n+1})^r \operatorname{mesh} \mathcal{K}$, which tends to $0$. The same lemma applied to $\operatorname{Sd}^r \mathcal{K}$ shows that the mesh does not grow with $r$.
4. If $x \in \operatorname{St} v$, then $v$ is a vertex of the carrier of $x$, so $x$ and $v$ lie in one closed simplex, and $|x - v| < \delta$. So $\operatorname{St} v \subseteq B(v, \delta)$, which lies in some $f^{-1}(\operatorname{St} w)$, and we put $g(v) = w$. Then @lem:lef-approximation-close shows that $g$ is simplicial and homotopic to $f$.
5. If $x_v > 0$, then $|g|(x) = \sum_u x_u e_{g(u)}$ has the coordinate at least $x_v > 0$ at $g(v)$.
6. For $r = 0$, $\operatorname{St} 0 = [0, 1)$ contains $0$ and $\frac{1}{2}$, with $f(0) = 0 \notin \operatorname{St} 1$ and $f(\frac{1}{2}) = 1 \notin \operatorname{St} 0$. For $r = 1$, put $g(0) = 0$, $g(\frac{1}{2}) = 1$ and $g(1) = 0$. Then $f([0, \frac{1}{2})) = [0, 1)$, $f((0, 1)) = (0, 1]$ and $f((\frac{1}{2}, 1]) = [0, 1)$ lie in the right stars.
:::

::: solution exr:lef-torus-proof
1. The sets are $\varnothing$, $\{ 1 \}$, $\{ 2 \}$ and $\{ 1, 2 \}$, giving $1 - a_{11} - a_{22} + \det A$.
2. The empty set gives $1$, the singletons $-(0 + 0 + 1)$, the pairs $0 + 0 + 0$, and the whole set $-\det A = -1$. The sum is $-1$, and $\det(I - A) = -1$ by expansion along the last row.
3. The kernel of $A - I$ is a nonzero subspace of $\mathbb{R}^n$. Its points are fixed, and a line through $0$ has infinitely many distinct points modulo $\mathbb{Z}^n$.
:::

::: solution exr:lef-periodic-count
1. $\det(I - A^n) = 1 - t_n + 1 = 2 - t_n$ and $t_n = \lambda^n + \lambda^{-n} > 2$. The numbers $\lambda^{\pm 1}$ are the roots of $x^2 - 3 x + 1$, which gives the recursion.
2. $t_n = 2, 3, 7, 18, 47, 123, 322$, so $N_1, \ldots, N_6 = 1, 5, 16, 45, 121, 320$.
3. A point with $f^n x = x$ has a least period $d$ dividing $n$. So $P_1, \ldots, P_6 = 1, 4, 15, 40, 120, 300$. The points of least period $n$ fall into orbits of $n$ points each.
:::

::: solution exr:lef-lefschetz1926
1. The points $(z, z^d)$ with $z^d = z$, which number $|d - 1|$.
2. $\det = 1 - d = L(f_d)$.
3. At each crossing the graph has slope $3$ and the diagonal slope $1$, so the pair of tangent directions has the same orientation each time. Each crossing counts $-1$, and the sum $-2$ is the intersection number $1 - 3$ of part 2.
:::

::: solution exr:lef-hopf1929
1. If $x$ has the carrier $s$, then $|f|(x)$ has the carrier $f(s)$. A fixed point gives $f(s) = s$.
2. Compose $r$ with the rotation by $\pi$ about the vertical axis. The composite is the antipodal map, and the rotation is homotopic to the identity.
3. $L(f) = 1 + \deg f = 0$ gives $\deg f = -1 = \deg a$. By Hopf's theorem $f \simeq a$, which has no fixed point.
:::

::: solution exr:lef-compute
1. `Number` gives $2$, $0$ and $1$, and so does `HomologyTraces`.
2. The counts are $1, 5, 16, 45, 121, 320, 841, 2205, \ldots$, up to $228826125$ for $n = 20$, and `TorusFixed` agrees for $n \le 8$.
3. There are $120$ such matrices, $60$ with $\det(I - A) = 1$ and $60$ with $\det(I - A) = -1$.
:::

::: solution exr:lef-lean-cat
`Matrix.det_fin_two` expands the determinant, and `simp` evaluates the entries of $I - A$ and the arithmetic.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

example : Matrix.det ((1 : Matrix (Fin 2) (Fin 2) ℤ) - !![2, 1; 1, 1]) = -1 := by
  simp [Matrix.det_fin_two]
```
:::
