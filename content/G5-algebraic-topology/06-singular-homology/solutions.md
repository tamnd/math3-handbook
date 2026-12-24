---
title: Solutions
---

## Check yourself

::: answer chk:shom-examples
1. $12 - 30 + 20 = 2$, the same value as for the cube and the tetrahedron.
2. The boundaries of degree $1$ are the multiples of $a + b - c$. The chain $a + b$ is not such a multiple, so it is not a boundary. The chain $a + b - c$ is $\partial \sigma$, so it is a boundary.
3. The rank is $E - V + 1 = 14 - 10 + 1 = 5$.
:::

::: answer chk:shom-chain-complex
1. $\partial_2$ is injective, so $H_2 = 0$. All of $C_1$ are cycles, and the boundaries are $3 \mathbb{Z} \oplus 0$, so $H_1 \cong \mathbb{Z}/3 \oplus \mathbb{Z}$. Since $\partial_1 = 0$, $H_0 = \mathbb{Z}$.
2. $f_*[z] = [f(z)] = [0] = 0$ for each cycle $z$. Here $f = f' = 0$, and $\partial s + s \partial = 0 = f' - f$ for $s = 0$.
3. $b_0 = 4 - 3 = 1$, $b_1 = 6 - 3 - 3 = 0$ and $b_2 = 4 - 3 = 1$, with no torsion. So $H_0 \cong \mathbb{Z}$, $H_1 = 0$ and $H_2 \cong \mathbb{Z}$. These are the counts of the boundary of a tetrahedron, as in @ex:shom-tetrahedron.
:::

::: answer chk:shom-simplicial
1. $\partial [v_0, v_1, v_2, v_3] = [v_1, v_2, v_3] - [v_0, v_2, v_3] + [v_0, v_1, v_3] - [v_0, v_1, v_2]$. The boundary of this sum has twelve terms. The edge $[v_i, v_j]$ occurs in the two triangles that contain it, once with each sign. For example, $[v_2, v_3]$ occurs with $+$ in $\partial [v_1, v_2, v_3]$ and with $-$ in $-\partial [v_0, v_2, v_3]$. So the sum is $0$.
2. Take two triangles $[v_0, v_1, v_2]$ with the same three faces, glued along their boundaries. This needs $3$ vertices and $3$ edges. No structure with two triangles needs fewer: each edge lies on two sides of triangles, so $2E = 3F = 6$, and $\chi(S^2) = 2$ then gives $V = 3$.
3. The boundaries are $m \, \partial \sigma + n \, \partial \tau = (n - m)(a - b) + (m + n) c$. For $c$ we need $n = m$ and $m + n = 1$, which has no integer solution. For $2 c$ take $m = n = 1$: $\partial (\sigma + \tau) = 2c$.
:::

::: answer chk:shom-singular
1. Each face $\sigma \circ \delta_i$ is the constant $1$-simplex $c_x$ at $x$, so $\partial \sigma = c_x - c_x + c_x = c_x$.
2. The path components are $[1, 2]$, $\{ 0 \}$ and each point $1/n$ for $n \ge 2$. A path in the space cannot leave a point of the form $1/n$, since these points are isolated. A path that starts at $0$ is constant: its image is connected and contains $0$, and each connected set that contains $0$ and another point would contain a whole interval. So $H_0$ is free abelian of rank $\aleph_0$, by @thm:shom-h0.
3. $H_0(X) \cong \mathbb{Z}^2$, so $\tilde{H}_0(X) \cong \mathbb{Z}$.
:::

::: answer chk:shom-invariance
1. The point $x$ is the singular $0$-simplex $\Delta^0 \to X$ with the value $x$. Then $P x$ is the path $t \mapsto F(x, t)$ from $f(x)$ to $g(x)$, and $\partial P x = g(x) - f(x)$.
2. With $G = F \circ (\sigma \times \mathrm{id})$, @eq:shom-prism gives $P \sigma = G \circ [v_0, w_0, w_1] - G \circ [v_0, v_1, w_1]$. The two triangles cut the square $\Delta^1 \times I$ along the diagonal from $v_0$ to $w_1$.
3. The cone on the circle is contractible, so its homology is that of a point: $H_0 \cong \mathbb{Z}$ and $H_n = 0$ for $n \ge 1$.
:::

