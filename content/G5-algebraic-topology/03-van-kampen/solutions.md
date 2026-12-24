---
title: Solutions
---

## Check yourself

::: answer chk:svk-examples
1. The map $(r_a)_*$ sends $[a]$ to $1$ and $[b]$ to $0$, so the class of $a \cdot b \cdot a^{-1} \cdot a \cdot a$ goes to $1 + 0 - 1 + 1 + 1 = 2$.
2. $a b b^{-1} a^{-1} b$ reduces to $b$, and $a^{-1} b a b^{-1} b a^{-1}$ reduces to $a^{-1} b a a^{-1}$ and then to $a^{-1} b$.
3. If $\varphi \colon G \to A$ is a homomorphism and $A$ is abelian, then $\varphi(g h g^{-1} h^{-1}) = \varphi(g) \varphi(h) \varphi(g)^{-1} \varphi(h)^{-1} = 1$, since the factors commute.
:::

::: answer chk:svk-free-product
1. The joined word is $x y y x x y y = x y^2 x^2 y^2$. Since $x^2 = 1$ it becomes $x y^4 = x y$. So the normal form is $x y$.
2. $\varphi(s t s) = \sigma \tau \sigma$ sends $x$ to $\sigma(\tau(-x)) = \sigma(1 + x) = -1 - x$, the reflection in $-\frac12$. Also $(s t s)^2 = s t s s t s = s t t s = s s = 1$.
3. A homomorphism out of $G_1 \ast_H G_2$ is a pair $\varphi_1$, $\varphi_2$ with $\varphi_1 i_1 = \varphi_2 i_2$, and then $\varphi_1 = \varphi_2 i_2 i_1^{-1}$ is fixed by $\varphi_2$. So $G_2$, with the maps $i_2 i_1^{-1} \colon G_1 \to G_2$ and $\mathrm{id} \colon G_2 \to G_2$, has the universal property of the pushout. Two pushouts of the same maps are isomorphic, by the uniqueness in the universal property.
:::

::: answer chk:svk-theorem
1. $U$ and $V$ are homeomorphic to $\mathbb{R}^2$ by stereographic projection, as in @prop:tmap-stereographic, so they are simply connected, and $U \cap V$ is path-connected. The theorem gives $\pi_1(S^2) \cong 1 \ast_{\pi_1(U \cap V)} 1 = 1$.
2. No. By @prop:svk-wedge the group is $F_3$, and $a b a^{-1} b^{-1} c$ is a reduced word other than the empty word, so it is not $1$ (@thm:pres-reduced-unique).
3. The path $g_i$ ends the loop $h_i$, which must lie in $U_i$, and starts the loop $h_{i+1}$, which must lie in $U_{i+1}$. So $g_i$ must lie in both sets.
:::

::: answer chk:svk-graphs
1. $9 - 6 + 1 = 4$, so the group is $F_4$.
2. No. Each maximal tree of a connected finite graph has $V - 1$ edges, so $E - V + 1 = 7 - 5 + 1 = 3$ edges lie outside it, whichever tree we take.
3. $4 \cdot 3^2 = 36$. The walk spells $a b b^{-1} a$, which reduces to $a^2$.
:::

::: answer chk:svk-cells
1. $\langle a, b \mid a^2 b^3 \rangle$. Its exponent matrix is $(2, 3)$, whose entries have the gcd $1$, so its Smith form is $(1, 0)$ and the abelianization is $\mathbb{Z}$.
2. The group of a point is trivial, and the theorem gives the trivial group divided by the class of the constant loop, which is trivial. This agrees with @prop:fgrp-sphere.
3. $\pi_1(Y) \cong \pi_1(S^1) \cong \mathbb{Z}$, by @prop:svk-higher-cells.
:::

