---
title: Recession cones and closed sums
---

The opening example fails because the convex set $(X - c) - Y$ is not closed. This section tests whether $A - B$ and the image of a cone are closed, with the directions in which a convex set goes to infinity.

## The recession cone

In $\mathbb{R}^2$ the region $C_1 = \{ (s, t) : t \ge s^2 \}$ above a parabola contains each upward ray $c + \lambda (0, 1)$, $\lambda \ge 0$, from a point $c \in C_1$. No other direction works, since $t \ge s^2$ fails far out on any other ray.

::: proposition prop:csep-recession (The recession cone) {lean="none: Mathlib has no recession cone"}
Let $C$ be a nonempty closed convex subset of a locally convex space $X$, and for $c \in C$ let
$$ C_\infty = \bigcap_{t > 0} t (C - c) . $$
Then $C_\infty$ is the set of the $d \in X$ with $c + s d \in C$ for each $s \ge 0$. It does not depend on $c$, and it is a closed convex cone.
:::

::: proof
The point $d$ lies in $t (C - c)$ exactly when $c + d / t \in C$, which gives the first claim. Each set $t (C - c)$ is closed and convex, so their intersection is closed and convex. If $d \in C_\infty$ and $\mu > 0$, then $c + s \mu d \in C$ for each $s \ge 0$, so $\mu d \in C_\infty$.