::: answer chk:shom-hurewicz
1. Part 3 gives $(f \cdot g) \cdot k \sim (f \cdot g) + k$ and $f \cdot g \sim f + g$, so $(f \cdot g) \cdot k \sim f + g + k$.
2. $h(a b a^{-1} b^{-1}) = [a] + [b] - [a] - [b] = 0$, and $h(a^2 b^{-1}) = 2 [a] - [b]$.
3. The lens space $L(7, r)$, for any $r$ prime to $7$.
:::

::: answer chk:shom-comparison
1. The Euler characteristic is $V - E = b_0 - b_1$ by @eq:shom-euler, and $b_0 = k$ by @thm:shom-h0. So $b_1 = E - V + k$, and $b_n = 0$ for $n \ge 2$.
2. The complex has one vertex, so it is connected and $b_0 = 1$. Then $1 - 3 + 2 = 0 = 1 - 1 + b_2$, so $b_2 = 0$.
3. The table gives $(b_0, b_1, b_2) = (1, 0, 1)$ for $S^2$, $(1, 2, 1)$ for $T^2$, $(1, 0, 0)$ with torsion $\mathbb{Z}/2$ for $\mathbb{R}P^2$, and $(1, 1, 0)$ with torsion $\mathbb{Z}/2$ for $K$. No two of these agree.
:::

## Exercises

::: solution exr:shom-dd-triangle
1. $\partial [0, 1, 2] = [1, 2] - [0, 2] + [0, 1]$. Then $\partial \partial [0, 1, 2] = (2 - 1) - (2 - 0) + (1 - 0)$. The vertex $0$ occurs as $+0$ and $-0$, the vertex $1$ as $-1$ and $+1$, and the vertex $2$ as $+2$ and $-2$. So the sum is $0$.
2. $D_1$ is the matrix of @ex:shom-triangle, and $D_2$ is the column $(1, -1, 1)$ in the basis $[0, 1]$, $[0, 2]$, $[1, 2]$. The three rows of $D_1$ give $-1 + 1 + 0 = 0$, $1 + 0 - 1 = 0$ and $0 - 1 + 1 = 0$, so $D_1 D_2 = 0$.
3. $c = (3, 3, 1)$, $r_1 = 2$ and $r_2 = 1$, and all invariant factors are $1$. So $b_0 = 3 - 2 = 1$, $b_1 = 3 - 2 - 1 = 0$ and $b_2 = 1 - 1 = 0$. The homology is $\mathbb{Z}$, $0$, $0$. The space is a triangle, which is convex and so contractible. By @thm:shom-simplicial-singular and @cor:shom-contractible its homology is that of a point.
:::

::: solution exr:shom-three-points
1. $\Delta^n$ is path connected, so its image under a map to $X$ is one point. So there are exactly three singular $n$-simplices, the constant maps with the values $p$, $q$ and $r$. Each face of a constant simplex is constant with the same value. So $C(X) = C(\{ p \}) \oplus C(\{ q \}) \oplus C(\{ r \})$ as chain complexes.
2. By @thm:shom-point and part 1, $H_0(X) \cong \mathbb{Z}^3$ and $H_n(X) = 0$ for $n \ge 1$. Then $\tilde{H}_0(X) \cong \mathbb{Z}^2$, and $\tilde{H}_n(X) = 0$ for $n \ge 1$.
3. A path in $\mathbb{Q}$ has a connected image. A connected subset of $\mathbb{Q}$ with two points $x < y$ would contain an irrational number between them. So each path is constant, and the path components are the points. By @thm:shom-h0, $H_0(\mathbb{Q})$ is the free abelian group on the countable set $\mathbb{Q}$.
:::