::: answer chk:svk-surfaces
1. No. Number the vertices $v_0, \dots, v_6 = v_0$. The edges $a$ glue $v_0$ to $v_4$ and $v_1$ to $v_3$, the edges $b$ glue $v_1$ to $v_5$ and $v_2$ to $v_4$, and the edges $c$ glue $v_2$ to $v_0$ and $v_3$ to $v_5$. So there are two classes, $\{ v_0, v_2, v_4 \}$ and $\{ v_1, v_3, v_5 \}$. As in the warning, the glued boundary is a theta graph. Take the edge $a$ as a maximal tree. Then $b$ and $c$ give a basis of the free group of rank $2$, and the word becomes $b c b^{-1} c^{-1}$. So the group is $\langle b, c \mid b c b^{-1} c^{-1} \rangle \cong \mathbb{Z}^2$, and the abelianization is $\mathbb{Z}^2$. The hexagon is another word for the torus.
2. $N_4$, since $h - 1 = 3$.
3. The points of a segment of the retraction have the same angles of $z$ and $w$, so they all have the same projection. The set $W$ consists of the points whose projection is not on $k$.
:::

## Exercises

::: solution exr:svk-reduce-words
$a b b^{-1} a^{-1} b a \to a a^{-1} b a \to b a$. Next, $a b a^{-1} a b^{-1} b a^{-1} \to a b b^{-1} b a^{-1} \to a b a^{-1}$. Last, $b^{-1} a a^{-1} b a b a^{-1} b^{-1} \to b^{-1} b a b a^{-1} b^{-1} \to a b a^{-1} b^{-1}$. The images in $\mathbb{Z}^2$ are $(1, 1)$, $(0, 1)$ and $(0, 0)$. So only the third word maps to $0$. None of the three is $1$ in $F_2$, since each reduced form is a word other than the empty word, and each element has exactly one reduced form (@thm:pres-reduced-unique). The third word is a commutator: it is in the kernel of the map to $\mathbb{Z}^2$ but it is not $1$.
:::

::: solution exr:svk-theta
Take $p$ as the basepoint. Then $\gamma_{e_2} = e_2 \cdot \bar{e}_1$ and $\gamma_{e_3} = e_3 \cdot \bar{e}_1$, since the path in $T$ from $q$ back to $p$ is $\bar{e}_1$. By @thm:svk-graph-free, $\pi_1(\Theta, p)$ is free on $[\gamma_{e_2}]$ and $[\gamma_{e_3}]$, so it is $F_2$. The loop $e_2 \cdot \bar{e}_3$ is homotopic to $e_2 \cdot \bar{e}_1 \cdot e_1 \cdot \bar{e}_3 = \gamma_{e_2} \cdot \bar{\gamma}_{e_3}$, so its class is $[\gamma_{e_2}][\gamma_{e_3}]^{-1}$.
:::

::: solution exr:svk-cube-rank
Name the vertices by the strings $000, \dots, 111$, with an edge between two strings that differ in one place. Take the seven edges from $000$ to $100$, $010$ and $001$, from $100$ to $110$ and $101$, from $010$ to $011$, and from $110$ to $111$. They form a tree that contains all $8$ vertices, so it is a maximal tree. The five edges outside it join $010$ to $110$, $001$ to $101$, $001$ to $011$, $101$ to $111$, and $011$ to $111$. So $\pi_1(X) \cong F_5$, and $E - V + 1 = 12 - 8 + 1 = 5$.
:::

::: solution exr:svk-lean-commutator
Mathlib has a `DecidableEq` instance on `FreeGroup α`, which compares the reduced words, and `decide` runs it.

```lean
import Mathlib.GroupTheory.FreeGroup.Reduce

open FreeGroup

example : (of 0 * of 1 * (of 0)⁻¹ * (of 1)⁻¹ : FreeGroup (Fin 2)) ≠ 1 := by
  decide
```
:::

