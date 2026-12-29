---
title: Exercises
---

::: exercise exr:mixv-perimeter {level=1}
Let $K$ be a convex body in the plane. Show that $V(K, B)$ is half the perimeter of $K$, and check it for the unit square with @ex:mixv-cube.
:::

::: exercise exr:mixv-segments {level=1}
Let $a_1, \dots, a_n \in \mathbb{R}^n$. Show that $n! \, V([0, a_1], \dots, [0, a_n]) = |\det(a_1, \dots, a_n)|$.
:::

::: exercise exr:mixv-box-steiner {level=1}
Find the Steiner polynomial and the intrinsic volumes of the box $[0, a] \times [0, b] \times [0, c]$.
:::

::: exercise exr:mixv-diagonal {level=1}
Use only @eq:mixv-alternating to show that $V(K, \dots, K) = \operatorname{vol}(K)$.
:::

::: exercise exr:mixv-disc-space {level=1}
Find $V_0, \dots, V_3$ in $\mathbb{R}^3$ for a segment of length $\ell$ and for a disc of radius $r$, with @prop:mixv-intrinsic and @exr:mixv-perimeter.
:::

::: exercise exr:mixv-edge-formula {level=2 compute=true}
For polygons $P$ and $Q$, @eq:mixv-facet-formula reads $2V(P, Q) = \sum_u h_Q(u) \, \ell_u$, where $\ell_u$ is the length of the edge of $P$ with the outer normal $u$. Compute $2V(P, Q)$ in this way for the square $P = [0, 1]^2$ and the triangle $Q = \operatorname{conv}\{0, (2, 0), (0, 1)\}$. Then check it with `MixedArea` of the Go package, which returns $V(P, Q)$, also for $Q$ and $P$ exchanged.
:::

::: exercise exr:mixv-reflection {level=2}
Let $T$ be a triangle. Show that $T - T$ is a hexagon of area $6 \operatorname{vol}(T)$, and that $V(T, -T) = 2 \operatorname{vol}(T)$.
:::

::: exercise exr:mixv-three {level=2}
In $\mathbb{R}^3$, compute $V([0, e_1], [0, e_2], B)$ with @eq:mixv-alternating and Steiner's formula.
:::

::: exercise exr:mixv-lean-polar {level=2 lean=true}
Let $A$ be a symmetric real $n \times n$ matrix and $q(x) = \langle x, Ax \rangle$. In Lean, prove $q(sx + ty) = s^2 q(x) + 2st \langle x, Ay \rangle + t^2 q(y)$, and deduce $\langle x, Ay \rangle = \frac12 (q(x + y) - q(x) - q(y))$. This is @thm:mixv-polynomial and @eq:mixv-alternating for a polynomial of degree $2$.
:::

::: exercise exr:mixv-parallel-surface {level=2}
Show that $S(K + tB) = \frac{d}{dt} \operatorname{vol}(K + tB) = n \sum_{j=0}^{n-1} \binom{n-1}{j} W_{j+1}(K) \, t^j$ for $t \ge 0$.
:::

::: exercise exr:mixv-permutahedron {level=2}
The permutahedron $\Pi_4 \subseteq \mathbb{R}^4$ is the zonotope $\sum_{i < j} [0, e_i - e_j]$, shifted by $(1, 2, 3, 4)$. Let $p$ drop the last coordinate. Show that $\operatorname{vol}_3(p(\Pi_4)) = 16$, the number of trees on $4$ points, and that $|\Pi_4|_3 = 32$.
:::

::: exercise exr:mixv-tetra-shadow {level=2}
Find the mean area of the shadows of a regular tetrahedron with edge $a$.
:::

::: exercise exr:mixv-radius {level=2}
Let $L$ lie in a ball of radius $R$. Show that $nV(K, \dots, K, L) \le R \, S(K)$.
:::

::: exercise exr:mixv-box-measures {level=3}
Let $Q_a$ and $Q_b$ be boxes in $\mathbb{R}^3$ as in @prop:mixv-boxes. Find $S(Q_a, Q_b, \cdot)$, and check @prop:mixv-boxes with it.
:::

::: exercise exr:mixv-product {level=3}
Show that $\int_{\mathbb{R}^n} e^{-\pi d(x, K)^2} \, dx = \sum_{j=0}^n V_j(K)$, where $d(x, K)$ is the distance from $x$ to $K$. Deduce $V_k(K \times L) = \sum_{i + j = k} V_i(K) V_j(L)$.
:::

::: exercise exr:mixv-two-equations {level=3}
Find all zeros of $x^2 y - 4$ and $x y^2 + xy - 4$ in $\mathbb{C}^2$. Compare their number with the bound of @thm:mixv-bernstein and with $9$, the product of the degrees.
:::

::: exercise exr:mixv-curvatures {level=3}
Let $K \subseteq \mathbb{R}^3$, with $h_K$ of class $C^2$ on $\mathbb{R}^3 \setminus \{0\}$, and let $r_1(u), r_2(u)$ be the eigenvalues of $H_K(u)$, the principal radii of curvature. Show that $\operatorname{vol}(K + tB) = \operatorname{vol}(K) + t \int r_1 r_2 \, d\sigma + \frac{t^2}{2} \int (r_1 + r_2) \, d\sigma + \frac{4\pi}{3} t^3$.
:::

::: exercise exr:mixv-binomials {level=4 source=mondal2021}
Let $A$ be an integer $n \times n$ matrix with rows $a_i$ and $\det A \ne 0$, and let $c \in (\mathbb{C} \setminus \{0\})^n$. Show that $x^{a_i} = c_i$, $i = 1, \dots, n$, has exactly $|\det A|$ solutions in $(\mathbb{C} \setminus \{0\})^n$, as @thm:mixv-bernstein and @exr:mixv-segments predict.
:::

## Talk about it

1. Why does a mixed volume need all $n$ bodies, while a volume needs one?
2. The ball gives the Steiner polynomial. Which other body $L$ would give a useful polynomial $\operatorname{vol}(K + tL)$?
3. Cauchy and Kubota average shadows. What does an average shadow not see?