::: solution exr:shom-triangle-boundary
1. $c = (3, 3)$ and $D_1$ is the matrix of @ex:shom-triangle, with $r_1 = 2$ and invariant factors $1$, $1$. So $H_0 \cong \mathbb{Z}$ and $H_1 \cong \mathbb{Z}^{3 - 2} = \mathbb{Z}$, generated by $[0, 1] + [1, 2] - [0, 2]$.
2. One vertex $v$ and one edge $e$ with $\partial e = v - v = 0$. So $H_0 = \mathbb{Z} v$ and $H_1 = \mathbb{Z} e$.
3. $\partial e = \partial f = w - u$ for the two edges $e$ and $f$. Then $r_1 = 1$, so $H_0 \cong \mathbb{Z}$, and the cycles are the multiples of $e - f$. So $H_1 = \mathbb{Z} (e - f)$. In all three cases the result is $H_0 \cong H_1 \cong \mathbb{Z}$, as @thm:shom-simplicial-singular predicts.
:::

::: solution exr:shom-euler-count
The icosahedron gives $12 - 30 + 20 = 2$. It is a triangulation of $S^2$, with $b_0 = b_2 = 1$ and $b_1 = 0$, so @eq:shom-euler gives $1 - 0 + 1 = 2$.

For the cylinder, put the vertices $0$, $1$, $2$ on the bottom circle and $3$, $4$, $5$ on the top circle. Take the triangles $\{0, 1, 3\}$, $\{1, 3, 4\}$, $\{1, 2, 4\}$, $\{2, 4, 5\}$, $\{0, 2, 5\}$ and $\{0, 3, 5\}$. The edges are the $6$ edges of the two circles and the $6$ slanted edges, so $E = 12$. Then $V - E + F = 6 - 12 + 6 = 0$. The cylinder is homotopy equivalent to $S^1$, with $b_0 = b_1 = 1$, and $1 - 1 = 0$.
:::

::: solution exr:shom-lean-triangle
The product is a $3 \times 1$ matrix of integers, so each entry can be computed. The tactic `decide` evaluates the three entries and checks that each is $0$.

```lean
import Mathlib.LinearAlgebra.Matrix.Notation

def d1 : Matrix (Fin 3) (Fin 3) ℤ := !![-1, -1, 0; 1, 0, -1; 0, 1, 1]

def d2 : Matrix (Fin 3) (Fin 1) ℤ := !![1; -1; 1]

example : d1 * d2 = 0 := by
  decide
```

A proof that does not use `decide` takes the entries one at a time: `ext i j; fin_cases i <;> fin_cases j <;> rfl`.
:::

::: solution exr:shom-wedge
1. $\partial a = \partial b = v - v = 0$, so $H_0 = \mathbb{Z} v$ and $H_1 = \mathbb{Z} a \oplus \mathbb{Z} b \cong \mathbb{Z}^2$. All higher groups are $0$.
2. A circle in a simplicial complex needs at least $3$ vertices. Take two triangle boundaries $\{0, 1, 2\}$ and $\{0, 3, 4\}$ that share the vertex $0$. Then $c = (5, 6)$ and the graph is connected, so $r_1 = 4$. So $H_0 \cong \mathbb{Z}$ and $H_1 \cong \mathbb{Z}^{6 - 4} = \mathbb{Z}^2$.
3. $\pi_1$ is free on $a$ and $b$ by @prop:svk-wedge, and its abelianization is $\mathbb{Z}^2$, as found. The kernel of $h$ is the commutator subgroup. It consists of the words in which the exponents of $a$ add up to $0$ and the exponents of $b$ add up to $0$, for example $a b a^{-1} b^{-1}$ and $a^2 b a^{-2} b^{-1}$.
:::

