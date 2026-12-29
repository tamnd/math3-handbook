---
title: Exercises
---

::: exercise exr:alfe-square-disc {level=1}
Let $K = [0, 1]^2$ and let $B$ be the unit disc. Find $V(K, B)$, check @thm:alfe-main for $K$ and $B$, and show that the polynomial $\operatorname{area}(K + tB)$ has two real roots.
:::

::: exercise exr:alfe-six-forms {level=1}
Which of these forms have one positive direction: $x_1^2 - x_2^2$, $x_1^2 + x_2^2 - x_3^2$, $x_1 x_2 + x_2 x_3 + x_3 x_1$, $x_1^2$ on $\mathbb{R}^2$, $-x_1^2 - x_2^2$, and $x_1 x_2 - x_3^2$?
:::

::: exercise exr:alfe-small-poset {level=1}
Let $P = \{0, 1, 2, 3\}$ with $0 < 2$, $1 < 2$ and $1 < 3$, and let $z = 1$. List the linear extensions, find $N_1, \dots, N_4$, and check @thm:alfe-stanley.
:::

::: exercise exr:alfe-diagonal {level=1}
Compute $D(\operatorname{diag}(1, 4), \operatorname{diag}(4, 1))$ in two ways: from the alternating sum and from @eq:alfe-per. Check @thm:alfe-mixed-discriminants.
:::

::: exercise exr:alfe-waerden {level=1}
Show that each doubly stochastic $2 \times 2$ matrix has a permanent of at least $1/2$, with equality only when all entries are $1/2$.
:::

::: exercise exr:alfe-hexagon {level=2 compute=true}
Use `PolygonForm`, `ScaledForm` and `SymEigen` of the Go package to find the eigenvalues of $A$ for the regular hexagon with $h = (1, \dots, 1)$ and for the hexagon with the same normals and $h = (2, 3, 2, 3, 2, 3)$. Check that $1$ is simple and that no eigenvalue lies in $(0, 1)$. Then find the eigenvalues for the second hexagon by hand.
:::

::: exercise exr:alfe-three-bodies {level=2}
Let $K$, $L$ and $M$ be convex bodies in $\mathbb{R}^3$. Show that $V(K, L, M)^3 \ge \operatorname{vol}(K) \operatorname{vol}(L) \operatorname{vol}(M)$.
:::

::: exercise exr:alfe-product {level=2}
Show that the termwise product of two log-concave sequences of the same length is log-concave. Is the termwise sum log-concave?
:::

::: exercise exr:alfe-lean-reversed {level=2 lean=true}
Prove in Lean that $(x_1^2 - x_2^2)(y_1^2 - y_2^2) \le (x_1 y_1 - x_2 y_2)^2$ for all real numbers. Explain why this is the inequality of @lem:alfe-hyperbolic for the form $x_1 y_1 - x_2 y_2$ on $\mathbb{R}^2$, without the condition $Q(y, y) \ge 0$.
:::

::: exercise exr:alfe-newton {level=2}
Let $a_1, \dots, a_n > 0$, and let $e_j$ be the elementary symmetric polynomials of the $a_i$. Use @prop:mixv-boxes and @cor:alfe-log-concave to prove Newton's inequalities: the numbers $e_j / \binom{n}{j}$ form a log-concave sequence.
:::

::: exercise exr:alfe-cylinder {level=2}
Let $Z \subseteq \mathbb{R}^3$ be a solid cylinder of radius $r$ and height $h$. Show that $\operatorname{vol}(Z + tB) = \pi r^2 h + (2\pi r^2 + 2\pi r h) t + (\pi h + \pi^2 r) t^2 + \frac{4\pi}{3} t^3$. Show that $W_1^2 \ge W_0 W_2$ means $4r^2 + (8 - 3\pi) rh + h^2 \ge 0$, and check this directly.
:::

::: exercise exr:alfe-zeros {level=2}
Let $z$ have exactly $a$ elements below it and $b$ elements above it. Show without geometry that $N_i > 0$ exactly when $a + 1 \le i \le n - b$.
:::

::: exercise exr:alfe-several {level=3}
Let $1 \le m \le n$, and let $K_1, \dots, K_m, C_{m+1}, \dots, C_n$ be convex bodies in $\mathbb{R}^n$. Write $C = (C_{m+1}, \dots, C_n)$. Show that $V(K_1, \dots, K_m, C)^m \ge \prod_{i=1}^m V(K_i[m], C)$.
:::

::: exercise exr:alfe-h-vector {level=3}
Let $h$ be the h-vector of a simplicial polytope of dimension $d \le 5$. Use @thm:fltc-g-theorem, and the fact that an M-sequence with $g_0 = 1$ has $0 \le g_2 \le g_1 (g_1 + 1)/2$, to show that $h$ is log-concave. Check it for $(1, 3, 3, 1)$ and $(1, 4, 10, 4, 1)$.
:::

::: exercise exr:alfe-ball-equality {level=4 source=shenfeldvanhandel2023}
Let $n \ge 3$, and let $K$ and $L$ be convex bodies with interior points. Show that $V(K, L, B[n - 2])^2 = V(K, K, B[n - 2]) \, V(L, L, B[n - 2])$ holds only if $K$ is a homothetic copy of $L$.
:::

## Talk about it

1. The proof in @sec:alfe-proof uses induction on the dimension, but it does not prove the inequality for the facets. What does it prove for them, and why is that enough?
2. Minkowski's first inequality has the equality cases of homothetic bodies. Why can the third body in @ex:alfe-cut-cube hide the difference between $Q$ and $L$?
3. Stanley's inequality is a statement about counting. Should a statement about counting have a proof by counting?
