---
title: Solutions
---

## Check yourself

::: answer chk:trnv-opening
1. The common points have $x^3 = tx$. At $x = 0$ the slopes are $0$ and $t$. At $x = \pm\sqrt{t}$, for $t > 0$, they are $3t$ and $t$. So the line is transverse to the curve exactly if $t \neq 0$.
2. The function $x^2 + \varepsilon$ with $\varepsilon > 0$ has no zero. If $|g' - f'| < 1$, then $g'(1) > 2 - 1 > 0$ and $g'(-1) < -2 + 1 < 0$. By the intermediate value theorem $g'$ has a zero in $[-1, 1]$.
3. The codimension of $Z$ is $3$, and $\dim S^2 = 2 < 3$. So $f \pitchfork Z$ says that $f(S^2)$ misses $Z$.
:::

::: answer chk:trnv-preimages
1. We have $f^{-1}(Z) = \{0, 1\}$ and $f'(0) = 1$, $f'(1) = -1$, so $f \pitchfork Z$. The boundary $\partial X = \{0, 1\}$ has dimension $0$, and $\partial f$ sends both points into $Z$. So $\partial f$ is not transverse to $Z$. The theorem does not apply: $f^{-1}(Z)$ is a manifold of dimension $0$ with an empty boundary, but it lies in $\partial X$.
2. The cylinder reaches from $x = 3 - b$ to $x = 3 + b$. For $b < 2$ the intersection is empty. For $b = 2$ it is the point $(1, 0, 0)$. For $2 < b < 4$ it is one closed curve. For $b = 4$ it is the point $(-1, 0, 0)$, and for $b > 4$ it is empty again, with the sphere inside the cylinder. The surfaces are transverse for all $b$ except $2 = |1 - 3|$ and $4 = |1 + 3|$.
3. Charts of $X$ and $S$ give charts of $X \times S$ with values in $\mathbb{H}^m \times \mathbb{R}^p$, which is a half-space. If $S$ had a boundary, then the product would have corners at the points of $\partial X \times \partial S$.
:::

::: answer chk:trnv-approximation
1. The normal line at $y \in S^{n-1}$ is the line through $\mathbf{0}$ and $y$. The segments may go inward as far as $\mathbf{0}$, without it, and outward without a limit. So $U = \mathbb{R}^n \setminus \{\mathbf{0}\}$ is possible, with $\rho(u) = u/|u|$. It is the largest one. The point $\mathbf{0}$ lies on the normal lines of all points $y$, and $\rho$ can have only one value there.
2. The step makes $H'$ constant in $t$ for $t \leq 1/3$ and for $t \geq 2/3$. So $H'$ is smooth near the closed set $X \times ((-\infty, 0] \cup [1, \infty))$, where $f_0$ and $f_1$ must stay.
3. It applies if $E$ is injective on $C$, so exactly for the intervals of length less than $2\pi$.
:::

::: answer chk:trnv-theorem
1. If $\dim X < \operatorname{codim} Z$, a transverse map misses $Z$. So $f$ is homotopic to a map near it whose image misses $Z$.
2. At a zero of $\gamma$ the derivative of $\gamma^2$ is $2\gamma \, d\gamma = 0$. So $dG$ has no part from the push there, and it is $df_x$ in the directions of $X$. With $\gamma$ in the place of $\gamma^2$ the same holds, since $\gamma \geq 0$ has a minimum at its zeros; but on $\partial X$ a minimum does not make the derivative $0$, and the square removes this case.
3. By @cor:trnv-smooth-homotopy there is a smooth homotopy from $f$ to $g$. On $M \times [0, 1]$ its boundary map is given by $f$ and $g$, which are transverse to $Z$. Now @cor:trnv-fixed-boundary changes it inside.
:::

::: answer chk:trnv-complement
1. The codimension of $L$ is $n - 1$. For $n = 1$ the complement is empty, and for $n = 2$ it has two components. For $n \geq 3$ it is connected. For $n = 3$ its group is $\mathbb{Z}$, since it can be retracted onto a circle around $L$. For $n \geq 4$ it is simply connected.
2. The complement of a closed set is open, so $M \setminus Z$ is a manifold and small changes stay in it. And @thm:trnv-extension needs a closed $Z$, to know that a map that misses $Z$ on $C$ is good near $C$.
3. A translate moves all points alike. For $N = \mathbb{R}^n$ we have $f(x) + \mathbf{a} = f(y) + \mathbf{a}$ exactly if $f(x) = f(y)$, so no double point disappears.
:::