::: solution exr:shom-klein-again
1. Name the corners $P_0 = (0, 0)$, $P_1 = (1, 0)$, $P_2 = (1, 1)$ and $P_3 = (0, 1)$. The word $a a b b$ read counterclockwise puts $a$ from $P_0$ to $P_1$ and from $P_1$ to $P_2$, and $b$ from $P_2$ to $P_3$ and from $P_3$ to $P_0$. Cut along $P_0 P_2$. The triangle $P_0 P_2 P_3$ has the arrows $P_2 \to P_3 \to P_0$. If the diagonal points from $P_0$ to $P_2$, the three arrows go round a cycle. If it points from $P_2$ to $P_0$, the triangle $P_0 P_1 P_2$ has the cycle $P_0 \to P_1 \to P_2 \to P_0$. The other diagonal fails in the same way. With the centre $O$, take the four triangles $T_0 = [P_0, P_1, O]$, $T_1 = [P_1, P_2, O]$, $T_2 = [P_2, P_3, O]$ and $T_3 = [P_3, P_0, O]$. The corners are one vertex $v$, and the spokes are four edges $e_0, \ldots, e_3$ from $v$ to $O$. The order of each triangle agrees with the arrows on its sides, so this is a Delta complex.
2. The faces give $\partial T_0 = e_1 - e_0 + a$, $\partial T_1 = e_2 - e_1 + a$, $\partial T_2 = e_3 - e_2 + b$ and $\partial T_3 = e_0 - e_3 + b$. Also $\partial e_i = O - v$ and $\partial a = \partial b = 0$. So $r_1 = 1$ and $H_0 \cong \mathbb{Z}$. If $\sum m_i T_i$ is a cycle, the coefficients of $a$ and $e_1$ give $m_0 + m_1 = 0$ and $m_0 = m_1$, so $m_0 = m_1 = 0$, and then $m_2 = m_3 = 0$. So $H_2 = 0$ and $r_2 = 4$, and $b_1 = 6 - 1 - 4 = 1$. The cycles have the basis $a$, $b$, $e_1 - e_0$, $e_2 - e_1$, $e_3 - e_2$. The first three boundaries express the last three basis vectors as $-a$, $-a$ and $-b$. The fourth then becomes $2a + 2b = 0$. So $H_1 \cong \langle a, b \mid 2(a + b) \rangle \cong \mathbb{Z} \oplus \mathbb{Z}/2$, as in @prop:shom-klein.
3. The cycle $a + b$ has order $2$: it is the bottom side followed by the top side, two loops at $v$. Its double is $\partial (T_0 + T_1 + T_2 + T_3)$.
:::

