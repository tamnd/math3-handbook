---
title: Up to the boundary
---

## A complement that is not thin

Near a boundary point a solution can fail to take its boundary value. The spine of @ex:pgn-spine is an example for the Laplace operator. The proof of @sec:edg-oscillation shows what we need. There half of the ball had to be free of large values. If $u = 0$ on $\partial U$ and we extend $u$ by $0$, then the complement of $U$ is free of large values. So it is enough that the complement has a definite size.

We say that the bounded open set $U$ *has a thick complement* if there are $\theta > 0$ and $r_0 \in (0, 1]$ with
$$ |B_r(x) \setminus U| \ge \theta \, r^n \qquad \text{for all } x \in \partial U \text{ and } 0 < r \le r_0 . $$ {#eq:edg-density}
All Lipschitz domains have this property, and so do all convex domains (@fig:edg-density).

::: figure fig:edg-density {fig=n11-edg-density width=0.9}
Three boundary points $x$ of a domain $U$, which is shaded. (a) At a corner the complement fills a fixed part of each small ball. (b) At the tip of a cusp that points out of $U$ the complement fills almost the whole ball. (c) If the cusp points into $U$, the part of the complement goes to $0$, and @eq:edg-density fails.
:::

::: lemma lem:edg-boundary-levels (Level inequalities across the boundary)
Let $U$ be bounded, $f \in L^{q/2}(U)$ and $F \in L^q(U; \mathbb{R}^n)$, both extended by $0$. Let $u, g \in H^1(U)$, let $g$ be continuous on $\bar U$, $u - g \in H_0^1(U)$ and $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ in $U$. Let $B_r$ be a ball and $k_0 \ge g$ on $\bar U \cap B_r$. Then the function
$$ w = (u - k_0)_+ \ \text{ in } B_r \cap U , \qquad w = 0 \ \text{ in } B_r \setminus U , $$
is in $H^1(B_r)$ and satisfies the level inequalities @eq:edg-levels in $B_r$ with the number $N_r$.
:::

::: proof
Let $\eta \in C_c^\infty(B_r)$. We show first that $\eta (u - k_0)_+ \in H_0^1(U)$. Let $\varphi_j \in C_c^\infty(U)$ with $\varphi_j \to u - g$ in $H^1(U)$, and let $w_j = (\varphi_j + g - k_0)_+$. In $B_r$ we have $w_j = 0$ wherever $\varphi_j = 0$, because $g \le k_0$ there. So $\eta w_j$ vanishes outside a compact subset of $U$, and it is in $H_0^1(U)$ by part 2 of @prop:esb-local-approximation. The sequence is bounded in $H^1(U)$ and tends to $\eta (u - k_0)_+$ in $L^2(U)$. A bounded sequence in the closed subspace $H_0^1(U)$ has a subsequence with a weak limit in $H_0^1(U)$ (@thm:wtop-reflexive-ball), and this limit is $\eta (u - k_0)_+$.

The extension by $0$ of a function in $H_0^1(U)$ is in $H^1(\mathbb{R}^n)$. So $\eta w \in H^1(\mathbb{R}^n)$ for each $\eta$, and $\nabla w$ is $\nabla u$ on $\{ u > k_0 \} \cap U$ and $0$ elsewhere. This is in $L^2(B_r)$, so $w \in H^1(B_r)$. For $k \ge 0$ the same argument with $k_0 + k$ shows that $v = \eta^2 (w - k)_+$ is in $H_0^1(U)$. So $v$ is allowed in @eq:edg-subsolution, and the proof of @lem:edg-caccioppoli goes through word for word.
:::

::: theorem thm:edg-boundary (Hölder continuity on the closure)
Let $U$ have a thick complement, and let $0 < \sigma \le 1$. Let $g \in H^1(U)$ be continuous on $\bar U$ with $|g(x) - g(y)| \le L |x - y|^\sigma$. Let $q > n$, $f \in L^{q/2}(U)$, $F \in L^q(U; \mathbb{R}^n)$, and let $u \in H^1(U)$ be the weak solution of $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ in $U$ with $u - g \in H_0^1(U)$. Then $u$ is continuous on $\bar U$, $u = g$ on $\partial U$, and
$$ |u(x) - u(y)| \le C S \, |x - y|^\gamma \quad \text{on } \bar U , \qquad S = \lVert u \rVert + \max_{\bar U} |g| + L + \lVert f \rVert_{L^{q/2}(U)} + \lVert F \rVert_{L^q(U)} . $$ {#eq:edg-boundary}
The numbers $\gamma \in (0, 1)$ and $C$ depend only on $n$, $q$, $a_0$, $a_1$, $\sigma$, $\theta$ and $r_0$.
:::

::: proof
*Bound.* For a ball of radius $1$ and $k_0 = \max |g|$ @lem:edg-boundary-levels and @thm:edg-bounded give $w \le C (\lVert u \rVert + N_1)$ in the ball of radius $\frac12$. The same holds for $-u$. So $|u| \le CS$ in $U$.

*At the boundary.* Let $x_0 \in \partial U$, let all balls have the center $x_0$, and let $r \le r_0$. Let $M(r) = \sup_{B_r \cap U} u$ and $k_0 = \sup_{\bar U \cap B_r} g$, so that $g(x_0) \le k_0 \le g(x_0) + L r^\sigma$. Suppose first that $h = M(r) - k_0 > 0$. The function $\frac wh$ of @lem:edg-boundary-levels is at most $1$, it is $0$ on $B_{r/2} \setminus U$, and it satisfies the level inequalities with the number $\frac{N_r}{h}$. By @eq:edg-density @lem:edg-oscillation applies. It gives an $\eta$ with $M(\frac r4) - k_0 \le (1 - \eta) h$ if $N_r \le \eta h$. If $N_r > \eta h$, then $M(\frac r4) - k_0 \le h < \frac1\eta N_r$. In all cases, also for $h \le 0$,
$$ M(\tfrac r4) \le k_0 + (1 - \eta) \big( M(r) - k_0 \big)_+ + \tfrac1\eta N_r . $$
Let $\omega(r) = (M(r) - g(x_0))_+$. We subtract $g(x_0)$ and use both bounds for $k_0$:
$$ \omega(\tfrac r4) \le (1 - \eta) \, \omega(r) + L r^\sigma + \tfrac1\eta N_r , \qquad N_r \le S r^\delta . $$
@lem:edg-decay with $\min(\sigma, \delta)$ gives $\omega(r) \le C S r^\gamma$. The same holds for $-u$ and $-g$, and we get
$$ |u(x) - g(x_0)| \le C S \, |x - x_0|^\gamma \qquad \text{for almost all } x \in U \text{ with } |x - x_0| < r_0 . $$ {#eq:edg-boundary-decay}

*Both together.* We may take the same $\gamma$ here and in @thm:edg-holder, with $\gamma \le \delta$. Let $x, y \in U$, let $t = |x - y|$, let $d$ be the distance of $x$ to $\partial U$, and let the distance of $y$ be at most $d$. By the bound for $|u|$ we may assume that $t \le \frac{r_0}{8}$.

If $t \ge \frac d2$, choose boundary points $x_0$ and $y_0$ next to $x$ and $y$. They are at most $5t$ apart. By @eq:edg-boundary-decay
$$ |u(x) - u(y)| \le |u(x) - g(x_0)| + |g(x_0) - g(y_0)| + |g(y_0) - u(y)| \le C S \, t^\gamma . $$
If $t < \frac d2$, use @eq:edg-holder in $B_d(x) \subset U$. For $d < \frac{r_0}{2}$ take $m = g(x_0)$. By @eq:edg-boundary-decay $m_2(u - m, B_d(x)) \le C S d^\gamma$, and $N_d \le S d^\delta$. So $|u(x) - u(y)| \le C (\frac td)^\gamma \, S d^\gamma = C S t^\gamma$. For $d \ge \frac{r_0}{2}$ take $m = 0$ and a ball of radius $\min(d, 1)$. So $u$ is uniformly continuous in $U$. It extends to $\bar U$, and by @eq:edg-boundary-decay the extension is $g$ on $\partial U$.
:::

The condition @eq:edg-density is sufficient, but not necessary. In the plane take the disc without the segment from $0$ to $e_1$. The complement has measure $0$ near the inner points of the segment. But @exr:pgn-exterior-cone shows that all points of the segment are regular for the Laplace operator. @sec:edg-green returns to this question.

## Eigenfunctions

N9 left a question open: are the eigenfunctions of $-\Delta$ continuous up to the boundary? For smooth $U$ Chapter 4 gave the answer. Now we need no smoothness.

::: proposition prop:edg-eigenfunctions (Eigenfunctions are bounded)
Let $U$ be bounded, let $V \colon U \to \mathbb{R}$ be measurable with $|V| \le \Lambda$, and let $u \in H_0^1(U)$ be a weak solution of $-\operatorname{div}(A \nabla u) = V u$. Then
$$ \sup_U |u| \le C \Lambda^{n/4} \, \lVert u \rVert , $$ {#eq:edg-eigenfunctions}
where $C$ depends only on $n$ and $a_0$. If $U$ has a thick complement, then $u$ is Hölder continuous on $\bar U$ and $u = 0$ on $\partial U$.
:::

::: proof
Let $k > 0$, $w_k = (u - k)_+$ and $S_k = \{ u > k \}$. The test function $w_k$ gives
$$ a_0 \lVert \nabla w_k \rVert^2 \le \Lambda \int_{S_k} (w_k + k) \, w_k \, dx \le \Lambda \big( \lVert w_k \rVert^2 + k |S_k|^{1/2} \lVert w_k \rVert \big) . $$
By @lem:edg-volume with $s = 2$ we have $\lVert w_k \rVert^2 \le C_1 \Lambda |S_k|^{2/n} \big( \lVert w_k \rVert^2 + k |S_k|^{1/2} \lVert w_k \rVert \big)$. If $C_1 \Lambda |S_k|^{2/n} \le \frac12$, the first term on the right goes to the left side, and
$$ \lVert w_k \rVert \le 2 C_1 \Lambda \, k \, |S_k|^{\frac12 + \frac2n} . $$ {#eq:edg-level-measure}
Let $k_j = k (2 - 2^{-j})$ and $y_j = |S_{k_j}|$. On $S_{k_{j+1}}$ we have $w_{k_j} > 2^{-j-1} k$. So @eq:edg-level-measure gives $y_{j+1} \le C \Lambda^2 \, 4^j \, y_j^{1 + 4/n}$. By @lem:edg-fast-convergence $y_j \to 0$, if $y_0 \le c \Lambda^{-n/2}$ with a small $c$ that depends only on $n$ and $a_0$. This also gives $C_1 \Lambda |S_{k_j}|^{2/n} \le \frac12$ for all $j$. Now $y_0 = |S_k| \le k^{-2} \lVert u \rVert^2$, so $k = c^{-1/2} \Lambda^{n/4} \lVert u \rVert$ is large enough, and $u \le 2k$. The same holds for $-u$. For the last claim use @thm:edg-boundary with $f = Vu$ and $g = 0$.
:::

::: example ex:edg-corner (An eigenfunction at a corner that points inward)
Let $U$ be the unit disc without one closed quadrant. Near the center the first eigenfunction behaves like $r^{2/3} \sin \frac{2\theta}{3}$, the corner function of @prop:edq-corner. It is Hölder continuous on $\bar U$ with the exponent $\frac23$, and it is not Lipschitz. This is why we cannot ask for more in @prop:edg-eigenfunctions, even for $A = I$.
:::

::: check chk:edg-boundary
1. Find a $\theta$ in @eq:edg-density for a square and for a disc in the plane.
2. Let $U$ be a ball in $\mathbb{R}^3$ without its center. Where does @eq:edg-density fail? What happens there?
3. Where does the proof of @lem:edg-boundary-levels use $k_0 \ge g$?
4. How do both sides of @eq:edg-eigenfunctions change if we pass from $u(x)$ to $u(2x)$?
:::