::: answer chk:trnv-stability
1. No. For the identity of the circle the maps $g_n(x) = x + \tfrac2n \sin nx$ have $d_0(f, g_n) \leq 2/n$, and they are not immersions.
2. The proof uses that $g(M_0)$ is open in $N_0$. At a boundary point this can fail. For the closed disc the maps $x \mapsto (1 - \varepsilon) x$ are as near to the identity as we like, and they are not onto.
3. Yes. The number $0$ is a regular value of $g$ exactly if $g \pitchfork \{0\}$, and $\{0\}$ is a closed submanifold of $\mathbb{R}$.
:::

::: answer chk:trnv-jets
1. $2 + \binom{4}{2} = 8$. The coordinates are $x_1$, $x_2$, the value $y$, two first derivatives and three second derivatives.
2. The set where both derivative coordinates are $0$. It is closed, and its codimension is $2$. The circle has dimension $1$, so a transverse 2-jet misses this set. The functions on the circle without such points are open and dense.
3. A constant push changes the value of $f$ and not its first derivatives. So $(x, p) \mapsto j^1 f_p(x)$ is not a submersion, and the family does not reach all 1-jets near $j^1 f(x)$.
:::

::: answer chk:trnv-generic
1. The codimension is $(3 - 1)(3 - 1) = 4 > 3$. So a map in general position has no points of rank $1$.
2. For $(x, y^2 + xy)$ we have $g_y = 0$ and $g_{yy} = 2$, so $\mathbf{0}$ is a fold point. For $(x, y^4 + xy)$ we have $g_{xy} = 1$ and $g_{yy} = g_{yyy} = 0$. The 1-jet is transverse, but the point is neither a fold nor a cusp. For $(x, y^3)$ we have $g_{xy} = g_{yy} = 0$, so the 1-jet is not transverse, and the point is neither.
3. Fold points. The kernel at a point of the equator is the $z$-direction, and the equator is horizontal, so the kernel is not tangent to it. The 1-jet is transverse there: near $(1, 0, 0)$ the map is $(y, z) \mapsto (y, \sqrt{1 - y^2 - z^2})$ up to the order of the coordinates, and its second derivative in $z$ is $-1$ at the point. By the rotations about the $z$-axis this holds on the whole equator.
:::

::: answer chk:trnv-computing
1. For the circles that touch, the answer is "undecided" for each $w$. A push that brings the centres nearer gives two certified crossings. A push away gives an empty list, which proves that the circles do not meet.
2. A zero on an edge of $B$ is never in the interior of $B$, so no certificate for $B$ can find it. In $B'$ it is an inner point.
3. The map $F$ changes by at most $2 \cdot 10^{-4} \leq \mu$ in each component, and each partial derivative by at most $10^{-4}$. So the pair also has exactly 6 crossings, and it is transverse.
:::

::: answer chk:trnv-g29-link
1. Here $g_y = 4y^3 + x + 2\varepsilon y$, $g_{yy} = 12y^2 + 2\varepsilon$, $g_{yyy} = 24y$ and $g_{xy} = 1$. For $\varepsilon > 0$ we have $g_{yy} > 0$, so there are fold points only. For $\varepsilon < 0$ there are two cusp points, at $y = \pm\sqrt{-\varepsilon/6}$, where $g_{yyy} \neq 0$. All other singular points are fold points.
:::

## Exercises

::: solution exr:trnv-line-plane
The tangent spaces are $\mathbb{R}\mathbf{v}$ and $\{ \mathbf{w} : \mathbf{a} \cdot \mathbf{w} = 0 \}$. They span $\mathbb{R}^3$ exactly if $\mathbf{a} \cdot \mathbf{v} \neq 0$. If $\mathbf{a} \cdot \mathbf{v} = 0$, then $\mathbf{a} \cdot (\mathbf{p} + t\mathbf{v})$ does not depend on $t$. So the line lies in $E$, and is not transverse, or it misses $E$, and is transverse.

For two lines the tangent spaces span at most a plane. So two lines are transverse exactly if they have no common point.
:::