::: solution exr:shom-chain-homotopic
1. $f \simeq f$ by $s = 0$. If $s$ gives $f \simeq f'$, then $-s$ gives $f' \simeq f$. If $s$ gives $f \simeq f'$ and $s'$ gives $f' \simeq f''$, then $\partial (s + s') + (s + s') \partial = (f' - f) + (f'' - f') = f'' - f$.
2. Since $g \partial = \partial g$, we get $\partial (g s) + (g s) \partial = g (\partial s + s \partial) = g f' - g f$.
3. A homotopy from $0$ to the identity is a map $s_0 \colon C_0 \to C_1$, $s_0(1) = k$. In degree $0$ it would give $\partial_1 s_0 (1) = 2k = 1$, which has no integer solution. So there is no such homotopy. Since $\partial_1$ is injective, $H_1(C) = 0$, and both maps induce $0$ on it. But $H_0(C) = \mathbb{Z}/2$, where the identity induces the identity and $0$ induces $0$. This agrees with @prop:shom-chain-homotopy.
:::

::: solution exr:shom-reduced-point
1. Each $C_n$ is $\mathbb{Z}$, with the constant simplex as generator, for $n \ge -1$. The map $\partial_n$ is $\sum_{i=0}^{n} (-1)^i$, which is $0$ for $n$ odd and $1$ for $n \ge 2$ even, and $\partial_0 = \varepsilon$ is the identity. So the complex is $\cdots \xrightarrow{1} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{1} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0$. At each place one of the two maps is an isomorphism and the other is $0$. So the kernel equals the image everywhere, and the complex is exact.
2. For $n \ge 1$ the two complexes agree in the degrees $n - 1$, $n$ and $n + 1$, so $\tilde{H}_n(X) = H_n(X)$. Also $H_0(X) \cong \tilde{H}_0(X) \oplus \mathbb{Z}$, and $\tilde{H}_{-1}(X) = 0$ since $\varepsilon$ is onto for $X \ne \emptyset$. So all reduced groups vanish exactly when $H_0(X) \cong \mathbb{Z}$ and $H_n(X) = 0$ for $n \ge 1$. By @thm:shom-h0, $H_0(X) \cong \mathbb{Z}$ means that $X$ has one path component.
3. Let $i$ be the inclusion of $\{ x_0 \}$ and $r$ the constant map, so $r \circ i$ is the identity. Then $C(X) = \operatorname{im} i_\sharp \oplus \ker r_\sharp$ as chain complexes, and $C(X) / C(\{ x_0 \}) \cong \ker r_\sharp$. So its homology is the kernel of $r_* \colon H_n(X) \to H_n(\{ x_0 \})$. For $n \ge 1$ the target is $0$, and the kernel is $H_n(X) = \tilde{H}_n(X)$. For $n = 0$ the map $r_*$ sends each class $[x]$ to $1$, so it is the map that $\varepsilon$ induces on $H_0(X)$. Its kernel is $\ker \varepsilon / B_0(X) = \tilde{H}_0(X)$.
:::

::: solution exr:shom-mobius
1. The corners form two vertices, $v = (0, 0) = (1, 1)$ and $w = (1, 0) = (0, 1)$. Let $b$ be the left side from $v$ to $w$, glued to the right side from $(1, 1)$ to $(1, 0)$. Let $e$ be the bottom from $v$ to $w$, $f$ the top from $w$ to $v$, and $c$ the diagonal from $(0, 0)$ to $(1, 1)$, a loop at $v$. The triangles $\sigma = [(0, 0), (1, 1), (1, 0)]$ and $\tau = [(0, 0), (0, 1), (1, 1)]$ have faces that agree with these arrows, so this is a Delta complex.
2. $\partial b = \partial e = w - v$, $\partial f = v - w$ and $\partial c = 0$, so $H_0 \cong \mathbb{Z}$ and $r_1 = 1$. The faces give $\partial \sigma = b - e + c$ and $\partial \tau = f - c + b$. The cycles have the basis $b - e$, $b + f$, $c$, and in this basis $\partial \sigma = (b - e) + c$ and $\partial \tau = (b + f) - c$. These two vectors and $c$ form a basis, so $H_1 \cong \mathbb{Z}$, generated by $c$. The two boundaries are independent, so $H_2 = 0$.
3. The band deformation retracts onto its middle circle, by @ex:htpy-mobius. So @thm:shom-homotopy-invariance and @cor:shom-h1-examples give $H_1 \cong \mathbb{Z}$, as found. The edge of the band is the cycle $e + f$, and $e + f = (b + c) + (c - b) = 2c$ modulo boundaries. So the edge is homologous to twice the generator.
:::

::: solution exr:shom-dunce-hat
1. Name the corners $P_0$, $P_1$, $P_2$ of the triangle. The word puts $a$ from $P_0$ to $P_1$, from $P_1$ to $P_2$, and from $P_0$ to $P_2$, since the last letter $a^{-1}$ runs from $P_2$ back to $P_0$. The three arrows agree with the order $P_0 < P_1 < P_2$. So the triangle $T = [P_0, P_1, P_2]$ needs no cut, and we get a Delta complex with one vertex, one edge and one triangle, with $d_0 T = d_1 T = d_2 T = a$.
2. $\partial a = 0$ and $\partial T = a - a + a = a$. So $H_0 \cong \mathbb{Z}$, $H_1 = \mathbb{Z} a / \mathbb{Z} a = 0$, and $H_2 = 0$ since $\partial (m T) = m a$.
3. @prop:cw-presentation gives $\pi_1 = \langle a \mid a a a^{-1} \rangle = \langle a \mid a \rangle = 1$, so $H_1 = 0$ by @thm:shom-hurewicz. A contractible space has the homology of a point, which agrees with part 2.
:::

::: solution exr:shom-compute-snf
1. The program prints $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ for the torus, $\mathbb{Z}$, $\mathbb{Z}/2$, $0$ for the projective plane, and $\mathbb{Z}$, $0$, $0$, $\mathbb{Z}$ for the boundary of the $4$-simplex. The test `TestTriangulations` in `homology_test.go` checks these values.
2. For the torus, $D_1$ has six invariant factors $1$ and $D_2$ has thirteen. For the projective plane, $D_1$ has five factors $1$, and $D_2$ has nine factors $1$ and one factor $2$. For the boundary of the $4$-simplex, $c = (5, 10, 10, 5)$, and the ranks are $4$, $6$, $4$, with all factors $1$. The Euler characteristic of the torus is $7 - 21 + 14 = 0 = 1 - 2 + 1$. For the projective plane it is $6 - 15 + 10 = 1 = 1 - 0 + 0$. For the boundary of the $4$-simplex it is $5 - 10 + 10 - 5 = 0 = 1 - 0 + 0 - 1$.
3. The counts become $c = (7, 21, 13)$, since each edge lies in a second triangle. The only $2$-cycles of the torus are the multiples of the signed sum of all $14$ triangles, and no nonzero one avoids the removed triangle. So $Z_2 = 0$, $b_2 = 0$ and $r_2 = 13$. The rank $r_1 = 6$ does not change, so $b_1 = 21 - 6 - 13 = 2$ stays. The torus minus an open triangle is homotopy equivalent to a wedge of two circles, and $\chi = 7 - 21 + 13 = -1 = 1 - 2$.
:::

::: solution exr:shom-prism-proof
1. Let $G = F \circ (\sigma \times \mathrm{id})$, and write $[\ldots]$ for $G \circ [\ldots]$. Then $P \sigma = [v_0, w_0, w_1] - [v_0, v_1, w_1]$. Its boundary is
$$ \big( [w_0, w_1] - [v_0, w_1] + [v_0, w_0] \big) - \big( [v_1, w_1] - [v_0, w_1] + [v_0, v_1] \big) . $$
The diagonal $[v_0, w_1]$ cancels. Here $[w_0, w_1] = g \circ \sigma$ and $[v_0, v_1] = f \circ \sigma$. The sides are $[v_0, w_0] = P(\sigma(e_0))$ and $[v_1, w_1] = P(\sigma(e_1))$, and $P \partial \sigma = [v_1, w_1] - [v_0, w_0]$. The sum is $\partial P \sigma + P \partial \sigma = g \circ \sigma - f \circ \sigma$.
2. Now $P \sigma = Q_0 - Q_1 + Q_2$ with $Q_0 = [v_0, w_0, w_1, w_2]$, $Q_1 = [v_0, v_1, w_1, w_2]$ and $Q_2 = [v_0, v_1, v_2, w_2]$. The twelve faces with their signs in $\partial P \sigma$ are
$$ \begin{aligned} & [w_0, w_1, w_2] - [v_0, w_1, w_2] + [v_0, w_0, w_2] - [v_0, w_0, w_1] \\ & - [v_1, w_1, w_2] + [v_0, w_1, w_2] - [v_0, v_1, w_2] + [v_0, v_1, w_1] \\ & + [v_1, v_2, w_2] - [v_0, v_2, w_2] + [v_0, v_1, w_2] - [v_0, v_1, v_2] . \end{aligned} $$
The two inner faces $[v_0, w_1, w_2]$ and $[v_0, v_1, w_2]$ cancel. By part 1 applied to the three edges of $\sigma$,
$$ P \partial \sigma = [v_1, w_1, w_2] - [v_1, v_2, w_2] - [v_0, w_0, w_2] + [v_0, v_2, w_2] + [v_0, w_0, w_1] - [v_0, v_1, w_1] . $$
This cancels the six faces over the sides of the prism. What remains is $[w_0, w_1, w_2] - [v_0, v_1, v_2] = g \circ \sigma - f \circ \sigma$.
3. Let $z$ be a $1$-cycle. Part 1, extended linearly, gives $g_\sharp z - f_\sharp z = \partial P z + P \partial z = \partial P z$. So $g_*[z] = f_*[z]$ in $H_1$. Part 2 gives the same result for $H_2$.
:::

::: solution exr:shom-hurewicz-proof
1. The proof of @thm:shom-hurewicz shows that $\Phi$ vanishes on $B_1(X)$. So $\Phi$ restricted to $Z_1(X)$ factors through $Z_1(X) / B_1(X) = H_1(X)$.
2. Take $\gamma_{x_0}$ constant. For a loop $f$ at $x_0$, $\bar{\Phi} \bar{h} (q[f]) = \Phi(f) = q[\langle f \rangle] = q[f]$, since $\langle f \rangle \simeq_p f$.
3. Let $z = \sum_k m_k \sigma_k$ be a cycle. Then $\bar{\Phi}[z] = \sum_k m_k \, q[\langle \sigma_k \rangle]$, and the computation of the proof that $h$ is onto gives $\bar{h} \bar{\Phi} [z] = h \big( \prod_k [\langle \sigma_k \rangle]^{m_k} \big) = [z]$.
4. Let $\gamma'_x$ be other paths, and put $\lambda(x) = q[\gamma'_x \cdot \bar{\gamma}_x]$, a loop class at $x_0$. For $\sigma$ from $x$ to $y$, $\gamma'_x \cdot \sigma \cdot \bar{\gamma}'_y \simeq_p (\gamma'_x \cdot \bar{\gamma}_x) \cdot (\gamma_x \cdot \sigma \cdot \bar{\gamma}_y) \cdot (\gamma_y \cdot \bar{\gamma}'_y)$. So $\Phi'(\sigma) = \Phi(\sigma) + \lambda(x) - \lambda(y)$. Extend $\lambda$ linearly to $C_0(X)$. Then $\Phi' = \Phi - \lambda \circ \partial$, and the two agree on the cycles.
:::