::: solution exr:svk-pseudo-projective
Let $\varphi(z) = z^n$ on $S^1$, and let $Y = S^1 \cup_\varphi D^2$. Two points of $S^1$ have the same image under $\varphi$ exactly when $z^n = w^n$, that is, when $w = e^{2 \pi i k / n} z$ for some $k$. These are the classes of the relation generated by $z \sim e^{2 \pi i / n} z$. Now argue with two inverse maps, as in the proof of @lem:svk-polygon. The map $\varphi$ is onto, and it is closed since $S^1$ is compact and Hausdorff, so it is a quotient map (@prop:spq-closed-surjection). The quotient map $D^2 \to X_n$, on the boundary circle, is constant on the fibres of $\varphi$. So it gives a continuous map $S^1 \to X_n$ (@thm:spq-quotient-universal), and with the quotient map on $D^2$ a continuous map $Y \to X_n$. In the other direction, the map $D^2 \to Y$ is constant on the classes of $X_n$, so it gives a continuous map $X_n \to Y$. The two maps are inverse to each other, so $X_n$ is homeomorphic to $Y$, and by @ex:svk-cyclic its group is $\mathbb{Z}/n$. Groups of different orders are not isomorphic, so the spaces $X_n$ have different homotopy types (@thm:fgrp-homotopy-invariance). The space $X_2$ glues $z$ to $-z$, so it is the projective plane.
:::

::: solution exr:svk-sphere-wedge-circle
For $S^2 \vee S^1$, take the basepoint of $S^2$ at the north pole, with an open cap as its neighbourhood, and a small open arc round the basepoint of $S^1$. Both deformation retract onto the basepoint. So @prop:svk-wedge gives $\pi_1(S^2) \ast \pi_1(S^1) = 1 \ast \mathbb{Z} \cong \mathbb{Z}$. For $S^1 \vee S^2 \vee \mathbb{R}P^2$ take the basepoint of $\mathbb{R}P^2$ at the image of the centre of the disc, with the image of a small open disc round it, which retracts radially onto the centre. The group is $\mathbb{Z} \ast 1 \ast \mathbb{Z}/2 \cong \mathbb{Z} \ast \mathbb{Z}/2$. It is not abelian: with generators $a$ of $\mathbb{Z}$ and $t$ of $\mathbb{Z}/2$, the reduced words $a t$ and $t a$ differ.
:::

::: solution exr:svk-two-lines
Each line through the origin is a union of rays from $0$, so $X$ is a union of open rays from $0$. The deformation retraction $(x, t) \mapsto (1 - t) x + t x / |x|$ of $\mathbb{R}^3 \setminus \{ 0 \}$ onto $S^2$ (@prop:htpy-punctured-space) moves each point along its ray. So it restricts to a deformation retraction of $X$ onto $S^2$ minus the four points $\pm u$, $\pm v$ where the lines meet $S^2$. Rotate so that $u$ and $v$ lie on the equator. The stereographic projection from $u$ maps $S^2 \setminus \{ u \}$ homeomorphically onto the plane through $0$ perpendicular to $u$, as in @prop:tmap-stereographic. It maps the equator minus $u$ onto a line, so the three points $-u$, $v$, $-v$ go to three points on one line. A homeomorphism $(x, y) \mapsto (h(x), y)$ of the plane, with $h$ piecewise linear and increasing, moves them to $(-1, 0)$, $(0, 0)$ and $(1, 0)$. Let $U = \{ x < \frac12 \}$ minus the first two points and $V = \{ x > \frac14 \}$ minus the third. A map $(x, y) \mapsto (k(x), y)$, with $k$ an increasing homeomorphism of $(-\infty, \frac12)$ onto $\mathbb{R}$ that sends $-1$ to $-1$ and $0$ to $1$, maps $U$ onto the plane minus $(\pm 1, 0)$. So $\pi_1(U) \cong F_2$ by @ex:svk-figure-eight. The set $V$ is a convex set minus a point, so $\pi_1(V) \cong \mathbb{Z}$, and $U \cap V$ is a convex strip. So $\pi_1(X) \cong F_2 \ast \mathbb{Z} \cong F_3$. If the two lines are parallel, $X$ is the plane minus two points, times $\mathbb{R}$. By @prop:fgrp-product its group is $F_2 \times 1 \cong F_2$.
:::

