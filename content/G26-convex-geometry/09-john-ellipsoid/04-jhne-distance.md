---
title: Distances
---

## A body between two balls

John's theorem says that a body in the position $\mathcal{E}_K = B$ is not much larger than $B$.

::: theorem thm:jhne-bounds (A body between two balls) {lean="none: Mathlib has no John ellipsoid"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with $\mathcal{E}_K = B$. Then $K \subseteq nB$. If $K = -K$, then $K \subseteq \sqrt{n} B$. Both bounds are reached: by the regular simplex around $B$ and by the cube $[-1, 1]^n$.
:::

::: proof
By @thm:jhne-john there are contact points $u_i$ with weights $c_i$ that form a decomposition, and by @lem:jhne-contact each $x \in K$ has $\langle x, u_i \rangle \le 1$. Let $x \in K$ and $r = |x|$, so that $-r \le \langle x, u_i \rangle \le 1$. Then, with $\sum_i c_i = n$, $\sum_i c_i u_i = 0$ and $\sum_i c_i \langle x, u_i \rangle^2 = r^2$,
$$ 0 \le \sum_i c_i (1 - \langle x, u_i \rangle)(r + \langle x, u_i \rangle) = rn + (1 - r) \Big\langle x, \sum_i c_i u_i \Big\rangle - r^2 = rn - r^2 . $$
So $r \le n$. If $K = -K$, then $-x \in K$ too, so $|\langle x, u_i \rangle| \le 1$, and $r^2 = \sum_i c_i \langle x, u_i \rangle^2 \le \sum_i c_i = n$.

The regular simplex $P$ of Section 9.3 has $\mathcal{E}_P = B$ and the vertices $-nu_j$ at the distance $n$ from $0$. The cube has $\mathcal{E}_K = B$ and the corner $(1, \dots, 1)$ at the distance $\sqrt{n}$.
:::

By @eq:jhne-affine the theorem holds for each convex body $K$ with interior points in an affine form: if $\mathcal{E}_K = AB + b$, then $K \subseteq b + nAB$, and $K \subseteq \sqrt{n} \mathcal{E}_K$ if $K = -K$. @fig:jhne-nested shows the square, where the second bound is reached.

::: figure fig:jhne-nested {fig=g26-jhne-nested width=0.6}
The square $K = [-1, 1]^2$ between its John ellipse $B$ and the disc $\sqrt{2} B$. The inner circle touches the four sides, and the outer circle passes through the four corners.
:::

## The Banach-Mazur distance

A norm on $\mathbb{R}^n$ has as its unit ball a convex body $K = -K$ with interior points, and each such body is the unit ball of the norm $\|x\|_K = \min\{ t \ge 0 : x \in tK \}$. Two norms are isometric when a linear map carries one unit ball onto the other. The next number measures how far two norms are from isometric.

::: definition def:jhne-banach-mazur (Banach-Mazur distance) {lean="none: Mathlib has no Banach-Mazur distance"}
Let $K = -K$ and $L = -L$ be convex bodies in $\mathbb{R}^n$ with interior points. Their **Banach-Mazur distance** is
$$ d(K, L) = \inf \{ \lambda \ge 1 : L \subseteq TK \subseteq \lambda L \text{ for an invertible linear map } T \} . $$
:::

The set of such $\lambda$ is not empty. Let $rB \subseteq K \subseteq RB$ and $sB \subseteq L \subseteq SB$ with $r, s > 0$. Then $T = (S/r) I$ gives $L \subseteq SB \subseteq TK \subseteq (SR/r) B \subseteq (SR/(rs)) L$.

::: proposition prop:jhne-banach-mazur (Rules for the distance) {lean="none: Mathlib has no Banach-Mazur distance"}
Let $K$, $L$ and $M$ be as in @def:jhne-banach-mazur.

1. The infimum is attained by some map $T$.
2. $d(K, L) = d(L, K)$ and $d(K, M) \le d(K, L) \, d(L, M)$.
3. $d(K, L) = 1$ if and only if $L = TK$ for an invertible linear map $T$.
4. $d(K, B) \le \sqrt{n}$ and $d(K, L) \le n$.
:::

::: proof
Part 1. Let $(\lambda_k)$ be a decreasing sequence with the limit $d = d(K, L)$, and let $L \subseteq T_k K \subseteq \lambda_k L$, with $r, R, s, S$ as above. Then $T_k(rB) \subseteq \lambda_k L \subseteq \lambda_1 SB$ gives $|T_k x| \le (\lambda_1 S/r)|x|$, and $T_k^{-1}(sB) \subseteq K \subseteq RB$ gives $|T_k^{-1} x| \le (R/s)|x|$. So the entries of $T_k$ and of $T_k^{-1}$ are bounded, and by @thm:bolzano-weierstrass-rn a subsequence has $T_k \to T$ and $T_k^{-1} \to T'$. Then $TT' = I$, so $T$ is invertible with $T^{-1} = T'$. For $x \in K$, $T_k x / \lambda_k \in L$ and $L$ is closed, so $Tx/d \in L$. For $y \in L$, $T_k^{-1} y \in K$ and $K$ is closed, so $T^{-1} y \in K$. Hence $L \subseteq TK \subseteq dL$.

Part 2. If $L \subseteq TK \subseteq \lambda L$, then $K \subseteq \lambda T^{-1} L \subseteq \lambda K$, so $d(L, K) \le d(K, L)$, and by symmetry equality holds. If also $M \subseteq T'L \subseteq \mu M$, then $M \subseteq T'L \subseteq T'TK \subseteq \lambda T'L \subseteq \lambda \mu M$.

Part 3. By part 1, $d = 1$ gives $L \subseteq TK \subseteq L$, so $L = TK$. The converse is clear.

Part 4. Since $K = -K$, $\mathcal{E}_K = AB$ with center $0$. By @eq:jhne-affine the body $A^{-1}K$ has the John ellipsoid $B$, so $B \subseteq A^{-1}K \subseteq \sqrt{n} B$ by @thm:jhne-bounds. This gives $d(K, B) \le \sqrt{n}$, and part 2 gives $d(K, L) \le d(K, B) \, d(B, L) \le n$.
:::

Parts 2 and 3 say that $\log d$ is a distance between the classes of isometric norms. For example, the unit balls $K = [-1, 1]^2$ of $\|x\|_\infty$ and $L = \{ |x_1| + |x_2| \le 1 \}$ of $\|x\|_1$ in the plane have $d(K, L) = 1$. Indeed, the map $T(x_1, x_2) = (x_1 + x_2, x_1 - x_2)$ carries the corners $(\pm 1, 0)$, $(0, \pm 1)$ of $L$ to the corners of $K$, so $TL = K$. The distance of each of them to the Euclidean norm is at most $\sqrt{n}$ by part 4, and in the plane it equals $\sqrt{2}$ (@exr:jhne-square-disc).

::: check chk:jhne-distance

1. Let $K = [-1, 1] \times [-2, 2]$. Find $\mathcal{E}_K$ and the least $\lambda$ with $K \subseteq \lambda \mathcal{E}_K$.
2. Let $K$ be the regular hexagon around $B$. How far are its corners from $0$? Compare with @thm:jhne-bounds.
3. What is $d(K, TK)$ for an invertible linear map $T$?
:::