::: solution exr:shom-torus-ranks
1. Any two of the $7$ vertices span an edge, since $21 = \binom{7}{2}$. So the $1$-skeleton is the complete graph, which is connected. Then $b_0 = 1 = 7 - r_1$, so $r_1 = 6$.
2. Each edge lies in exactly two triangles. In $\partial z$, the coefficient of an edge is $\pm m \pm m'$, where $m$ and $m'$ are the coefficients of its two triangles. So a cycle has $m' = \pm m$. The six triangles at the vertex $0$ are $\{0, 1, 3\}$, $\{0, 2, 3\}$, $\{0, 2, 6\}$, $\{0, 4, 6\}$, $\{0, 4, 5\}$ and $\{0, 1, 5\}$. In this cyclic order each shares an edge with the next. The map $i \mapsto i + 1$ gives the same for each vertex. An edge lies in a triangle at each of its ends, and the $1$-skeleton is connected by part 1. So any two triangles are joined by a chain of triangles with common edges. So a cycle is fixed by one coefficient, and $Z_2$ has rank at most $1$. The rank is $1$, since $H^\Delta_2 \cong H_2(T^2) \cong \mathbb{Z}$ by @thm:shom-simplicial-singular and @prop:shom-torus. So $r_2 = 14 - 1 = 13$.
3. $b_1 = 21 - 6 - 13 = 2$. By @thm:shom-simplicial-singular and @cor:shom-h1-examples, $H^\Delta_1 \cong H_1(T^2) \cong \mathbb{Z}^2$, which has no torsion. So all invariant factors of $D_2$ are $1$.
:::

