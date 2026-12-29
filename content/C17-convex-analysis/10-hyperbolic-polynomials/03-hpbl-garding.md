---
title: Gårding's theorem
---

In @sec:hpbl-opening the points where all eigenvalues are positive formed a convex region, the inner oval. This section proves that this always happens. The first tool is a fact about the roots of polynomials: they move continuously with the coefficients.

::: lemma lem:hpbl-roots (Roots depend continuously on coefficients) {lean="none: Mathlib has no statement on the continuity of root lists"}
Let $g_k$ and $g$ be monic complex polynomials of degree $m \ge 1$, and assume that each coefficient of $g_k$ tends to the matching coefficient of $g$ as $k \to \infty$. List the roots of $g_k$ as $z_k = (z_{k,1}, \dots, z_{k,m})$, with multiplicity, in any order.

1. Every subsequence of $(z_k)$ has a further subsequence that converges to a vector whose entries are the roots of $g$, with multiplicity.
2. If all roots of all $g_k$ lie in a closed set $F \subseteq \mathbb{C}$, then all roots of $g$ lie in $F$.
3. If all roots of all $g_k$ are real and $z_k$ lists them in decreasing order, then $z_k$ tends to the list of the roots of $g$ in decreasing order.
:::

::: proof
Let $h(t) = t^m + c_{m-1} t^{m-1} + \dots + c_0$ and $M = \max_i \lvert c_i \rvert$. If $\lvert z \rvert > 1 + M$, then
$$ \Big\lvert \sum_{i<m} c_i z^i \Big\rvert \le M \sum_{i<m} \lvert z \rvert^i = M \frac{\lvert z \rvert^m - 1}{\lvert z \rvert - 1} < \lvert z \rvert^m , $$
so $h(z) \ne 0$. The coefficients of the $g_k$ converge, so they are bounded, and all roots of all $g_k$ lie in one disc.

(1) By Bolzano and Weierstrass (@thm:bolzano-weierstrass-rn), in $\mathbb{C}^m = \mathbb{R}^{2m}$, a subsequence of any subsequence converges to some $w \in \mathbb{C}^m$. Along it, $g_k(t) = \prod_j (t - z_{k,j})$ for each $t$, and the right side tends to $\prod_j (t - w_j)$. So $g(t) = \prod_j (t - w_j)$, and by unique factorization the roots of $g$, with multiplicity, are the $w_j$.

(2) Each root of $g$ is some $w_j$, a limit of points of $F$.

(3) Let $r$ be the list of the roots of $g$ in decreasing order. By (1), every subsequence of $(z_k)$ has a further subsequence with a limit $w$. Each $z_k$ is decreasing, so $w$ is decreasing, and $w$ lists the roots of $g$; so $w = r$. If $z_k$ did not tend to $r$, some subsequence would stay at distance at least $\varepsilon > 0$ from $r$, and this is impossible.
:::

For a polynomial $p$, hyperbolic in the direction $e$, apply part 3 to $g_k(t) = (-1)^m p(x_k - t e) / p(e)$ for a sequence $x_k \to x$. Its coefficients are polynomials in $x_k$. So *each eigenvalue $\lambda_j$ is a continuous function on $\mathbb{R}^n$.*

::: definition def:hpbl-cone (Hyperbolicity cone) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Its **hyperbolicity cone** is
$$ \Lambda_+(p, e) = \{ x \in \mathbb{R}^n : \lambda_m(x) \ge 0 \} , $$
the set of points whose eigenvalues are all $\ge 0$. We also write $\Lambda_{++}(p, e) = \{ x : \lambda_m(x) > 0 \}$. When $p$ and $e$ are clear we write $\Lambda_+$ and $\Lambda_{++}$.
:::

By @lem:hpbl-scaling, $s x \in \Lambda_+$ when $x \in \Lambda_+$ and $s \ge 0$, so $\Lambda_+$ is a cone, and $e \in \Lambda_{++}$. By continuity of $\lambda_m$, $\Lambda_+$ is closed and $\Lambda_{++}$ is open. For the three families of @sec:hpbl-definition:

- for $x_1 \cdots x_n$ and $\mathbf{1}$, $\Lambda_+ = \mathbb{R}^n_+$ and $\Lambda_{++}$ is the set of $x$ with all $x_i > 0$;
- for the Lorentz form, $\Lambda_+$ is the Lorentz cone of the $(x, t)$ with $t \ge \lVert x \rVert$;
- for $\det$ on $\mathbb{S}^d$ and $I$, $\Lambda_+ = \mathbb{S}^d_+$ and $\Lambda_{++}$ is the set of positive definite matrices.

These are the three cones of the conic programs of Chapter 8. The next theorem says that every hyperbolicity cone is convex.

The proof has four steps. First, $\Lambda_{++}$ is the connected piece of $\{ p \ne 0 \}$ that contains $e$. Second, push the roots of $t \mapsto p(x - t a)$ off the real line, into the upper half-plane, and see that they cannot cross it. Third, star shape about every point of $\Lambda_{++}$ gives convexity. Fourth, convexity gives concavity of $\lambda_m$.