Let $d$ have $c + s d \in C$ for each $s \ge 0$, let $c' \in C$ and $s > 0$. For $0 < \lambda < 1$ the point
$$ (1 - \lambda) c' + \lambda \Bigl( c + \frac{s}{\lambda} d \Bigr) = c' + s d + \lambda (c - c') $$
lies in $C$, by convexity. As $\lambda \to 0$ it tends to $c' + s d$, and $C$ is closed, so $c' + s d \in C$. So the set does not change when $c'$ replaces $c$.
:::

The cone $C_\infty$ is the **recession cone** of $C$. It is the set of the $d$ with $C + d \subseteq C$. If $d \in C_\infty$, then $c' + d \in C$ for each $c' \in C$, since $C_\infty$ does not depend on $c$. If $C + d \subseteq C$, then $c + n d \in C$ for each $n$, and convexity gives $c + s d \in C$ for $0 \le s \le n$. @fig:csep-recession shows two examples in the plane.

::: figure fig:csep-recession {fig=c17-csep-recession width=0.95}
Left: the region $C_1$ above the parabola $t = s^2$, with the upward ray from a point $c$. Right: the region $C_2$ above the branch $s t = 1$ of a hyperbola in the positive quadrant, and the quadrant of its recession directions at a point $c$.
:::

1. For $C_1$, let $d = (d_1, d_2)$ and $c = 0$. The condition $s d_2 \ge s^2 d_1^2$ for each $s \ge 0$ holds exactly when $d_1 = 0$ and $d_2 \ge 0$. So $(C_1)_\infty$ is the upward half-line.
2. Let $C_2 = \{ (s, t) : s > 0 , \ t > 0 , \ s t \ge 1 \}$, a closed set, and $c = (1, 1)$. If $d_1 < 0$, the first coordinate of $c + s d$ becomes negative, and in the same way for $d_2$. If $d_1, d_2 \ge 0$, then $(1 + s d_1)(1 + s d_2) \ge 1$. So $(C_2)_\infty$ is the closed positive quadrant.
3. For a closed affine subspace $M + x_0$, the recession cone is the subspace $M$.

::: proposition prop:csep-recession-rn (Bounded sets in finite dimension) {lean="none: Mathlib has no recession cone"}
Let $C$ be a nonempty closed convex subset of $\mathbb{R}^n$. Then $C$ is bounded exactly when $C_\infty = \{ 0 \}$.
:::

::: proof
If $C$ is bounded and $d \ne 0$, the points $c + s d$ leave each ball, so $d \notin C_\infty$. Conversely let $C$ be unbounded, and fix $c \in C$. Choose $x_k \in C$ with $\lVert x_k - c \rVert = t_k \to \infty$, and let $d_k = (x_k - c) / t_k$. These unit vectors have a convergent subsequence, by @thm:heine-borel, with a limit $d$ of norm $1$. For $s > 0$ and $t_k \ge s$, the point $c + s d_k$ lies on the segment from $c$ to $x_k$, so in $C$. Its limit $c + s d$ lies in $C$, and $d \in C_\infty$.
:::

The proposition fails in $\ell^2$. The set $C = \{ x \in \ell^2 : \lvert x_n \rvert \le n \text{ for each } n \}$ is closed, convex and unbounded, since $n e_n \in C$. But $C_\infty = \{ 0 \}$: if $s \lvert d_n \rvert \le n$ for each $s \ge 0$, then $d_n = 0$. In the proof, the unit vectors $d_k = e_k$ have no convergent subsequence.

## Closed differences

In a normed space, a set $A$ is locally compact (@def:tcpt-locally-compact) when each $a \in A$ has an $r > 0$ such that $A \cap \overline{B}(a, r)$ is compact. A closed convex subset of $\mathbb{R}^n$ is locally compact, and a closed subspace of infinite dimension is not, by @cor:nsp-compact-ball.

::: theorem thm:csep-dieudonne (Dieudonné's theorem) {lean="none: Mathlib has no recession cone"}
Let $A$ and $B$ be nonempty closed convex subsets of a normed space $X$. Let $A$ be locally compact, and let $A_\infty \cap B_\infty = \{ 0 \}$. Then $A - B$ is closed.
:::

::: proof
Step 1: each bounded closed subset of $A$ is compact. Fix $a \in A$ and $r > 0$ with $A \cap \overline{B}(a, r)$ compact, and let $R > r$. The map $\psi(x) = a + \frac{r}{R} (x - a)$ maps $A \cap \overline{B}(a, R)$ into $A \cap \overline{B}(a, r)$, by convexity. Its inverse $\varphi(z) = a + \frac{R}{r} (z - a)$ is continuous, and $A \cap \overline{B}(a, R) = \varphi(S)$ with $S = \{ z \in A \cap \overline{B}(a, r) : \varphi(z) \in A \}$. The set $S$ is closed in a compact set, so $\varphi(S)$ is compact. Each bounded closed subset of $A$ is a closed subset of some $A \cap \overline{B}(a, R)$.

Step 2. Let $a_n \in A$ and $b_n \in B$ with $z_n = a_n - b_n \to z$. If $(a_n)$ has a bounded subsequence, step 1 gives a further subsequence with $a_n \to a \in A$. Then $b_n = a_n - z_n \to a - z$, and $a - z \in B$, since $B$ is closed. So $z = a - (a - z) \in A - B$.

Step 3. Let $\lVert a_n \rVert \to \infty$ instead. Fix $a_0 \in A$ and $b_0 \in B$, let $t_n = \lVert a_n - a_0 \rVert$, and drop the $n$ with $t_n < 1$. The unit vectors $u_n = (a_n - a_0) / t_n$ have $a_0 + u_n \in A \cap \overline{B}(a_0, 1)$, by convexity, and this set is compact. So a subsequence has $u_n \to u$ with $\lVert u \rVert = 1$. For $s > 0$ and $t_n \ge s$ the point $a_0 + s u_n$ lies in $A$, and so does its limit $a_0 + s u$. So $u \in A_\infty$. Next
$$ \frac{b_n - b_0}{t_n} = u_n + \frac{a_0 - b_0 - z_n}{t_n} \to u , $$
since $(z_n)$ is bounded. The points $b_0 + s (b_n - b_0)/t_n$ lie in $B$ for $t_n \ge s$, so $b_0 + s u \in B$, and $u \in B_\infty$. This contradicts $A_\infty \cap B_\infty = \{ 0 \}$, so step 2 covers all cases.
:::

In the opening example, $A = X - c$ and $B = Y$ have $A_\infty = X$ and $B_\infty = Y$, and $X \cap Y = \{ 0 \}$. Only the local compactness of $A$ fails, and the difference $A - B$ is not closed.

When $A - B$ is closed and $A \cap B = \emptyset$, the point $0$ lies outside the closed convex set $A - B$. Then @thm:hahn-separation-strict gives an $f \in X^*$ with $\sup_{A - B} f < 0$, that is, $\sup_A f < \inf_B f$.

## Closed images of cones

::: corollary cor:csep-closed-image (Closed images of cones) {lean="none: Mathlib has no recession cone"}
Let $X$ and $Z$ be normed spaces, let $K \subseteq X$ be a locally compact closed convex cone, and let $T : X \to Z$ be a bounded linear map with $\ker T \cap K = \{ 0 \}$. Then $T(K)$ is closed in $Z$.
:::

::: proof
Give $X \times Z$ the norm $\lVert x \rVert + \lVert z \rVert$. Let $P = K \times \{ 0 \}$, a locally compact closed convex set, and let $G = \{ (x, T x) : x \in X \}$, a closed subspace since $T$ is continuous. Then $P_\infty = P$ and $G_\infty = G$, so $P_\infty \cap G_\infty = \{ (k, 0) : k \in K , \ T k = 0 \} = \{ 0 \}$. By @thm:csep-dieudonne the set $P - G = \{ (k - x, -T x) \}$ is closed. Now $(0, z) \in P - G$ exactly when $z = -T k$ for some $k \in K$. So $-T(K)$ is the preimage of $P - G$ under the continuous map $z \mapsto (0, z)$, and it is closed. Hence $T(K)$ is closed.
:::

For a closed convex cone $K$ in $\mathbb{R}^n$, local compactness is automatic. So $T(K)$ is closed when no nonzero point of $K$ maps to $0$. In @sec:csep-farkas a map with a kernel along a ray of the Lorentz cone of $\mathbb{R}^3$ gives an image that is not closed.

::: check chk:csep-recession
1. Find the recession cone of the disk $\{ x \in \mathbb{R}^2 : \lVert x \rVert \le 1 \}$ and of the strip $\{ (s, t) : 0 \le t \le 1 \}$.
2. Let $A = C_1$ be the region above the parabola, and $B = \{ (s, t) : t \le -1 \}$. Is $A - B$ closed?
3. In $\ell^2$, find the recession cone of $\{ x : x_n \ge -1 \text{ for each } n \}$.
:::