::: solution exr:shom-genus-two
1. Name the corners $P_0, \ldots, P_7$. All corners are one vertex. Cut along the diagonals $u_i$ from $P_0$ to $P_i$ for $i = 2, \ldots, 6$, and point each diagonal away from $P_0$. The sides at $P_0$ are $a_1$ from $P_0$ to $P_1$ and $b_2$ from $P_0$ to $P_7$, which also point away from $P_0$. So in each triangle $P_0 P_i P_{i+1}$ the corner $P_0$ comes first. The far side decides the order of the other two corners. This gives a Delta complex with $1$ vertex, $4 + 5 = 9$ edges and $6$ triangles.
2. Put $u_1 = a_1$ and $u_7 = b_2$. Let $\ell_i$ be the letter on the side $P_i P_{i+1}$, and $\eta_i = \pm 1$ its exponent, for $i = 1, \ldots, 6$. Let $T_i$ be the triangle on $P_0 P_i P_{i+1}$, and $y_i = \eta_i T_i$. Then $\partial y_i = \eta_i \ell_i + u_i - u_{i+1}$, so
$$ \partial y_1 = a_1 + b_1 - u_2 , \quad \partial y_2 = u_2 - a_1 - u_3 , \quad \partial y_3 = u_3 - b_1 - u_4 , $$
$$ \partial y_4 = u_4 + a_2 - u_5 , \quad \partial y_5 = u_5 + b_2 - u_6 , \quad \partial y_6 = u_6 - a_2 - b_2 . $$
All edges are cycles. The first five relations express $u_2, \ldots, u_6$ in terms of $a_1$, $b_1$, $a_2$, $b_2$, and then the sixth holds already. So $H_1 \cong \mathbb{Z}^4$, with the basis $a_1, b_1, a_2, b_2$, and $r_2 = 5$. The sum $y_1 + \cdots + y_6$ has boundary $0$, so $H_2 \cong \mathbb{Z}^{6 - 5} = \mathbb{Z}$. Also $H_0 \cong \mathbb{Z}$.
3. $\chi = 1 - 9 + 6 = -2 = 1 - 4 + 1$, which is $2 - 2g$ for $g = 2$, as in the table.
:::

