---
title: The principal eigenvalue
---

## Drift

A drop of ink sits in a channel, and the water flows to the right with the speed $b$. The walls at the ends swallow the ink. After a long time the amount of ink decays like $e^{-\lambda t}$. How fast?

::: example ex:eei-drift (Drift on an interval)
Let $Lu = -u'' + bu'$ on $(0, 1)$ with a constant $b$. Put $u = e^{bx/2} v$. Then $Lu = e^{bx/2} \big( -v'' + \frac{b^2}{4} v \big)$. So $Lu = \lambda u$ with $u(0) = u(1) = 0$ means $-v'' = \big( \lambda - \frac{b^2}4 \big) v$, and
$$ \lambda_k = k^2 \pi^2 + \frac{b^2}{4} , \qquad u_k = e^{bx/2} \sin k \pi x . $$ {#eq:eei-drift}
For $b = 4$ the first one is $\pi^2 + 4 = 13.8696$ with $u_1 = e^{2x} \sin \pi x > 0$. The drift pushes the ink against a wall, so it disappears faster (@fig:eei-principal).
:::

::: figure fig:eei-principal {fig=n11-eei-principal width=0.8}
The positive eigenfunctions of $-u'' + bu'$ on $(0, 1)$ for $b = 0$, $4$ and $12$, with largest value $1$. The eigenvalues are $9.870$, $13.87$ and $45.87$.
:::

In one dimension a change of the unknown function removes the drift. In the plane this works only if $b$ is a gradient (@exr:eei-gradient-drift). A drift that turns has another effect.

::: example ex:eei-rotation (Stirring)
Let $U$ be the unit disc and $Lu = -\Delta u + \beta \, \partial_\theta u$, where $\partial_\theta = x \partial_y - y \partial_x$ is the derivative along circles. The functions $u = J_m(j_{m,k} r) \, e^{\pm i m \theta}$ of @thm:psv-disc satisfy $-\Delta u = j_{m,k}^2 u$ and $\partial_\theta u = \pm i m u$. So the eigenvalues are
$$ \lambda = j_{m,k}^2 \pm i \beta m , \qquad m \ge 0 , \ k \ge 1 . $$ {#eq:eei-rotation}
For $\beta \ne 0$ only those with $m = 0$ are real. The smallest real part belongs to $j_{0,1}^2 = 5.783$. This number is real, its eigenfunction $J_0(j_{0,1} r)$ is positive, and it does not depend on $\beta$ (@fig:eei-complex).
:::

::: figure fig:eei-complex {fig=n11-eei-complex width=0.95}
Eigenvalues in the complex plane. (a) $-\Delta + \beta \partial_\theta$ in the unit disc for $\beta = 6$, from @eq:eei-rotation. (b) $-\Delta + b \cdot \nabla$ in the unit square for $b = 60 \, (\frac12 - y, x - \frac14)$, computed on a grid with $40$ steps in each direction. The large dots are the principal eigenvalues $5.783$ and $34.95$. All others lie to the right of the dashed lines.
:::

This is no accident. In both examples one eigenvalue is real, has a positive eigenfunction, and lies to the left of all others.

## Positive functions

In this section let $U$ be bounded and connected with a boundary of class $C^\infty$, and let
$$ Lu = -\sum_{i,j=1}^n a_{ij} \, \partial_{ij} u + b \cdot \nabla u + cu $$ {#eq:eei-operator}
be uniformly elliptic with $a_{ij} = a_{ji}$, $b_i$ and $c$ in $C^{0,\gamma}(\bar U)$, $0 < \gamma < 1$. The sign of $c$ is free. A complex number $\lambda$ is an *eigenvalue* of $L$ if there is a complex function $u \ne 0$ of class $C^2$ on $\bar U$ with $Lu = \lambda u$ in $U$ and $u = 0$ on $\partial U$. The field $\nu$ is the outward normal.

We say that a function $g$ of class $C^1$ on $\bar U$ is *strictly positive* if $g > 0$ in $U$, and $g = 0$ and $\partial_\nu g < 0$ on $\partial U$. By @cor:emx-positive a function $u$ of class $C^2$ on $\bar U$ with $u \ge 0$ and $Lu \ge 0$ in $U$, $u = 0$ on $\partial U$, is $0$ or strictly positive. This holds for each sign of $c$. Hopf's lemma enters here, and once more in the proof of part 3 below.

::: lemma lem:eei-order (Strictly positive functions dominate)
Let $g$ be strictly positive, and let $h$ be of class $C^1$ on $\bar U$ with $h = 0$ on $\partial U$. There is a number $M$ with $|h| \le M g$ in $U$.
:::

::: proof
Let $m > 0$ be the minimum of $-\partial_\nu g$ on $\partial U$. The boundary is smooth and $\nabla g$ is uniformly continuous. So there is $t_0 > 0$ such that each $x \in U$ with a distance $t < t_0$ from $\partial U$ has the form $x = y - t \nu(y)$ with $y \in \partial U$, the segment from $y$ to $x$ is in $\bar U$, and $-\nabla g \cdot \nu(y) \ge \frac m2$ on it. Then $g(x) \ge \frac m2 t$, and $|h(x)| \le t \max |\nabla h|$. So $|h| \le \frac2m \max |\nabla h| \, g$ near the boundary. The other points of $U$ form a compact set, on which $g$ has a positive minimum.
:::

In the proofs below we take a multiple $tg$ that lies above $h$, and lower it until it cannot go lower. The lemma says that this is possible. If $tg - h$ is still strictly positive, it can go lower.

::: theorem thm:eei-principal (Principal eigenvalue)
Let $U$ and $L$ be as above.

1. There are a real eigenvalue $\lambda_1$ of $L$ and an eigenfunction $\varphi_1 \in C^{2,\gamma}(\bar U)$ for it that is strictly positive.
2. $\lambda_1$ is simple: each eigenfunction for $\lambda_1$ is a multiple of $\varphi_1$, and $(L - \lambda_1) u = \varphi_1$ has no solution $u$ of class $C^2$ on $\bar U$ with $u = 0$ on $\partial U$.
3. Each eigenvalue $\lambda \ne \lambda_1$ of $L$ satisfies $\operatorname{Re} \lambda > \lambda_1$.
4. No eigenfunction for another eigenvalue is $\ge 0$ in $U$.
:::

The number $\lambda_1 = \lambda_1(L)$ is the **principal eigenvalue** of $L$, and $\varphi_1$ is a *principal eigenfunction*. The plan of the proof: the inverse of $L$, after a shift, maps positive functions to strictly positive ones. We look for a fixed point of the inverse in the set of positive functions, and Schauder's theorem gives it. The other parts compare functions with $\varphi_1$.

::: proof
*Part 1.* Let $K \ge 0$ with $c + K \ge 0$. The functions $\varphi$ do not change if $L$ is replaced by $L + K$, and $\lambda$ becomes $\lambda + K$. So let $c \ge 0$.

Let $X$ be the space of the functions of class $C^1$ on $\bar U$ that are $0$ on $\partial U$, with the norm of $C^1(\bar U)$. A bounded set of $X$ is bounded in $C^{0,\gamma}(\bar U)$. For $f \in X$ let $Gf \in C^{2,\gamma}(\bar U)$ be the solution of $L(Gf) = f$ in $U$, $Gf = 0$ on $\partial U$ (@thm:esc-solvability). By @eq:esc-solvability $G$ maps bounded sets of $X$ to bounded sets of $C^{2,\gamma}(\bar U)$. By @prop:esc-compact these have compact closure in $X$. So $G \colon X \to X$ is linear and compact. If $f \ge 0$ and $f \ne 0$, then $Gf$ is strictly positive: it is $\ge 0$ by @prop:emx-bound for $-Gf$, and it is not $0$. So $f \le g$ gives $Gf \le Gg$.

Let $P = \{ u \in X : u \ge 0 \}$, and let $w$ be the solution of $Lw = 1$ in $U$, $w = 0$ on $\partial U$. It is in $P$ and not $0$. By @lem:eei-order there is $M > 0$ with $w \le M \, Gw$.

*Too large a factor.* Let $\mu > M$. We claim that no $u \in P$ satisfies $u = \mu \, G(u + w)$. For such a $u$ we would have $u \ge \mu \, Gw \ge \frac\mu M w$. If $u \ge s w$ for some $s > 0$, then $u \ge \mu \, Gu \ge \mu s \, Gw \ge \frac{\mu}{M} s \, w$. So $u \ge \big( \frac\mu M \big)^k w$ for all $k$, which is impossible.

*Fixed points on large spheres.* Fix $\mu = 2M$, and let $S(u) = \mu \, G(u + w)$ for $u \in P$. For $R > 0$ let $P_R = \{ u \in P : \lVert u \rVert \le R \}$, with the norm of $X$. This set is closed, bounded and convex. The map
$$ S_R(u) = \begin{cases} S(u) , & \lVert S(u) \rVert \le R , \\ R \, S(u) / \lVert S(u) \rVert , & \lVert S(u) \rVert > R , \end{cases} $$
maps $P_R$ into itself. It is continuous, and its range has compact closure, because $S(P_R)$ has. By @thm:fred-schauder-fixed-point there is $u_R \in P_R$ with $S_R(u_R) = u_R$. The first case is excluded by the claim. So $u_R = t_R S(u_R)$ with $0 < t_R < 1$, and $\lVert u_R \rVert = R$.

*The limit.* Let $v_R = u_R / R$ and $\mu_R = 2M t_R$. Then $\lVert v_R \rVert = 1$, $v_R \ge 0$ and
$$ v_R = \mu_R \, G\Big( v_R + \frac wR \Big) , \qquad 0 < \mu_R < 2M . $$ {#eq:eei-fixed}
Let $R \to \infty$. For a sequence of values $R$ the numbers $\mu_R$ converge to some $\mu_0$, and the functions $G(v_R + \frac wR)$ converge in $X$, because $G$ is compact. So $v_R$ converges in $X$ to a function $v \ge 0$ with $\lVert v \rVert = 1$ and $v = \mu_0 Gv$. Since $v \ne 0$, we have $\mu_0 > 0$. So $Lv = \mu_0 v$, and $v$ is strictly positive. Take $\varphi_1 = v$ and $\lambda_1 = \mu_0$, which is $\mu_0 - K$ for the operator before the shift.

*Part 2.* Let $u$ be a real eigenfunction for $\lambda_1$. After a change of sign $u > 0$ at some point. Let $t$ be the smallest number with $t \varphi_1 \ge u$. It exists by @lem:eei-order, and $t > 0$. The function $z = t \varphi_1 - u \ge 0$ satisfies $(L - \lambda_1) z = 0$. If $z \ne 0$, it is strictly positive, so $z \ge \delta \varphi_1$ for some $\delta > 0$ by the lemma, and $t$ could be smaller. So $u = t \varphi_1$. For complex $u$ take the real and the imaginary part.

Suppose that $(L - \lambda_1) u = \varphi_1$ with $u = 0$ on $\partial U$. We may take $u$ real. The functions $u + s \varphi_1$ satisfy the same equation. Let $s$ be the smallest number with $z = u + s \varphi_1 \ge 0$. Then $(L - \lambda_1) z = \varphi_1 \ge 0$ and $z \ne 0$. So $z$ is strictly positive, and $s$ could be smaller.

*Part 3.* Let $Lu = \lambda u$ with a complex $u \ne 0$ and $\operatorname{Re} \lambda \le \lambda_1$. We show $\lambda = \lambda_1$. Near a point with $u \ne 0$ write $u = r e^{i \vartheta}$ with real functions $r > 0$ and $\vartheta$ of class $C^2$. The product and the chain rule give
$$ e^{-i\vartheta} L(r e^{i\vartheta}) = Lr + r \, A \nabla \vartheta \cdot \nabla \vartheta + i q $$
with a real function $q$. The left side is $\lambda r$. So the real parts give
$$ (L - \lambda_1) r = (\operatorname{Re} \lambda - \lambda_1) \, r - r \, A \nabla \vartheta \cdot \nabla \vartheta \le 0 \qquad \text{where } u \ne 0 . $$ {#eq:eei-modulus}
By @lem:eei-order, for the real and the imaginary part of $u$, the quotient $|u| / \varphi_1$ is bounded in $U$. Let $t > 0$ be its supremum, and let $z = t \varphi_1 - |u| \ge 0$.

First suppose that $z = 0$ at some point of $U$. At such a point $u \ne 0$, and $(L - \lambda_1) z \ge 0$ in a ball around it. By @cor:emx-positive $z = 0$ in this ball. So the set $\{ z = 0 \}$ is open and closed in $U$, and it is $U$. Now $r = |u| = t \varphi_1$ in $U$, and the left side of @eq:eei-modulus is $0$. Both terms on its right side are $\le 0$, so both are $0$. The second one gives $\nabla \vartheta = 0$. Hence $u$ is a constant times $\varphi_1$, and $\lambda = \lambda_1$.

Now suppose that $z > 0$ in $U$. Then there are $x_j \in U$ with $|u(x_j)| / \varphi_1(x_j) \to t$, and after passing to a subsequence $x_j \to x_0 \in \partial U$. On $\partial U$ the gradients of $\varphi_1$ and of the two parts of $u$ point along $\nu$. As in the proof of the lemma, the quotients converge to $|\partial_\nu u(x_0)| / |\partial_\nu \varphi_1(x_0)|$. So $|\partial_\nu u(x_0)| = t \, |\partial_\nu \varphi_1(x_0)| > 0$. Hence $u \ne 0$ in $B_\delta(x_0) \cap U$ for some $\delta > 0$, and there $(L - \lambda_1) z \ge 0$ and $z > 0$, with $z(x_0) = 0$. Choose a ball $B \subset B_\delta(x_0) \cap U$ that touches $\partial U$ at $x_0$. By @lem:emx-hopf, case 3, for $-z$
$$ \liminf_{\tau \to 0^+} \frac{z(x_0 - \tau \nu)}{\tau} > 0 . $$
But this limit is $t \, |\partial_\nu \varphi_1(x_0)| - |\partial_\nu u(x_0)| = 0$. So this case does not occur.

*Part 4.* Let $Lu = \lambda u$ with $u \ge 0$, $u \ne 0$. Then $\lambda$ is real, and $\lambda \ge \lambda_1$ by part 3. Since $(L - \lambda) u = 0$, $u$ is strictly positive. Let $s$ be the largest number with $z = u - s \varphi_1 \ge 0$. By the lemma it exists and $s > 0$. We have $(L - \lambda_1) z = (\lambda - \lambda_1) u \ge 0$. If $z$ were strictly positive, $s$ could be larger. So $z = 0$, and $\lambda = \lambda_1$.
:::

Parts 1 and 2 for matrices with positive entries are a theorem of Perron, and for compact operators that map positive functions to strictly positive ones a theorem of Krein and Rutman (@exr:eei-perron). If $L$ is symmetric and has the form of @sec:eei-symmetric with $\rho = 1$, then $\lambda_1$ is the first eigenvalue there. The function $\varphi_1$ is also an eigenfunction in the sense of @eq:eei-weak. The first eigenfunction there has one sign (@exr:eei-simple), so the two are not orthogonal, and they belong to the same eigenvalue.

## The sign of the principal eigenvalue

Chapter 5 asked for which operators with $c < 0$ the maximum principle holds. This is the answer.

::: theorem thm:eei-maximum (The maximum principle and the principal eigenvalue)
Let $U$ and $L$ be as in @thm:eei-principal. The following are equivalent.

1. $\lambda_1(L) > 0$.
2. There is a function $w$ of class $C^2$ on $\bar U$ with $w > 0$ on $\bar U$ and $Lw \ge 0$ in $U$.
3. *The maximum principle holds:* let $u$ be of class $C^2$ on $U$ and continuous on $\bar U$, with $Lu \le 0$ in $U$ and $u \le 0$ on $\partial U$. Then $u \le 0$ in $U$.
:::

::: proof
*From 1 to 2.* By part 3 of @thm:eei-principal $0$ is not an eigenvalue. By @cor:esc-fredholm there is $w \in C^{2,\gamma}(\bar U)$ with $Lw = 0$ in $U$ and $w = 1$ on $\partial U$. Let $s \ge 0$ be the smallest number with $z = w + s \varphi_1 \ge 0$ in $U$. It exists, because $w > 0$ near $\partial U$ and $\varphi_1$ has a positive minimum on compact subsets of $U$. We have $Lz = s \lambda_1 \varphi_1 \ge 0$, and $z = 1$ on $\partial U$. By @cor:emx-positive $z > 0$ in $U$, so $z$ has a positive minimum on $\bar U$. If $s > 0$, then $s$ could be smaller. So $s = 0$ and $w = z > 0$ on $\bar U$.

*From 2 to 3.* This is @prop:emx-supersolution.

*From 3 to 1.* If $\lambda_1 \le 0$, then $L \varphi_1 = \lambda_1 \varphi_1 \le 0$ in $U$ and $\varphi_1 = 0$ on $\partial U$. But $\varphi_1 > 0$, so the maximum principle fails.
:::

For $c \ge 0$ the function $w = 1$ shows $\lambda_1 > 0$. For $-u'' - \mu u$ on $(0, 1)$ we have $\lambda_1 = \pi^2 - \mu$, and the theorem gives the limit $\mu < \pi^2$ of @ex:emx-threshold. A drift helps: for $-u'' + 4u' - \mu u$ the maximum principle holds up to $\mu < 13.8696$.

How can we find $\lambda_1$ without solving an equation? For symmetric operators each trial function gives an upper bound, by the Rayleigh quotient. The next formula needs no symmetry, and it gives lower bounds.

::: corollary cor:eei-min-max (A formula with positive functions)
Let $U$ and $L$ be as in @thm:eei-principal. Then
$$ \lambda_1(L) = \max_{w} \ \inf_{x \in U} \frac{Lw(x)}{w(x)} , $$ {#eq:eei-min-max}
where $w$ runs over the functions of class $C^2$ on $U$ with $w > 0$ in $U$. So each such $w$ gives a lower bound for $\lambda_1$.
:::

::: proof
For $w = \varphi_1$ the infimum is $\lambda_1$. Let $w > 0$ be of class $C^2$ on $U$, and suppose that $\lambda = \inf_U \frac{Lw}{w} > \lambda_1$. Then $(L - \lambda_1) w \ge (\lambda - \lambda_1) w > 0$.

*A strip.* We need the maximum principle for $L - \lambda_1$ near the boundary, where $w$ may do anything but be negative. There are $\delta > 0$ and a function $g$ of class $C^2$ with $1 \le g \le 2$ and $(L - \lambda_1) g \ge 0$ on $N = \{ x \in U : \operatorname{dist}(x, \partial U) < \delta \}$. Let $d$ be the distance to $\partial U$, which is of class $C^2$ near $\partial U$ with $|\nabla d| = 1$, and take $g = 2 - (1 - d/\delta)^2$. Then $A \nabla d \cdot \nabla d \ge a_0$, and
$$ (L - \lambda_1) g \ge \frac{2 a_0}{\delta^2} - \frac{C}{\delta} - C \ge 0 $$
for small $\delta$, where $C$ depends on $U$, $\lambda_1$ and the bounds of the coefficients.

*Claim.* If $s > 0$ and $sw \ge \varphi_1$ on $U \setminus N$, then $sw \ge \varphi_1$ in $U$. For $\varepsilon > 0$ let $u = \varphi_1 - sw - \varepsilon g$ in $N$. Then $(L - \lambda_1) u \le 0$. On the inner boundary of $N$ we have $u \le 0$. Since $w > 0$ and $\varphi_1 = 0$ on $\partial U$, we have $u < 0$ at all points with $d(x) \le \eta$, if $\eta$ is small. So $u \le 0$ on the boundary of $\{ \eta < d < \delta \}$, and by @prop:emx-supersolution with the function $g$ also inside. Let $\eta \to 0$ and then $\varepsilon \to 0$.

*End.* $U \setminus N$ is compact and $w > 0$ on it. By the claim there is a smallest $s$ with $sw \ge \varphi_1$ in $U$, and $s > 0$. Let $z = sw - \varphi_1 \ge 0$. Then $(L - \lambda_1) z > 0$. So $z \ne 0$, and $z > 0$ in $U$ by @cor:emx-positive. On the compact set $U \setminus N$ we can lower $s$ a little and still have $sw \ge \varphi_1$. By the claim this holds in $U$, which contradicts the choice of $s$.
:::

::: example ex:eei-barta (A lower bound in one line)
For $-\Delta$ in the unit disc let $w = 1 - r^4$. Then $-\Delta w = 16 r^2$, and the infimum is $0$, which is useless. For $w = 1 - r^2$ it is $\inf \frac{4}{1 - r^2} = 4$. A mixture is better: $w = (1 - r^2)(3 - r^2) = 3 - 4r^2 + r^4$ has $-\Delta w = 16 (1 - r^2)$, so
$$ \frac{-\Delta w}{w} = \frac{16}{3 - r^2} \ge \frac{16}3 = 5.333 . $$
The true value is $5.783$. The function was not a guess: $-\Delta w$ is $16$ times the first trial function $1 - r^2$. One step with the inverse of $L$ made the bound better, and @sec:eei-computing makes this an algorithm.
:::

::: check chk:eei-principal
1. In @ex:eei-drift find $\lambda_1$ for $b = -4$. Why is it the same as for $b = 4$?
2. Where does the proof of part 1 use that $M$ is finite?
3. Let $c$ be a constant that we add to $L$. How do $\lambda_1$ and $\varphi_1$ change?
4. Let $\lambda_1(L) > 0$. Show that $Lu = f$ with $u = 0$ on $\partial U$ has exactly one solution for each $f \in C^{0,\gamma}(\bar U)$, and that $f \ge 0$ gives $u \ge 0$.
5. Does @cor:eei-min-max stay true if $w$ may change its sign and the infimum runs over the points with $w \ne 0$?
:::