::: solution exr:svk-dihedral-index-two
By @thm:pres-dyck there is a homomorphism $\varepsilon \colon G \to \mathbb{Z}/2$ with $\varepsilon(s) = \varepsilon(t) = 1$, since $s^2$ and $t^2$ go to $0$. It sends a reduced word to its length mod $2$. So the words of even length form its kernel, a subgroup of index $2$, since $\varepsilon$ is onto. By @ex:svk-infinite-dihedral each element is $c^k$ or $c^k t$ with $c = t s$. Now $\varepsilon(c^k) = 0$ and $\varepsilon(c^k t) = 1$, so the kernel is $\{ c^k \}$, the subgroup generated by $c$, or by $c^{-1} = s t$. The map $\varphi$ sends $c^k$ to the translation by $k$, so the powers of $c$ are all different, and the kernel is isomorphic to $\mathbb{Z}$.
:::

::: solution exr:svk-rp2-wedge
Take the basepoint of each $\mathbb{R}P^2$ at the image of the centre of the disc. The image of a small open disc round the centre is open and retracts radially onto the centre, so @prop:svk-wedge applies. The group is $\mathbb{Z}/2 \ast \mathbb{Z}/2$, the infinite dihedral group of @ex:svk-infinite-dihedral. If $s$ and $t$ are the generators, then $t s$ has infinite order, since $\varphi(t s)$ is the translation $x \mapsto x + 1$.
:::

::: solution exr:svk-abelianize-compute
`Reduce` returns `ba`, `abA` and `abAB`. `Abelianize` gives these results. For $\langle a, b \mid a^3 b^{-2} \rangle$ the matrix is $(3, -2)$, with gcd $1$, so the group is $\mathbb{Z}$. For $\langle a, b \mid a^2 b^2 \rangle$ the matrix $(2, 2)$ becomes $(2, 0)$ when we subtract the first column from the second, so the group is $\mathbb{Z} \oplus \mathbb{Z}/2$. For $\langle a, b, c \mid a^2 b^4 c^6 \rangle$ the gcd of the row is $2$, so the group is $\mathbb{Z}^2 \oplus \mathbb{Z}/2$. For $\langle a, b \mid a b a^{-1} b^{-2} \rangle$ the row is $(0, -1)$, so the group is $\mathbb{Z}$. For the last group the rows are $(0, 0, 0)$ and $(2, 0, -3)$, with the Smith form diagonal $(1)$, so the group is $\mathbb{Z}^2$.
:::

::: solution exr:svk-klein-mobius
Let $F \colon F(a, b) \to F(x, y)$ send $a \mapsto x y$ and $b \mapsto y^{-1}$. Then $F(a b a b^{-1}) = x y y^{-1} x y y = x^2 y^2$. Let $G \colon F(x, y) \to F(a, b)$ send $x \mapsto a b$ and $y \mapsto b^{-1}$. Then $G(x^2 y^2) = a b a b b^{-1} b^{-1} = a b a b^{-1}$. So by @thm:pres-dyck both maps pass to the presented groups. Also $G F(a) = a b b^{-1} = a$, $G F(b) = b$, $F G(x) = x y y^{-1} = x$ and $F G(y) = y$. So the induced maps are inverse isomorphisms, since a homomorphism is fixed by its values on generators.
:::

::: solution exr:svk-arcs-circle
Both $U$ and $V$ are homeomorphic to an open interval, so they are contractible, and $\pi_1(U) \ast \pi_1(V)$ is trivial. But $\pi_1(S^1) \cong \mathbb{Z}$ (@thm:fgrp-circle), so $\Phi$ is not onto. The intersection $U \cap V$ is the upper open half circle, which contains $i$, together with the lower one. In the proof of part 1, a loop round the circle has break points $f(s_i)$ on the lower half circle, and there is no path $g_i$ in $U \cap V$ from $i$ to such a point. Each loop at $i$ in $U$ or in $V$ is nullhomotopic there, so each product of such loops is nullhomotopic in $S^1$, and the loop that runs once round is not.
:::

