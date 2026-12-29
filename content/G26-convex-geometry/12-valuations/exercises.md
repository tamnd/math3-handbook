---
title: Exercises
---

::: exercise exr:vltn-parallelogram {level=1}
Cut the parallelogram with the corners $(0, 0)$, $(3, 0)$, $(5, 2)$, $(2, 2)$ into two pieces that form a rectangle. Give the pieces, the motion and the rectangle.
:::

::: exercise exr:vltn-two-boxes {level=1}
Let $A = K \cup L$ with $K = [0, 2] \times [0, 1] \times [0, 1]$ and $L = [1, 3] \times [0, 2] \times [0, 1]$. The $V_j$ of a box are the elementary symmetric polynomials in its sides. Find $V_0, \dots, V_3$ of $A$ with @eq:vltn-inclusion-exclusion. Compare $V_2(A)$ with half the area of $\partial A$, and $V_1(A)$ with $\frac{1}{2\pi} \sum_e \ell(e) (\pi - \theta(e))$, the sum over the edges of $A$ with their inner angles. Check the values with `BoxUnionV` of `examples/G26/valuations`.
:::

::: exercise exr:vltn-six-figures {level=1}
Find $\chi$ of these six sets. (a) Two points. (b) The boundary of a triangle. (c) The union of the six edges of a tetrahedron. (d) The boundary of a cube. (e) The frame $[0, 3]^2$ without the open square $(1, 2)^2$. (f) Three discs in a row, where each disc meets only its neighbours.
:::

::: exercise exr:vltn-dehn-box {level=1}
The plane $x_1 + x_2 + x_3 = 1$ cuts the cube $[0, 1]^3$ into $T = \operatorname{conv}\{0, e_1, e_2, e_3\}$ and a rest $R$. List the edges of $R$ with their lengths and angles, and find $D_f(R)$. Check that $D_f(T) + D_f(R) = 0$, with $D_f(T)$ from @ex:vltn-hilbert-pair.
:::

::: exercise exr:vltn-diameter {level=1}
Is the diameter a valuation on $\mathcal{K}^2$? Test @eq:vltn-valuation with two unit squares that have a common edge. Then show that the width $h_K(u) + h_K(-u)$ in a fixed direction $u$ is a valuation. Hint: if $K \cup L$ is convex, then $h_{K \cap L} = \min(h_K, h_L)$; use a segment from $K$ to $L$ as in the proof of @prop:vltn-intrinsic.
:::

::: exercise exr:vltn-buffon-test {level=2 compute=true}
Use the function `Needle` of the program to throw $10^6$ needles of length $\ell = d/2$ with a fixed seed. Compare the share of hits with $1/\pi$ in units of the standard error $\sqrt{p(1 - p)/N}$, and find the estimate of $\pi$ that it gives. How many throws make three standard errors of this estimate smaller than $10^{-4}$?
:::

::: exercise exr:vltn-inclusion-exclusion {level=2}
(a) Let $\mu$ be a valuation on $\mathcal{U}^n$. Show @eq:vltn-inclusion-exclusion for all $A_1, \dots, A_m \in \mathcal{U}^n$ in place of the $K_i$. (b) Let $K_1, \dots, K_m$, $m \ge 3$, be convex bodies in the plane, and let each three of them have a common point. Show that $\chi(K_1 \cup \dots \cup K_m) = 1$, with @thm:cvxh-helly. (c) Give three convex bodies in the plane, each two of which meet, with $\chi$ of the union not $1$.
:::

::: exercise exr:vltn-hill {level=2}
Let $O = \operatorname{conv}\{0, e_1, e_1 + e_2, e_1 + e_2 + e_3\}$ as in @ex:vltn-hilbert-pair, and let $\varphi(x) = (x_3 + 1, x_1, x_2)$. (a) Show that $\varphi$ is a proper rigid motion. (b) The planes $x_1 + x_2 + x_3 = 1$ and $= 2$ cut $O$ into $\tau_0, \tau_1, \tau_2$. Find their corners. (c) Show that $\tau_0$, $\varphi^{-1} \tau_1$ and $\varphi^{-2} \tau_2$ cut the prism $\{x : x_1 \ge x_2 \ge x_3 \ge x_1 - 1, \ 0 \le x_1 + x_2 + x_3 \le 1\}$. (d) Show that $O$ is scissors congruent to a cube. Use @thm:vltn-bolyai-gerwien on a base of a box, times an interval. These three pieces are those of Schöbi, as in [@sloanevaishampayan2009, Theorem 2].
:::

::: exercise exr:vltn-lean-interval {level=2 lean=true}
Let $a \le c \le b \le d$ be real numbers. In Lean, prove that $[a, b] \cup [c, d] = [a, d]$, that $[a, b] \cap [c, d] = [c, b]$, and that $\mu([x, y]) = c_0 + c_1 (y - x)$ satisfies @eq:vltn-valuation for these two intervals. Use `Set.Icc_union_Icc'` and `Set.Icc_inter_Icc`.
:::

