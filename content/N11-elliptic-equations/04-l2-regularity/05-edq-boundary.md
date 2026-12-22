---
title: At the boundary
---

## A flat boundary

If the boundary is the plane $\{ y_n = 0 \}$, a shift along the plane keeps the boundary value. So the difference quotients in the directions $1, \dots, n - 1$ are still allowed. One second derivative is missing then, and the equation itself gives it.

For $R > 0$ let $B_R^+ = \{ y \in \mathbb{R}^n : |y| < R, \ y_n > 0 \}$. We say that $w \in H^1(B_R^+)$ is *zero on the flat side* if $\zeta w \in H_0^1(B_R^+)$ for all $\zeta \in C_c^\infty(B_R)$.

::: lemma lem:edq-half-ball (Regularity at a flat boundary)
Let $k \ge 0$ be an integer and $0 < r < R$. Let $\tilde A$ satisfy @eq:ewk-elliptic on $B_R^+$, and let it be Lipschitz for $k = 0$, and of class $C^{k+1}$ on the closure of $B_R^+$ for $k \ge 1$. Let $g \in H^k(B_R^+)$, and let $w \in H^1(B_R^+)$ be zero on the flat side and a weak solution of $-\operatorname{div}(\tilde A \nabla w) = g$ in $B_R^+$. Then $w \in H^{k+2}(B_r^+)$ and
$$ \lVert w \rVert_{H^{k+2}(B_r^+)} \le C \big( \lVert g \rVert_{H^k(B_R^+)} + \lVert w \rVert_{H^1(B_R^+)} \big) , $$
where $C$ does not depend on $w$ and $g$.
:::

::: proof
*The case $k = 0$, along the boundary.* Let $l < n$, and let $\zeta \in C_c^\infty(B_R)$ with $\zeta = 1$ on $B_r$. For small $|h|$ the function $v = -D_l^{-h}(\zeta^2 D_l^h w)$ is a sum of functions $\eta w$ and of their shifts along the plane, with $\eta \in C_c^\infty(B_R)$. So $v \in H_0^1(B_R^+)$. The proof of @thm:edq-interior works word for word, with $B_R^+$ in place of $W$: in @eq:edq-easy the segments parallel to the plane stay in the half-ball. So $\partial_l \nabla w \in L^2(B_r^+)$ with the bound of the lemma.