::: solution exr:svk-universal-proof
Define $\varphi$ on all words by $\varphi(g_1, \dots, g_m) = \varphi_{\alpha_1}(g_1) \cdots \varphi_{\alpha_m}(g_m)$. An elementary reduction does not change this value: deleting an identity deletes the factor $\varphi_\alpha(1) = 1$, and merging $g$ and $h$ of $G_\alpha$ uses $\varphi_\alpha(g) \varphi_\alpha(h) = \varphi_\alpha(g h)$. So $\varphi(w) = \varphi(\operatorname{red}(w))$ for each word $w$. For reduced $u$ and $v$ this gives $\varphi(u \cdot v) = \varphi(\operatorname{red}(u v)) = \varphi(u v) = \varphi(u) \varphi(v)$. So $\varphi$ is a homomorphism on the free product, and $\varphi(\iota_\alpha(g)) = \varphi_\alpha(g)$. A second homomorphism $\psi$ with $\psi \iota_\alpha = \varphi_\alpha$ agrees with $\varphi$ on each $G_\alpha$. These subgroups generate the free product, since $(g_1, \dots, g_m) = g_1 \cdots g_m$, so $\psi = \varphi$.
:::

::: solution exr:svk-tree-contractible
A tree has no edge from a vertex to itself, since that edge is a closed walk through distinct edges. The ends of an edge have values of $d$ that differ by at most $1$. First, a closed walk $u_0, u_1, \dots, u_m = u_0$ with $m > 0$ that never turns back contains a closed walk through distinct edges. Take $i < j$ with $u_i = u_j$, with $j - i$ as small as possible. Then $u_i, \dots, u_{j-1}$ are distinct. If $j - i \ge 3$, two edges of the part from $u_i$ to $u_j$ have different pairs of ends, so they differ. If $j - i = 2$, the two edges differ since the walk does not turn back at $u_{i+1}$. If $j - i = 1$, the edge is a loop. A shortest walk from $x_0$ never turns back. Let $e$ join $v$ and $w$ with $d(v) = d(w) = n$. Follow a shortest walk from $x_0$ to $v$, then $e$, then a shortest walk from $w$ back to $x_0$. The last edge of the first walk has its other end at the distance $n - 1$, and $e$ has it at the distance $n$, so the walk does not turn back at $v$, nor at $w$. This contradicts the first step, so $d(w) = d(v) \pm 1$ for each edge. In the same way, let $v$ with $d(v) = n + 1$ have two edges $e \neq e'$ to vertices $w$ and $w'$ with $d = n$. Then the walk to $w$, then $e$, then $e'$ back to $w'$, then back to $x_0$, does not turn back, which is not possible. The last edge of a shortest walk to $v$ is one such edge, so $e_v$ exists and is unique. Each edge is $e_v$ for its end $v$ farther from $x_0$.

Parametrize $e_v$ by $s \in I$, with $s = 0$ at its lower end $u$ and $s = 1$ at $v$. Define $H(x_0, t) = x_0$, and for a point $s$ of $e_v$ with $d(v) = n + 1$ let
$$ H(s, t) = \begin{cases} s & t \le 2^{-n-1}, \\ \bigl( 2 - 2^{n+1} t \bigr) s & 2^{-n-1} \le t \le 2^{-n}, \\ H(u, t) & t \ge 2^{-n} , \end{cases} $$
where the middle line is a point of $e_v$. This defines $H$ by induction on $n$. On $e_v \times I$ it uses only the edges $e_v, e_u, \dots$ down to $x_0$, so it is continuous there, by the pasting lemma for the three closed pieces. The cases agree at $t = 2^{-n}$, since $u$ does not move before that time. At a vertex $v$ the formula for $e_v$ at $s = 1$ and the formulas for the edges above $v$ at $s = 0$ all give $H(v, t)$, since $v$ does not move before $2^{-n-1}$. So $H$ respects the gluing. The space $T \times I$ is a quotient of the disjoint union of the sets $I_e \times I$ and $T^0 \times I$ (@lem:htpy-quotient-product), so $H$ is continuous on it (@thm:spq-quotient-universal). Now $H_0$ is the identity, and $H_1$ is the constant map $x_0$. At $t = 1$ each point of an edge $e_v$ with $d(v) = 1$ is at $x_0$, and by induction each other point follows a vertex to $x_0$. So $T$ is contractible.
:::