::: theorem thm:hpbl-garding (Gårding) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$, and let $U = \{ x \in \mathbb{R}^n : p(x) \ne 0 \}$.

1. $\Lambda_{++}(p, e)$ is the connected component of $U$ that contains $e$.
2. For each $a \in \Lambda_{++}(p, e)$, $p$ is hyperbolic in the direction $a$, $\Lambda_{++}(p, a) = \Lambda_{++}(p, e)$ and $\Lambda_+(p, a) = \Lambda_+(p, e)$.
3. $\Lambda_+$ and $\Lambda_{++}$ are convex cones, $\Lambda_+$ is the closure of $\Lambda_{++}$, and $\Lambda_{++}$ is the interior of $\Lambda_+$.
4. The function $\lambda_m$ is concave and $\lambda_m(s x) = s \lambda_m(x)$ for $s \ge 0$. The function $\lambda_1$ is convex.
:::

::: proof
*Step 1.* Let $C$ be the component of $U$ that contains $e$ (@def:mcon-component). By @eq:hpbl-factor, $p(x) \ne 0$ for $x \in \Lambda_{++}$, so $\Lambda_{++} \subseteq U$. For $x \in \Lambda_{++}$ and $0 \le \tau \le 1$, @lem:hpbl-scaling gives
$$ \lambda_m\big( (1 - \tau) x + \tau e \big) = (1 - \tau) \lambda_m(x) + \tau > 0 . $$ {#eq:hpbl-star}
So the segment $[x, e]$ lies in $\Lambda_{++}$. It is connected and contains $e$, so it lies in $C$ (@thm:mcon-components), and $\Lambda_{++} \subseteq C$. Conversely, $\Lambda_{++}$ is open. It is also closed relative to $U$: if $x_k \in \Lambda_{++}$ and $x_k \to x \in U$, then $\lambda_m(x) \ge 0$ by continuity, and $\lambda_m(x) \ne 0$ because $p(x) \ne 0$. As $U$ is open, $U \setminus \Lambda_{++}$ is open too. So $C$ is the union of the disjoint open sets $C \cap \Lambda_{++}$ and $C \setminus \Lambda_{++}$, and the first contains $e$. As $C$ is connected, $C \setminus \Lambda_{++} = \emptyset$. This proves part 1.

*Step 2.* Let $a \in \Lambda_{++}$. Then $p(a) > 0$ by @eq:hpbl-factor. Fix $x \in \mathbb{R}^n$ and $s > 0$. For $0 \le \tau \le 1$ let $a_\tau = (1 - \tau) e + \tau a$, which lies in $\Lambda_{++}$ by @eq:hpbl-star, so $p(a_\tau) > 0$. Let
$$ g_\tau(t) = p(x + i s e - t a_\tau) , \qquad t \in \mathbb{C} . $$
As in @sec:hpbl-definition, $g_\tau$ has degree $m$ with leading coefficient $(-1)^m p(a_\tau) \ne 0$. It has no real root: for real $t$ the point $y = x - t a_\tau$ is real, and @eq:hpbl-factor at $-i s$ gives
$$ p(y + i s e) = p(e) \prod_{j=1}^m \big( \lambda_j(y) + i s \big) \ne 0 . $$
At $\tau = 0$ the same identity gives $g_0(t) = p(e) \prod_j (\lambda_j(x) + i s - t)$, so all roots of $g_0$ lie in the upper half-plane $\operatorname{Im} t > 0$ (@fig:hpbl-garding).

Let $N(\tau)$ be the number of roots of $g_\tau$, with multiplicity, in the lower half-plane. We show that $N$ is constant near each $\tau$. If not, there are $\tau_k \to \tau$ with $N(\tau_k) \ne N(\tau)$, and we may assume $N(\tau_k) = N'$ for all $k$. The coefficients of $g_\tau$ depend continuously on $\tau$. Apply @lem:hpbl-roots to $g_{\tau_k}$ divided by its leading coefficient, with the $N'$ roots in the lower half-plane listed first. In the limit, $N'$ roots of $g_\tau$ lie in $\operatorname{Im} t \le 0$ and the others in $\operatorname{Im} t \ge 0$. No root of $g_\tau$ is real, so $N(\tau) = N'$, a contradiction. So each set $\{ \tau : N(\tau) = j \}$ is open in $[0, 1]$. These sets are disjoint and cover the connected set $[0, 1]$, so $N$ is constant, and $N(1) = N(0) = 0$.

So all roots of $t \mapsto p(x + i s e - t a)$ lie in $\operatorname{Im} t \ge 0$, for each $s > 0$. Let $s \to 0$. After division by the leading coefficient $(-1)^m p(a)$, the coefficients converge to those of $t \mapsto p(x - t a)$. By @lem:hpbl-roots, part 2, the roots of $p(x - t a)$ lie in $\operatorname{Im} t \ge 0$. But this polynomial has real coefficients, so the complex conjugate of a root is a root. Hence all its roots are real, and $p$ is hyperbolic in the direction $a$.

By part 1 for the direction $a$, $\Lambda_{++}(p, a)$ is the component of $U$ that contains $a$. Since $a \in C$, it is $C$ (@thm:mcon-components). So $\Lambda_{++}(p, a) = \Lambda_{++}(p, e)$.

*Step 3.* Let $x, y \in \Lambda_{++}$. By step 2, $\Lambda_{++} = \Lambda_{++}(p, y)$, and by @eq:hpbl-star for the direction $y$, the segment $[x, y]$ lies in it. So $\Lambda_{++}$ is convex, and it is a cone by @lem:hpbl-scaling. Next, $\Lambda_+$ is closed and contains $\Lambda_{++}$. For $x \in \Lambda_+$ and $\varepsilon > 0$, $\lambda_m(x + \varepsilon e) = \lambda_m(x) + \varepsilon > 0$, and $x + \varepsilon e \to x$. So $\Lambda_+$ is the closure of $\Lambda_{++}$. It is convex: if $x_k \to x$ and $y_k \to y$ in $\Lambda_{++}$, then $(1 - \tau) x_k + \tau y_k \to (1 - \tau) x + \tau y$. The open set $\Lambda_{++}$ lies in the interior of $\Lambda_+$. If $x$ is an interior point of $\Lambda_+$, then $x - \varepsilon e \in \Lambda_+$ for a small $\varepsilon > 0$, so $\lambda_m(x) \ge \varepsilon > 0$. This proves part 3. Now $\Lambda_+(p, a)$ is the closure of $\Lambda_{++}(p, a) = \Lambda_{++}(p, e)$, which is $\Lambda_+(p, e)$; this ends part 2.

*Step 4.* By @lem:hpbl-scaling, $\lambda_m(x - t e) = \lambda_m(x) - t$, so $\lambda_m(x) = \max \{ t : x - t e \in \Lambda_+ \}$. For $x, y \in \mathbb{R}^n$ the points $x - \lambda_m(x) e$ and $y - \lambda_m(y) e$ lie in the convex cone $\Lambda_+$, so their sum does too, and $\lambda_m(x + y) \ge \lambda_m(x) + \lambda_m(y)$. With $\lambda_m(s x) = s \lambda_m(x)$ for $s \ge 0$,
$$ \lambda_m\big( (1 - \tau) x + \tau y \big) \ge (1 - \tau) \lambda_m(x) + \tau \lambda_m(y) . $$
Finally $\lambda_1(x) = -\lambda_m(-x)$ by @lem:hpbl-scaling with $s = -1$, so $\lambda_1$ is convex.
:::

::: figure fig:hpbl-garding {fig=c17-hpbl-garding width=0.9}
Step 2 of the proof. The roots of $g_\tau(t) = p(x + i s e - t a_\tau)$ start at $\lambda_j(x) + i s$ when $\tau = 0$. As $\tau$ grows they move, but they never meet the real axis, so they stay in the upper half-plane. At $s = 0$ they come down to the real axis.
:::

So in @sec:hpbl-opening the inner region is convex for a reason: it is $\Lambda_{++}$ of $P = \det(z I + x A + y B)$, cut by the plane $z = 1$. The region inside the outer oval is a union of pieces of $\{ P \ne 0 \}$ and is not a hyperbolicity cone.

::: remark rem:hpbl-lines (Lines in the cone)
We have $x \in \Lambda_+ \cap (-\Lambda_+)$ exactly when $\lambda_m(x) \ge 0$ and $\lambda_m(-x) = -\lambda_1(x) \ge 0$, that is, when $\lambda(x) = 0$. A closed convex cone $K$ contains a line $\{ x + s v : s \in \mathbb{R} \}$ with $v \ne 0$ exactly when $K \cap (-K) \ne \{0\}$: the points $(x \pm s v)/s$ lie in $K$ and tend to $\pm v$. For $p = x_1^2 - x_2^2 = (x_1 - x_2)(x_1 + x_2)$ on $\mathbb{R}^3$ and $e = (1, 0, 0)$, the cone $\{ x_1 \ge \lvert x_2 \rvert \}$ contains the $x_3$-axis. @exr:hpbl-lineality shows that the $v$ with $\lambda(v) = 0$ are the $v$ with $p(x + v) = p(x)$ for all $x$, and that they form a subspace [@garding1959, Theorem 3].
:::

::: check chk:hpbl-garding
(a) Is $(1, 1, -\frac15)$ in $\Lambda_{++}(e_2, \mathbf{1})$ on $\mathbb{R}^3$? (b) Is the point $(x, t) = (1, 1, 1)$ in the Lorentz cone? Use its eigenvalues. (c) Show that $-e \notin \Lambda_+$.
:::