::: exercise exr:vltn-lattice {level=2}
For $K \in \mathcal{K}^n$ let $N(K)$ be the number of points of $\mathbb{Z}^n$ in $K$, and $N(\varnothing) = 0$. (a) Show that $N(K)$ is finite and that $N$ is a valuation, invariant under the translations by vectors in $\mathbb{Z}^n$. (b) Show that $N$ is not continuous and not invariant under all translations. (c) Does $N$ have an extension to $\mathcal{U}^n$ that obeys @eq:vltn-valuation?
:::

::: exercise exr:vltn-random-line {level=2}
A random line has the law $\mu_1$, restricted to the lines that meet a disc $D$ of radius $R$ and divided by their measure. Let $K \subseteq D$ be a convex body. Show that the line meets $K$ with the probability $V_1(K)/(\pi R)$. Find this probability for a segment of length $\ell$ and for a disc of radius $R/2$.
:::

::: exercise exr:vltn-regular-solids {level=2}
The five regular solids with edges of length $1$ have $6$, $12$, $12$, $30$ and $30$ edges, and the angles $\arccos(1/3)$, $\pi/2$, $\pi - \arccos(1/3)$, $\arccos(-1/\sqrt{5})$ and $\arccos(-\sqrt{5}/3)$ at the edges. Take these values as known. Find the Dehn invariants, and show that only the cube is scissors congruent to a cube. Hint: as in @lem:vltn-arccos, study $\cos(k\alpha)$ for twice the angle $\alpha$.
:::

::: exercise exr:vltn-chord {level=2}
Let $K$ be a convex body in the plane with interior points, the area $A$ and the perimeter $L$. A random line has the law $\mu_1$, restricted to the lines that meet $K$ and divided by their measure. Show with @thm:vltn-crofton that the mean length of the chord is $\pi A / L$. Find it for a disc of radius $R$. Compare with the mean length of the chord between two independent uniform points of the circle.
:::

::: exercise exr:vltn-width {level=3}
Let $w(K) = h_K(e_2) + h_K(-e_2)$ for $K \in \mathcal{K}^2$. Show that $w$ is a continuous translation invariant valuation, homogeneous of degree $1$, and that $w$ is not a linear combination of $V_0$, $V_1$ and $V_2$. Which assumption of @thm:vltn-hadwiger fails?
:::

::: exercise exr:vltn-constants {level=3}
Find all constants $c_{3jk}$, $0 \le j \le k \le 3$, of @eq:vltn-kinematic. Check the case $j = 0$ with two balls $rB$ and $sB$, and the case $j = 3$ with @thm:fub-tonelli.
:::

::: exercise exr:vltn-translations {level=3}
Let $u$ be a unit vector in the plane. For a polygon $P$ with interior points let $\ell_u(P)$ be the length of the face $\{x \in P : \langle x, u \rangle = h_P(u)\}$, and let $H_u(P) = \ell_u(P) - \ell_{-u}(P)$. (a) Show that $H_u$ adds up over cuts. Hint: follow the proof of @prop:vltn-dehn-invariant, with two half discs on the two sides of a line orthogonal to $u$. (b) Show that a triangle and a square of the same area are not scissors congruent if only translations are allowed as motions. (c) Find $H_u$ of a centrally symmetric polygon.
:::

::: exercise exr:vltn-hadwiger-low {level=3}
Prove @thm:vltn-hadwiger for $n = 1$ and $n = 2$ without @thm:vltn-klain. For $n = 1$ use $f(a) = \mu([0, a]) - \mu(\{0\})$. For $n = 2$, reduce to a simple valuation as in the proof of @thm:vltn-hadwiger, and find it on rectangles, on right triangles and then on all triangles.
:::

::: exercise exr:vltn-sydler {level=4 source=jessen1968}
Prove the first step of the account of Sydler's theorem by Jessen: two prisms of the same volume are scissors congruent. A prism is a set $P = Q + [0, v]$, where $Q$ is a convex polygon in a plane $E$ and $v$ is not parallel to $E$. (a) Show that $[0, a] \times [0, b] \times [0, c] \sim [0, 1]^2 \times [0, abc]$. (b) Show that a prism with $v \perp E$ is scissors congruent to a box. (c) Let $Z = Q + \mathbb{R} v$, let $H$ be a plane orthogonal to $v$, and let $R$ be the part of $Z$ between $H$ and $H + v$. Show that the nonempty sets $P \cap (R + kv)$, $k \in \mathbb{Z}$, with interior points cut $P$, and that the sets $(P - kv) \cap R$ cut $R$. (d) Read [@jessen1968, Sections 3 and 4], pages 242 and 243, and explain how this step reduces Sydler's theorem to a statement on polyhedra modulo prisms.
:::

## Talk about it

1. In the plane, area decides scissors congruence; in space, volume and the Dehn invariants decide it. What would you expect in dimension $4$, and which bodies would you test first?
2. The lattice count and the width are valuations outside @thm:vltn-hadwiger. Which assumption does each of them give up, and what does each of them see that the $V_j$ do not see?
3. Is Buffon's needle a good way to compute $\pi$? Compare the number of throws in @exr:vltn-buffon-test with the terms of a series for $\pi$ that you know.