::: solution exr:svk-genus-onto-free
The map sends the relator $[a_1, b_1][a_2, b_2] \cdots [a_g, b_g]$ to $[a, 1][b, 1] \cdot 1 \cdots 1 = 1$, so it is well defined by @thm:pres-dyck. Its image contains $a$ and $b$, so it is onto. The image of an abelian group is abelian, and $F_2$ is not, so the group of $M_g$ is not abelian. For the map, let $r$ send the circle $a_1$ of the bouquet of $2g$ circles onto the circle $a$ of $S^1 \vee S^1$ by the identity. Let it send the circle $a_2$ onto $b$, and the other circles to the point. Then $r \circ \varphi_w$ is the loop of the word $a a^{-1} b b^{-1}$, with constant pauses, which is nullhomotopic. So it extends to the disc (@prop:htpy-nullhomotopic-extends), and $r$ and the extension agree on the glued boundary, so they give a map $M_g \to S^1 \vee S^1$ by @lem:svk-polygon and @thm:spq-quotient-universal. It sends the loops $a_1$ and $a_2$ to $a$ and $b$ and the others to constant loops, so it induces the homomorphism above.
:::

::: solution exr:svk-torus-knot
Since $p$ and $q$ are coprime, there are integers $r$ and $s$ with $p s - q r = 1$. The linear map with the matrix $\left(\begin{smallmatrix} p & r \\ q & s \end{smallmatrix}\right)$ gives a homeomorphism of the torus $T$ that sends the line $v = 0$ to $k_{p, q}$. So $T \setminus k_{p, q}$ is an open annulus, whose core $k'$ is the image of the line $v = \pi$, the curve with the angles $(p \theta + \pi r, q \theta + \pi s)$. The sets $U$, $V$ and $W$ are defined as in the proof of @prop:svk-trefoil, with $k_{p, q}$ in place of $k$, and they retract onto $C_1$, $C_2$ and $T \setminus k_{p, q}$ in the same way. The retraction of $U$ sends $k'$ to $\theta \mapsto (0, e^{i (q \theta + \pi s)})$, which runs $q$ times round $C_1$, and the retraction of $V$ sends it to a loop that runs $p$ times round $C_2$. So the group is $\langle x, y \mid x^q = y^p \rangle$, which is $\langle x, y \mid x^p = y^q \rangle$ after the names are exchanged. For $p = 1$ the maps $x \mapsto q$, $y \mapsto 1$ from $\langle x, y \mid x = y^q \rangle$ to $\mathbb{Z}$ and $1 \mapsto y$ back are inverse isomorphisms, by @thm:pres-dyck. For $p, q \ge 2$ the group maps onto $\mathbb{Z}/p \ast \mathbb{Z}/q$, with $x$ and $y$ going to the generators. That group is not abelian, since $x y$ and $y x$ are different reduced words.
:::