*The last derivative.* All second derivatives except $\partial_{nn} w$ contain an index $l < n$. By @thm:edq-interior, @eq:edq-pointwise holds almost everywhere in $B_R^+$, and we solve it for $\partial_{nn} w$:
$$ \partial_{nn} w = -\frac{1}{\tilde a_{nn}} \Big( g + \sum_{(i,j) \ne (n,n)} \tilde a_{ij} \, \partial_{ij} w + \sum_{i,j} (\partial_i \tilde a_{ij}) \, \partial_j w \Big) . $$ {#eq:edq-last}
Ellipticity with $\xi = e_n$ gives $\tilde a_{nn} \ge a_0$. So $\partial_{nn} w \in L^2(B_r^+)$ with the same bound.

*Induction.* Let $k \ge 1$, and let the lemma be true for $k - 1$ and all radii. Let $r < s < R$. Then $w \in H^{k+1}(B_s^+)$. For $l < n$ the function $w_l = \partial_l w$ is zero on the flat side. Indeed, for $\zeta \in C_c^\infty(B_s)$ the functions $\zeta D_l^h w$ are in $H_0^1(B_s^+)$ and bounded there, and they converge to $\zeta w_l$ in $L^2$. A subsequence converges weakly in $H_0^1(B_s^+)$, and its limit is $\zeta w_l$. As in @eq:edq-differentiated, $w_l$ is a weak solution of $-\operatorname{div}(\tilde A \nabla w_l) = g_l$ with $g_l \in H^{k-1}(B_s^+)$. So $w_l \in H^{k+1}(B_r^+)$.

Hence all derivatives of $w$ of order $k + 2$ are in $L^2(B_r^+)$ if at least one of the directions is not $n$. Apply $\partial_n^k$ to @eq:edq-last. The right side contains only $\partial_n^k g$, such derivatives, and derivatives of order at most $k + 1$. So $\partial_n^{k+2} w \in L^2(B_r^+)$. All steps come with bounds.
:::

## A curved boundary

Let $n \ge 2$; for $n = 1$ the equation itself gives $u''$. We say that $\partial U$ is *of class $C^m$*, $m \ge 1$, if the functions $\psi$ in @def:esb-lipschitz-domain can be chosen of class $C^m$. For such a chart the map
$$ \Phi(y) = \big( y', \, y_n + \psi(y') \big) , \qquad \Phi^{-1}(x) = \big( x', \, x_n - \psi(x') \big) $$ {#eq:edq-flatten}
is of class $C^m$ with its inverse, and it takes the half-space $\{ y_n > 0 \}$ to the set above the graph (@fig:edq-flatten). We say that $\Phi$ *flattens the boundary*. The determinant of $D\Phi$ is $1$.

::: figure fig:edq-flatten {fig=n11-edq-flatten width=0.95}
Flattening the boundary. (a) The domain lies above the graph of $\psi$. The curves are the images of the straight grid. (b) The half-ball in the coordinates $y$, with its flat side on the axis. Difference quotients along the axis are allowed.
:::

What happens to the equation? Let $u$ be a weak solution of $-\operatorname{div}(A \nabla u) = g$ near the boundary point, and let $w = u \circ \Phi$. By @prop:esb-change $\nabla w = D\Phi^T (\nabla u \circ \Phi)$. The same holds for a test function $v$ and $\tilde v = v \circ \Phi$. So
$$ \int A \nabla u \cdot \nabla v \, dx = \int \tilde A \nabla w \cdot \nabla \tilde v \, dy , \qquad \tilde A = D\Phi^{-1} \, (A \circ \Phi) \, D\Phi^{-T} . $$ {#eq:edq-transformed}
Thus $w$ solves an equation of the same kind with the right side $g \circ \Phi$. The new matrix is elliptic: $\tilde A \xi \cdot \xi \ge a_0 |D\Phi^{-T} \xi|^2 \ge c |\xi|^2$ with $c > 0$, because $D\Phi$ is bounded. It is bounded, because $D\Phi^{-1}$ is bounded too. Even for the Laplace operator $\tilde A$ is not constant. This is one reason to work with variable coefficients from the start.

::: theorem thm:edq-boundary (Regularity up to the boundary)
Let $U \subset \mathbb{R}^n$ be bounded with a boundary of class $C^2$. Let $L$ be uniformly elliptic with bounded coefficients, let $A$ be Lipschitz on $U$, and let $f \in L^2(U)$. If $u \in H_0^1(U)$ is a weak solution of $Lu = f$, then $u \in H^2(U)$ and
$$ \lVert u \rVert_{H^2(U)} \le C \big( \lVert f \rVert + \lVert u \rVert \big) , $$ {#eq:edq-global}
where $C$ depends only on $U$ and the coefficients of $L$. If $u = 0$ is the only weak solution of $Lu = 0$ in $H_0^1(U)$, then $\lVert u \rVert_{H^2(U)} \le C \lVert f \rVert$.
:::

::: proof
Put $g = f - b \cdot \nabla u - cu \in L^2(U)$. Let $x_0 \in \partial U$, and take a chart at $x_0$ with its map $\Phi$. After a translation $\Phi(0) = x_0$. Choose $R > 0$ such that $\Phi$ maps the closure of $B_R^+$ into the ball of the chart. The entries of $D\Phi$ are of class $C^1$, so $\tilde A$ is Lipschitz on $B_R^+$.

The function $w = u \circ \Phi$ is zero on the flat side: let $u_j \in C_c^\infty(U)$ converge to $u$ in $H^1(U)$. Then $\zeta \, (u_j \circ \Phi)$ has compact support in $B_R^+$, so it is in $H_0^1(B_R^+)$ by @prop:esb-local-approximation, and it converges to $\zeta w$. Now @lem:edq-half-ball with $k = 0$ gives $w \in H^2(B_{R/2}^+)$. Since $\Phi^{-1}$ is of class $C^2$, the chain rule gives $u = w \circ \Phi^{-1} \in H^2(\Phi(B_{R/2}^+))$.

The sets $\Phi(B_{R/2})$ are open and cover the compact set $\partial U$. Finitely many of them, together with one set $V \Subset U$, cover $\bar U$. On $V$ use @thm:edq-interior. So all second derivatives are in $L^2(U)$, with $\lVert u \rVert_{H^2(U)} \le C (\lVert g \rVert + \lVert u \rVert_{H^1(U)})$. By @lem:ewk-energy, $\frac{a_0}{2} \lVert \nabla u \rVert^2 \le \int_U f u \, dx + C \lVert u \rVert^2$, and @eq:edq-global follows. If the solution is unique, use part 4 of @thm:ewk-fredholm for $\lVert u \rVert$.
:::

This is **boundary regularity**. For smoother data the lemma gives more.

::: corollary cor:edq-smooth (Smooth up to the boundary)
Let $k \ge 0$. Let $\partial U$ be of class $C^{k+2}$, let $a_{ij}$, $b_i$, $c$ be of class $C^{k+1}$ on $\bar U$, and let $f \in H^k(U)$. If $u \in H_0^1(U)$ is a weak solution of $Lu = f$, then $u \in H^{k+2}(U)$, and $\lVert u \rVert_{H^{k+2}(U)} \le C ( \lVert f \rVert_{H^k(U)} + \lVert u \rVert )$. If $\partial U$, the coefficients and $f$ are of class $C^\infty$ up to the boundary, then so is $u$.
:::

::: proof
Induction on $k$. The case $k = 0$ is @thm:edq-boundary. Let $k \ge 1$, and let the statement be true for $k - 1$. Then $u \in H^{k+1}(U)$, so $g = f - b \cdot \nabla u - cu \in H^k(U)$. The map $\Phi$ is of class $C^{k+2}$, so $\tilde A$ is of class $C^{k+1}$, and $g \circ \Phi \in H^k$. Use @lem:edq-half-ball at the boundary and @thm:edq-interior-smooth inside. The proof of that theorem uses @eq:edq-interior in each step, so it gives a bound too. The last sentence follows from @thm:esm-embedding.
:::

::: check chk:edq-boundary
1. Why can we not use the difference quotient in the direction $n$ in the half-ball?
2. Compute $\tilde A$ for $A = I$ in the plane with $\psi(y_1) = \frac12 y_1^2$. Is it the unit matrix at $y = 0$?
3. The theorem asks for $\partial U$ of class $C^2$. Where is this used, and would $\psi$ with a Lipschitz gradient be enough?
4. Let $U$ be a disc and $f \in L^2(U)$. For which $\gamma$ is $u \in C^{0,\gamma}(\bar U)$ certain?
:::