::: solution exr:trnv-diagonal
A common point is $(x, x)$ with $f(x) = x$. The tangent spaces there are spanned by $(1, f'(x))$ and $(1, 1)$. They span $\mathbb{R}^2$ exactly if $f'(x) \neq 1$.

For $f(x) = x^2 + c$ a bad point has $2x = 1$ and $x = x^2 + c$, so $x = 1/2$ and $c = 1/4$. The graph is transverse to the diagonal exactly for $c \neq 1/4$. For $c < 1/4$ there are two fixed points, and for $c > 1/4$ there is none.
:::

::: solution exr:trnv-subspaces
The tangent space of a linear subspace at each of its points is the subspace. The point $\mathbf{0}$ is common to $V$ and $W$, so transversality implies $V + W = \mathbb{R}^n$. Conversely, if $V + W = \mathbb{R}^n$, then the condition holds at each common point.

The affine subspaces have a common point exactly if $\mathbf{q} - \mathbf{p} \in V + W$. So they are transverse exactly if $V + W = \mathbb{R}^n$ or $\mathbf{q} - \mathbf{p} \notin V + W$. In the second case they are disjoint.
:::

::: solution exr:trnv-sphere-hyperboloid
The normal vectors at a common point are $(x, y, z)$ and $(x, y, -z)$. They are parallel exactly if $z = 0$ or $x = y = 0$. The hyperboloid has no point with $x = y = 0$. If $z = 0$, then $x^2 + y^2 = 1$, and the point lies on the sphere exactly for $r = 1$. So the surfaces are transverse exactly for $r \neq 1$.

On the intersection $x^2 + y^2 = 1 + z^2$ and $1 + 2z^2 = r^2$. For $r < 1$ it is empty. For $r = 1$ it is the circle $x^2 + y^2 = 1$, $z = 0$, where the surfaces touch. For $r > 1$ it is two circles at the heights $z = \pm\sqrt{(r^2 - 1)/2}$.
:::

::: solution exr:trnv-lean-dimension
Mathlib has the dimension formula for the sum and the intersection of two subspaces. We put the hypothesis into it.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

example {n : ℕ} (V W : Submodule ℝ (Fin n → ℝ)) (h : V ⊔ W = ⊤) :
    Module.finrank ℝ ↥(V ⊓ W) + n = Module.finrank ℝ V + Module.finrank ℝ W := by
  have key := Submodule.finrank_sup_add_finrank_inf_eq V W
  rw [h, finrank_top, Module.finrank_fin_fun] at key
  omega
```

With codimensions it says that $\operatorname{codim}(V \cap W) = \operatorname{codim} V + \operatorname{codim} W$. This is the linear case of @thm:trnv-preimage-boundary.
:::

::: solution exr:trnv-near-homotopic
1. Let $\rho \colon U \to N$ be the retraction of @lem:trnv-retraction. The function that sends $y \in N$ to its distance from the closed set $\mathbb{R}^K \setminus U$ is continuous and positive, so it has a minimum $\varepsilon > 0$ on the compact set $N$. (If $U = \mathbb{R}^K$, take $\varepsilon = 1$.) Let $|f(x) - g(x)| < \varepsilon$. The points $(1 - t) f(x) + t g(x)$ have a distance of less than $\varepsilon$ from $f(x)$, so they lie in $U$. So $H(x, t) = \rho((1 - t) f(x) + t g(x))$ is a homotopy from $f$ to $g$. If $f(x) = g(x)$, then $H(x, t) = \rho(f(x)) = f(x)$. If $f$ and $g$ are smooth, then $H(x, h(t))$ is smooth on $X \times \mathbb{R}$, with the step $h$ of @lem:pou-step.
2. For $S^n$ take $U = \mathbb{R}^{n+1} \setminus \{\mathbf{0}\}$ and $\rho(u) = u/|u|$. If $|f(x) - g(x)| < 2$, then $f(x)$ and $g(x)$ are not antipodal. So the segment between them does not contain $\mathbf{0}$, and $H$ is defined. Two points of $S^1$ have a distance of at most $2$. So for $\varepsilon > 2$ all maps to $S^1$ would be homotopic to each other. But the identity of $S^1$ has degree $1$ and a constant map has degree $0$, so they are not homotopic (@prop:fgrp-circle-classes).
:::

::: solution exr:trnv-composite
Let $f(x) \in Z$, so $g(f(x)) = c$. The linear map $dg$ at $f(x)$ is onto with the kernel $T_{f(x)}Z$. For a linear map $A \colon V \to W$ that is onto and a subspace $V' \subseteq V$, we have $A(V') = W$ exactly if $V' + \ker A = V$. With $V' = df_x(T_xM)$ this says: $d(g \circ f)_x$ is onto exactly if $df_x(T_xM) + T_{f(x)}Z = T_{f(x)}N$. The points $x$ with $f(x) \in Z$ are those with $(g \circ f)(x) = c$. So the two conditions are the same.
:::

::: solution exr:trnv-special-linear
The derivative of $\det$ at an invertible $A$ is $B \mapsto \det(A) \operatorname{tr}(A^{-1}B)$. So $SL(n, \mathbb{R})$ is the level of the regular value $1$, and its tangent space at $A$ is $\{ B : \operatorname{tr}(A^{-1}B) = 0 \}$, of codimension $1$. Let $A \in V \cap SL(n, \mathbb{R})$. The matrix $B = A$ lies in $V$, which is the tangent space of $V$ at $A$, and $\operatorname{tr}(A^{-1}A) = n \neq 0$. So $V$ is not contained in the tangent space of $SL(n, \mathbb{R})$, and the two spaces span all matrices.

By @thm:trnv-preimage-boundary the intersection is empty or has the dimension $\dim V - 1$. For the diagonal matrices this is $n - 1$, and $I$ is a common point. For the skew matrices it is $\tfrac12 n(n - 1) - 1$. If $n$ is odd, then $\det A = \det(-A^{\mathsf T}) = -\det A$, so $\det A = 0$ and the intersection is empty. If $n$ is even, the block matrix with the blocks $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ on the diagonal is skew and has the determinant $1$.
:::

::: solution exr:trnv-sphere-off
By @thm:trnv-whitney-approximation the map is homotopic to a smooth one, and by @thm:trnv-homotopy this is homotopic to a map $g \pitchfork Z$. Since $k < c$, the map $g$ misses $Z$.

Let $k + 1 < c$ and let $f_0, f_1 \colon S^k \to N \setminus Z$ be homotopic in $N$. Since $Z$ is closed, $N \setminus Z$ is a manifold, and in it $f_0$ and $f_1$ are homotopic to smooth maps. So we may take them to be smooth. By @cor:trnv-smooth-homotopy there is a smooth homotopy $G$ in $N$ from $f_0$ to $f_1$. We regard it as a map on the manifold $X = S^k \times [0, 1]$. Its boundary map misses $Z$, so it is transverse to $Z$. By @cor:trnv-fixed-boundary there is a map $G' \pitchfork Z$ on $X$ with the same boundary map. Since $\dim X = k + 1 < c$, the map $G'$ misses $Z$. It is a homotopy from $f_0$ to $f_1$ in $N \setminus Z$.
:::

::: solution exr:trnv-sphere-null
By @thm:trnv-whitney-approximation we may take the map $f \colon S^k \to S^n$ to be smooth. Since $k < n$, every point of $S^k$ is a critical point. By Sard's theorem (@thm:pou-sard) $f(S^k)$ has measure zero, so there is a point $q \in S^n$ outside it. The stereographic projection from $q$ is a homeomorphism $S^n \setminus \{q\} \to \mathbb{R}^n$. In $\mathbb{R}^n$ the map $t \mapsto (1 - t) u$ moves each point $u$ to $\mathbf{0}$. So $f$ is homotopic to a constant map in $S^n \setminus \{q\}$.

The first step is needed. A continuous map $S^k \to S^n$ can be onto, as the curves of Peano show.
:::

::: solution exr:trnv-compute-cubic
1. There are three roots exactly for $4a^3 + 27b^2 < 0$, that is for $a = -u$ with $u > 0$ and $|b| < 2u^{3/2}/\sqrt{27}$. For $u \leq c \leq 27/4$ we have $2u^{3/2}/\sqrt{27} \leq c$, so the region lies in the square. Its area is
$$ \int_0^c \frac{4 u^{3/2}}{\sqrt{27}} \, du = \frac{8 \, c^{5/2}}{5 \sqrt{27}} . $$
The square has the area $4c^2$. So the part is $\dfrac{2 \sqrt c}{5\sqrt{27}} \approx 0.0770 \sqrt c$.
2. The function `ShareOfThree` in `examples/G9/transversality/cubic.go` does this. The function $y^3 + ay + b$ has three roots exactly if $a < 0$ and it is positive at $-\sqrt{-a/3}$ and negative at $\sqrt{-a/3}$. The table shows one run with $1000$ pairs for each $c$. No pair disagreed with the sign of $4a^3 + 27b^2$. The three runs use the same random numbers, so their errors go in the same direction. The standard deviations of the counted parts are $0.006$, $0.008$ and $0.011$.

| $c$ | three roots | expected part |
| --- | --- | --- |
| $1/4$ | $0.049$ | $0.0385$ |
| $1$ | $0.097$ | $0.0770$ |
| $4$ | $0.178$ | $0.1540$ |

3. The roots are the preimages of $(-a, -b)$ under $(x, y) \mapsto (x, y^3 - xy)$, the map of @ex:trnv-cusp. A double root means that $(-a, -b)$ lies on the image of $S(f)$, a set of critical values. By Sard's theorem (@thm:pou-sard) this set has measure zero, so a random pair is outside it with probability $1$.
:::

::: solution exr:trnv-noncompact
Let $\beta \colon \mathbb{R} \to [0, 1]$ be smooth with $\beta(0) = 1$ and $\beta(x) = 0$ for $|x| \geq 1$. Let $q(x) = 1/(1 + x^2)$ and $g_n(x) = (x, \, q(x)(1 - \beta(x - n)))$. The second component is at least $0$, and it is $0$ at $x = n$. So its derivative there is $0$, and $g_n$ is not transverse to the $x$-axis at $n$. The difference $g_n - f$ has the second component $-q(x) \beta(x - n)$, which is $0$ outside $[n - 1, n + 1]$. Since $q$ and $q'$ tend to $0$ at infinity and $\beta$, $\beta'$ are bounded, the difference and its derivative tend to $0$ uniformly.

So the maps transverse to the closed set $Z$ are open neither for uniform bounds on compact sets nor for one uniform bound on $\mathbb{R}$. Let $\delta(x) = q(x)/2$. If $|g - f| < \delta$, then the second component of $g$ is more than $q/2 > 0$. So $g$ misses $Z$ and is transverse to it.
:::

::: solution exr:trnv-embeddings-open
1. First, $|g'(t)| > 1 - 2/\pi > 0$, so $g$ defines an immersion. Let $s < t$ be parameters of different points. We may take $d = t - s \in (0, \pi]$, by adding a period to one of them and changing their names. Then $|\gamma(t) - \gamma(s)| = 2 \sin(d/2) \geq 2d/\pi$, since the sine is concave on $[0, \pi/2]$. With $u = g - \gamma$ we have $|u(t) - u(s)| \leq \int_s^t |u'| < 2d/\pi$. So $g(t) - g(s) \neq \mathbf{0}$. An injective immersion of the compact circle is an embedding.
2. Let $c > 2/\pi$. Choose a smooth function $\lambda$ with period $2\pi$, with $|\lambda| \leq c$, with the integral $2$ over $[0, \pi]$ and the integral $-2$ over $[\pi, 2\pi]$. This is possible since $c\pi > 2$: take a constant between $2/\pi$ and $c$ on most of the interval $[0, \pi]$, a smooth descent to $0$ near its ends, and the negative on $[\pi, 2\pi]$. Let $g(t) = \gamma(t) + \bigl( \int_0^t \lambda, \, 0 \bigr)$. It has the period $2\pi$ and $|g' - \gamma'| \leq c$. But $g(0) = (1, 0)$ and $g(\pi) = (-1 + 2, 0) = (1, 0)$, so $g$ is not injective.
3. *The number $a$.* If there is none, there are $x_j \neq y_j$ with $|f(x_j) - f(y_j)|/|x_j - y_j| \to 0$. After passing to a subsequence, $x_j \to x$ and $y_j \to y$. Then $f(x) = f(y)$, so $x = y$. As in @eq:trnv-difference-quotient, in a chart the quotients tend to $|df_x(u)|$ for a vector $u \neq \mathbf{0}$, up to a factor that is bounded from below. So $df_x(u) = \mathbf{0}$, a contradiction. *The number $C$.* Take finitely many charts whose images contain closed balls $\overline{B_i}$ such that the open balls cover $M$. By a Lebesgue number there is an $\eta > 0$ such that points of $M$ with $|x - y| < \eta$ lie in one common ball. *Near the diagonal:* if $|x - y| < \eta$, integrate the derivative of $u$ along the segment in the ball. It is at most a constant times $d_1(f, g)$, and the distance in the chart is at most a constant times $|x - y|$. *Far from the diagonal:* if $|x - y| \geq \eta$, then $|u(x) - u(y)| \leq 2 d_1(f, g) \leq (2/\eta) \, d_1(f, g) \, |x - y|$. The larger constant is $C$. Now let $d_1(f, g) < \delta = a/(2C)$. Then $|g(x) - g(y)| \geq (a - a/2)|x - y|$, so $g$ is injective. For a curve in $M$ through $x$ with the velocity $v$ the same estimate gives $|dg_x(v)| \geq (a/2)|v|$. So $g$ is an injective immersion, and an embedding.
:::

::: solution exr:trnv-symmetric-rank
Let $A_0$ be symmetric of rank $i$. The image of $A_0$ is the orthogonal complement of $\ker A_0$. In an orthonormal basis whose last $n - i$ vectors span $\ker A_0$, the matrix $A_0$ has the blocks $P_0$, $0$, $0$, $0$ with an invertible symmetric $P_0$ of size $i$. A change to another orthonormal basis is a linear isomorphism of the space of the symmetric matrices, and it keeps the rank. For a symmetric $A$ near $A_0$ write $P$, $Q$, $Q^{\mathsf T}$, $S$ for its blocks. By @eq:trnv-block the rank is $i$ exactly if
$$ \Psi(A) = S - Q^{\mathsf T} P^{-1} Q = 0 . $$
The matrix $\Psi(A)$ is symmetric of size $n - i$, and $\Psi$ is a submersion to the space of these matrices, since $S$ is free. This space has the dimension $\tfrac12(n - i)(n - i + 1)$, which is the codimension.

At $A_0$ we have $Q = 0$, so the derivative of $\Psi$ sends $B$ to its block in the place of $S$. Its kernel consists of the symmetric $B$ for which this block is $0$. This says $\mathbf{v}^{\mathsf T} B \mathbf{w} = 0$ for all $\mathbf{v}, \mathbf{w} \in \ker A_0$.

The codimensions for the kernels of dimension $1$, $2$, $3$ are $1$, $3$, $6$. A family with one or two parameters that is transverse to all these submanifolds has only matrices whose kernel has a dimension of at most $1$. In a family with three parameters a kernel of dimension $2$ can occur at isolated points and stay there after a push.
:::

::: solution exr:trnv-distinct-values
We call the functions of the exercise good.

*Dense.* By @cor:trnv-generic there is, near a given function, an $f$ with invertible Hessians at its critical points $p_1, \dots, p_l$. Choose smooth functions $\beta_i \geq 0$ with disjoint supports, with $\beta_i = 1$ on a neighbourhood $V_i$ of $p_i$. Let $f_{\mathbf{c}} = f + \sum c_i \beta_i$. On the compact set $M \setminus \bigcup V_i$ the differential $df$ has no zero. So for small $|\mathbf{c}|$ the differential of $f_{\mathbf{c}}$ has no zero there either. On $V_i$ we have $df_{\mathbf{c}} = df$. So $f_{\mathbf{c}}$ has the same critical points with the same Hessians, and the values are $f(p_i) + c_i$. For arbitrarily small $\mathbf{c}$ these are all different. For $\mathbf{c} \to \mathbf{0}$ we have $d_q(f_{\mathbf{c}}, f) \to 0$ for each $q$.

*Open.* Let $f$ be good. Around each $p_i$ take a chart and a small closed ball $K_i$ in it with the centre $p_i$, such that the matrix $A = \operatorname{Hess} f(p_i)$ satisfies $|\operatorname{Hess} f(x) - A| \leq \tfrac14 |A^{-1}|^{-1}$ on $K_i$, for the operator norm. If $d_2(f, g)$ is small, then $|\operatorname{Hess} g(x) - A| \leq \tfrac12 |A^{-1}|^{-1}$ on $K_i$. By the mean value theorem $|\nabla g(x) - \nabla g(y) - A(x - y)| \leq \tfrac12 |A^{-1}|^{-1} |x - y|$, and $|A(x - y)| \geq |A^{-1}|^{-1}|x - y|$. So $\nabla g$ is injective on $K_i$, and $g$ has at most one critical point in $K_i$. Its Hessian there is invertible. Outside the interiors of the $K_i$ the differential $df$ has no zero on a compact set, so $dg$ has none for small $d_1(f, g)$. Choose the $K_i$ so small that the intervals $f(K_i)$ are disjoint. For small $d_0(f, g)$ the sets $g(K_i)$ are disjoint too. So different critical points of $g$ have different values.
:::

::: solution exr:trnv-circle-maps
Call $f$ good if it satisfies the condition. There is a good map near each map. First, @thm:trnv-jet for $L_0(S^1, S^1)$, which has codimension $1$, gives a map near it whose second derivative is not $0$ at each critical point. Then we make the values different as in the solution of @exr:trnv-distinct-values. If $f$ is stable, then $f = \psi \circ g \circ \varphi$ with a good $g$ and diffeomorphisms $\psi$, $\varphi$. The critical points of $f$ are the points $\varphi^{-1}(q)$ for the critical points $q$ of $g$. By the chain rule $f'' \neq 0$ there, since the terms with $g'(q) = 0$ vanish. The values are $\psi(g(q))$, which are all different. So $f$ is good.

Now let $f$ be good and let $g$ be near $f$.

*No critical points.* Let $F, G \colon \mathbb{R} \to \mathbb{R}$ be lifts, with $F(x + 2\pi) = F(x) + 2\pi d$. The derivatives $F'$ and $G'$ have no zeros and the same sign. The maps $f$ and $g$ have the same degree $d$, since near maps are homotopic (@exr:trnv-near-homotopic). Here $d \neq 0$, since $F$ is monotone. So $F$ and $G$ are diffeomorphisms of $\mathbb{R}$. Let $\Phi = F^{-1} \circ G$. Then $F(\Phi(x) + 2\pi) = G(x) + 2\pi d = G(x + 2\pi)$, so $\Phi(x + 2\pi) = \Phi(x) + 2\pi$. Hence $\Phi$ defines a diffeomorphism $\varphi$ of $S^1$ with $g = f \circ \varphi$.

*With critical points.* Let $p_1, \dots, p_l$ be the critical points of $f$ in cyclic order. By the proof of @exr:trnv-distinct-values, $g$ has at most one critical point near each $p_i$ and no others. Since $f'$ changes its sign at $p_i$, so does $g'$ near $p_i$. So there is exactly one critical point $q_i$ of $g$ near $p_i$. The values $w_i = g(q_i)$ are near the different points $v_i = f(p_i)$, so they have the same cyclic order on $S^1$. There is a diffeomorphism $\psi$ of $S^1$ near the identity with $\psi(v_i) = w_i$ for all $i$: move the $v_i$ inside small disjoint arcs. We replace $f$ by $\psi \circ f$ and may take $v_i = w_i$.

Choose lifts $F$ and $G$ that are near each other. Then $F(p_i) = G(q_i)$, since both are lifts of $v_i$ and are near each other. On the arc from $p_i$ to $p_{i+1}$ the function $F$ is strictly monotone, and so is $G$ on the arc from $q_i$ to $q_{i+1}$, with the same end values. Let $\varphi$ be $F^{-1} \circ G$ on each arc, with the inverse of the restriction of $F$. These maps fit together to a homeomorphism $\varphi$ of $S^1$ with $f \circ \varphi = g$. It is smooth with $\varphi' > 0$ inside the arcs. Near $p_i$ we have $F(x) = v \pm (x - p_i)^2 k(x)$ with a smooth $k > 0$, by Taylor's formula, so $F = v \pm u^2$ with the smooth coordinate $u = (x - p_i)\sqrt{k(x)}$. In the same way $G = v \pm w^2$ near $q_i$ with a coordinate $w$, and with the same sign, since the second derivatives are near. The map $\varphi$ keeps the sides of the critical points, so it is given by $u = w$. Hence $\varphi$ is smooth with $\varphi' > 0$ at $q_i$ too. So $g = f \circ \varphi$ with a diffeomorphism $\varphi$, and $f$ is stable.
:::

::: solution exr:trnv-triple-points
*The family.* Let $j \colon S \to \mathbb{R}^a$ be an embedding, and let $\mathcal{P}$ be the space of the polynomial maps $\mathbb{R}^a \to \mathbb{R}^3$ of degree at most $3$. Let $g_p = f + p \circ j$. For small $p$ this is an immersion near $f$ in every $d_q$, by @thm:trnv-stability.

*Values at different points.* Let $u_1, \dots, u_4 \in \mathbb{R}^a$ be different. For each $i$ there is a polynomial of degree at most $3$ that is $1$ at $u_i$ and $0$ at the other three points. It is a product of three affine functions. Each of them is $1$ at $u_i$ and $0$ at one other point. So $p \mapsto (p(u_1), \dots, p(u_4))$ is onto $(\mathbb{R}^3)^4$. The same holds for two and for three points.

*Transversality.* Let $S^{(k)}$ be the manifold of the $k$-tuples of different points of $S$, of dimension $2k$. The map $(x_1, \dots, x_k, p) \mapsto (g_p(x_1), \dots, g_p(x_k))$ from $S^{(k)} \times \mathcal{P}$ to $(\mathbb{R}^3)^k$ is a submersion for $k \leq 4$. So by @thm:trnv-parametric, for almost every $p$ the map $S^{(k)} \to (\mathbb{R}^3)^k$ is transverse to $\Delta_k = \{ (y, \dots, y) \}$ for $k = 2, 3, 4$. The codimension of $\Delta_k$ is $3(k - 1)$. Fix a small such $p$ and let $g = g_p$.

*Four points.* Here $8 < 9$, so there are none.

*Compactness.* Since $g$ is an immersion, each point of $S$ has a neighbourhood on which $g$ is injective. By a Lebesgue number there is an $\eta > 0$ such that $g(x) = g(y)$ and $x \neq y$ imply that $x$ and $y$ have a distance of at least $\eta$. So the set $W_k$ of the tuples in $S^{(k)}$ with equal values is closed in the product of $k$ copies of $S$, and it is compact.

*Three points.* The dimension of $S^{(3)}$ is $6$, which is the codimension of $\Delta_3$. So $W_3$ is a compact manifold of dimension $0$, a finite set.

*Two points.* The set $W_2$ is a compact submanifold of dimension $4 - 3 = 1$. At $(x, y) \in W_2$ transversality says that the vectors $(dg_x(v), dg_y(w))$ and $(z, z)$ span $\mathbb{R}^3 \times \mathbb{R}^3$. Under $(a, b) \mapsto a - b$, which is onto with the kernel $T\Delta_2$, this says $dg_x(T_xS) + dg_y(T_yS) = \mathbb{R}^3$. So the two tangent planes are different, and the sheets cross at an angle.
:::

::: solution exr:trnv-cusp-form
*Preparation.* We replace the target coordinate $Y$ by $Y - g_x(\mathbf{0}) X$. Then $g_x(\mathbf{0}) = 0$, and the conditions $g_y = g_{yy} = 0$, $g_{xy} \neq 0$, $g_{yyy} \neq 0$ at $\mathbf{0}$ stay. So the Taylor series of $g$ at $\mathbf{0}$ has no terms of degree at most $1$, no term $y^2$, a term $g_{xy} \, xy$ and a term $e y^3$ with $e = g_{yyy}/6 \neq 0$.

*Division.* We write the given statement for $u = y^3$ as
$$ y^3 = 3a(f) \, y^2 + b(f) \, y + c(f) $$
with smooth functions $a$, $b$, $c$ of $(X, Y)$ near $\mathbf{0}$. We compare Taylor coefficients at $\mathbf{0}$, where $f = (x, g)$.

- The constant term gives $c(\mathbf{0}) = 0$. The term $y$ gives $b(\mathbf{0}) = 0$, and the term $y^2$ gives $a(\mathbf{0}) = 0$, since $g$ has neither.
- The term $x$ gives $c_X(\mathbf{0}) = 0$.
- The term $y^3$ gives $1 = c_Y(\mathbf{0}) \, e$. The products $a(f)y^2$ and $b(f)y$ do not contain $y^3$, since $g(0, y)$ starts with $e y^3$. So $c_Y(\mathbf{0}) \neq 0$.
- The term $xy$ gives $0 = b_X(\mathbf{0}) + c_Y(\mathbf{0}) \, g_{xy}$. The terms of degree $2$ of $c$ contribute only $x^2$ and terms of degree at least $3$. So $b_X(\mathbf{0}) \neq 0$.

*Completing the cube.* Put $y' = y - a(f)$. Since $y^3 - 3a y^2 - b y - c = 0$ with $y = y' + a$, we get
$$ y'^3 - (b + 3a^2) \, y' - (c + ab + 2a^3) = 0 . $$
Let $b' = b + 3a^2$ and $c' = c + ab + 2a^3$, two functions of $(X, Y)$. The equation says $c'(f) = y'^3 - b'(f) \, y'$.

*The coordinates.* In the target take $X' = b'(X, Y)$ and $Y' = c'(X, Y)$. At $\mathbf{0}$ the functions $a$, $b$ and $c$ vanish, so $b'_X = b_X \neq 0$, $c'_X = c_X = 0$ and $c'_Y = c_Y \neq 0$. The Jacobian determinant is $b_X c_Y \neq 0$. In the source take $x' = b'(f(x, y))$ and $y' = y - a(f(x, y))$. Since $f$ has the partial derivatives $(1, 0)$ and $(0, 0)$ at $\mathbf{0}$, the partial derivatives of $x'$ are $b_X$ and $0$, and $\partial y'/\partial y = 1$. The determinant is $b_X \neq 0$. By the inverse function theorem both pairs are coordinates near $\mathbf{0}$. In them the map $f$ is
$$ X' = x' , \qquad Y' = y'^3 - x' y' . $$
:::