::: solution exr:svk-seifert
Call the result $Y$, with the solid tori $T_1$ and $T_2$ and the common torus $\partial T_1$, and let $\kappa$ be the core circle of $T_2$. Let $U = Y \setminus \kappa$ and $V$ the interior of $T_2$. Pushing the points of $T_2 \setminus \kappa$ radially out to $\partial T_2$ is a deformation retraction of $U$ onto $T_1$, and $T_1$ deformation retracts onto its core. So $\pi_1(U) \cong \mathbb{Z}$, generated by the circle $\ell = S^1 \times \{ 1 \}$, and the circle $m = \{ 1 \} \times S^1$ of $\partial T_1$ is trivial in $U$, since it bounds a disc. The set $V$ retracts onto $\kappa$, so $\pi_1(V) \cong \mathbb{Z}$, generated by $\kappa$. The set $U \cap V$ is $T_2 \setminus \kappa$ without its boundary, which retracts onto a torus, with the group $\mathbb{Z}^2$ on the circles $m_2 = \{ 1 \} \times S^1$ and $\ell_2 = S^1 \times \{ 1 \}$ of $T_2$. In $V$, $m_2$ is $1$ and $\ell_2$ is $\kappa$. In $U$, $m_2$ is $h(m_2) = \ell^p m^q = \ell^p$, and $\ell_2$ is some power $\ell^k$, since $\pi_1(U)$ is cyclic. By @thm:svk-van-kampen and @prop:svk-amalgam-presentation, $\pi_1(Y) \cong \langle \ell, \kappa \mid \ell^p, \ell^k \kappa^{-1} \rangle \cong \langle \ell \mid \ell^p \rangle \cong \mathbb{Z}/p$. Take $S^3 = T_1 \cup T_2$ as in @prop:svk-trefoil. The circle of $T_2$ that bounds a disc in $T_2$ keeps the angle of $z$ and turns the angle of $w$, so it runs once along $C_1$. This is $p = 1$, and the group is trivial. For $p = 0$, $q = \pm 1$, the group is $\mathbb{Z}$.
:::

::: solution exr:svk-van-kampen
Fix a path $\delta_U$ from $a$ to $b$ in $U$ and a path $\delta_V$ from $b$ to $a$ in $V$, so that $\gamma = \delta_U \cdot \delta_V$. Let $f$ be a loop at $a$. As in the proof of @thm:svk-van-kampen, cut $f$ into pieces $f_i$, each in $U$ or in $V$, and merge neighbouring pieces in the same set. Then each break point $f(s_i)$ lies in $U \cap V$, so in $A$ or in $B$. Join it to $a$ by a path in $A$, or to $b$ by a path in $B$, and insert this path and its reverse. Now $f$ is a product of paths $k_i$, each in one set and with its ends in $\{ a, b \}$. For a path $k$ in $U$ from $x$ to $y$, let $c_a$ be the constant path at $a$ and let $c_b = \delta_U$. Write $k \simeq \bar{c}_x \cdot (c_x \cdot k \cdot \bar{c}_y) \cdot c_y$, where the middle is a loop at $a$ in $U$. For paths in $V$ use $c_b = \bar{\delta}_V$. Where a piece in $U$ meets a piece in $V$ at $b$, the leftover paths give $\delta_U \cdot \delta_V = \gamma$ or $\bar{\delta}_V \cdot \bar{\delta}_U = \bar{\gamma}$. So $[f]$ is a product of classes from $\pi_1(U, a)$, from $\pi_1(V, a)$ and of $[\gamma]^{\pm 1}$. For the torus $S^1 \times S^1$, take $U = S^1 \times J_1$ and $V = S^1 \times J_2$ for two open arcs $J_1$, $J_2$ that cover $S^1$ and meet in two arcs. The images of $\pi_1(U)$ and $\pi_1(V)$ are both generated by the circle $S^1 \times \{ \ast \}$ through $a$, and $\gamma$ can be taken as $\{ \ast \} \times S^1$. So the two circles generate $\pi_1(T^2)$, which agrees with $\mathbb{Z}^2$. If $U$ and $V$ are simply connected, $[\gamma]$ by itself generates, so the group is cyclic. The circle, covered by two arcs, is an example, and there the group is $\mathbb{Z}$.
:::