::: solution exr:shom-poincare1900
1. Write $D_n = U \operatorname{diag}(d_1, \ldots, d_{r_n}, 0, \ldots) V$ with the invariant factors $d_i$ of $D_n$, and with $U$ and $V$ unimodular. Their determinants are $\pm 1$, so they stay invertible modulo $p$. So the rank of $D_n$ over $\mathbb{Z}/p$ is the number of $d_i$ not divisible by $p$. By @thm:shom-snf-homology, the factors $d_i > 1$ of $D_n$ are the torsion coefficients of $H_{n-1}$. So this rank is $r_n - t_{n-1}(p)$. Then $b_n^{(p)} = c_n - (r_n - t_{n-1}(p)) - (r_{n+1} - t_n(p)) = b_n + t_n(p) + t_{n-1}(p)$.
2. $\mathbb{R}P^2$ has $b = (1, 0, 0)$ and the torsion $\mathbb{Z}/2$ in $H_1$. So $b^{(2)} = (1, 1, 1)$ and $b^{(3)} = (1, 0, 0)$. The Klein bottle has $b = (1, 1, 0)$ and the torsion $\mathbb{Z}/2$ in $H_1$. So $b^{(2)} = (1, 2, 1)$ and $b^{(3)} = (1, 1, 0)$.
3. $\sum_n (-1)^n (t_n(p) + t_{n-1}(p)) = 0$, since each $t_n(p)$ occurs twice with opposite signs.
4. The prime $2$: $b_1^{(2)}(\mathbb{R}P^2) = 1$, while a point has $b_1^{(2)} = 0$.
:::

::: solution exr:shom-noether1925
1. Let $f(z) = z^2$. The loop $\omega_1$ that goes once round goes to $\omega_2$, and @lem:shom-paths, part 3, gives $\omega_2 \sim \omega_1 + \omega_1$. So $f_*[\omega_1] = 2 [\omega_1]$, and $f_*$ is multiplication by $2$. The Betti numbers are $b_1 = 1$ on both sides. They are the same for the identity and for $f$, so they do not see $f$.
2. $i_*$ sends the generator of $H_1(S^1)$ to $[a]$, so $i_*(m) = (m, 0)$ in the basis $[a]$, $[b]$. The map $q$ sends $a$ once round and $b$ to a point, so $q_*(m, n) = m$. Also $q_* \circ i_*$ is the identity, since $q \circ i$ is.
3. If $2x = 0$, then $2 f_*(x) = 0$ in $\mathbb{Z}$, so $f_*(x) = 0$. With the gluing of @prop:shom-klein, the map $(s, t) \mapsto e^{2 \pi i s}$ is well defined, since $(0, t)$ and $(1, 1 - t)$ go to the same point. Its fibres are the circles $s = \mathrm{const}$. It sends $a$ once round, so $f_*[a]$ is a generator, and $f_*$ is onto.
4. An isomorphism is a map between groups, and the theorem gives a particular one, natural in $X$. The numbers record only the isomorphism types of the two groups. They cannot say which classes correspond, how maps act, or what $\pi_1$ is when it is not abelian.
:::
