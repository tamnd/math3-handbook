---
title: Partitions of the cube
---

This section proves that $n$ partitions between the $n$ pairs of opposite faces of the cube $I^n$ have a common point. The tool is Brouwer's fixed point theorem.

## Cubes and balls

For $n \ge 1$ let $I^n = [0, 1]^n$ with the Euclidean metric $d$. For $i = 1, \dots, n$ the sets
$$ A_i = \{ x \in I^n : x_i = 0 \} \quad\text{and}\quad B_i = \{ x \in I^n : x_i = 1 \} $$
are the $i$-th pair of *opposite faces* of $I^n$. Their union over all $i$ is the boundary $\partial I^n$ of the cube in $\mathbb{R}^n$. We write $D^n$ for the closed unit ball of $\mathbb{R}^n$ and $S^{n-1}$ for its boundary sphere, and $e_1, \dots, e_n$ for the standard basis. For $y \in \mathbb{R}^n$ let $\lVert y \rVert_2$ be the Euclidean norm and $\lVert y \rVert_\infty = \max_i \lvert y_i \rvert$.

Brouwer's fixed point theorem is proved for balls and simplices in this book: in G5 by homology (@cor:exc-brouwer) and in Chapter 1 by Sperner's lemma (@cor:pean-brouwer). We move it to the cube.

::: lemma lem:eucd-cube-ball (Cube and ball) {lean="none: Mathlib has no homeomorphism of the cube onto the ball with this boundary property; not yet tied"}
There is a homeomorphism $\varphi \colon I^n \to D^n$ with $\varphi(\partial I^n) = S^{n-1}$. So each continuous map $g \colon I^n \to I^n$ has a fixed point, and there is no retraction of $I^n$ onto $\partial I^n$.
:::

::: proof
The affine map $\alpha(x) = 2x - (1, \dots, 1)$ is a homeomorphism of $I^n$ onto $J = [-1, 1]^n$. It carries $\partial I^n$ onto the set $\{ y \in J : \lVert y \rVert_\infty = 1 \}$. Define $\Psi \colon J \to D^n$ and $\Theta \colon D^n \to J$ by $\Psi(0) = 0$, $\Theta(0) = 0$ and
$$ \Psi(y) = \frac{\lVert y \rVert_\infty}{\lVert y \rVert_2} \, y , \qquad \Theta(z) = \frac{\lVert z \rVert_2}{\lVert z \rVert_\infty} \, z \qquad (y, z \ne 0) . $$
Then $\lVert \Psi(y) \rVert_2 = \lVert y \rVert_\infty \le 1$ and $\lVert \Theta(z) \rVert_\infty = \lVert z \rVert_2 \le 1$, so the maps take values where we claim. They are continuous away from $0$, and at $0$ because of the same two equalities. Each map multiplies a vector by a positive number, so it does not change the quotient $\lVert y \rVert_2 / \lVert y \rVert_\infty$. So $\Theta(\Psi(y)) = y$ and $\Psi(\Theta(z)) = z$. The equality $\lVert \Psi(y) \rVert_2 = \lVert y \rVert_\infty$ shows that $\Psi$ carries the set $\lVert y \rVert_\infty = 1$ onto $S^{n-1}$. Put $\varphi = \Psi \circ \alpha$.

For a map $g \colon I^n \to I^n$, the map $\varphi \circ g \circ \varphi^{-1}$ of $D^n$ has a fixed point $z$ by part 2 of @cor:exc-brouwer. Then $\varphi^{-1}(z)$ is a fixed point of $g$. If $r \colon I^n \to \partial I^n$ were a retraction, then $\varphi \circ r \circ \varphi^{-1}$ would be a retraction of $D^n$ onto $S^{n-1}$, which part 1 of @cor:exc-brouwer excludes.
:::

## The theorem on partitions

Recall from @def:indd-partition what a partition $L$ between $A$ and $B$ in a space $X$ is. It is a set with $X \setminus L = U \cup W$, where $U$ and $W$ are open and disjoint, $A \subseteq U$ and $B \subseteq W$. Such a set is closed.

::: theorem thm:eucd-faces (The theorem on partitions of the cube) {lean="none: (new) Mathlib has no partitions between sets and no Brouwer fixed point theorem"}
Let $n \ge 1$. For $i = 1, \dots, n$ let $L_i$ be a partition between $A_i$ and $B_i$ in $I^n$. Then $L_1 \cap L_2 \cap \dots \cap L_n \ne \varnothing$.
:::

The plan of the proof: on the side $U_i$ of $L_i$ we push each point in the direction $+e_i$, and on the side $W_i$ in the direction $-e_i$, by its distance to $L_i$. The push never leaves the cube, because the segment to the far face must cross $L_i$. A fixed point of the push lies on every $L_i$. We follow Hurewicz and Wallman [@hurewicz1941, Chapter IV, §1].

::: proof
For each $i$ write $I^n \setminus L_i = U_i \cup W_i$ with $U_i$ and $W_i$ open in $I^n$ and disjoint, $A_i \subseteq U_i$ and $B_i \subseteq W_i$.

*Step 1: the sets $L_i$ are not empty.* The cube is convex, so it is connected. If $L_i = \varnothing$, then $I^n = U_i \cup W_i$ is a union of two disjoint open sets, and both are nonempty since they contain $A_i$ and $B_i$. This is impossible.

*Step 2: the map.* Let $d_i(x) = d(x, L_i)$ be the distance from $x$ to $L_i$. It is continuous (@prop:ms-distance-to-set-lipschitz), and $d_i(x) = 0$ exactly when $x \in L_i$, since $L_i$ is closed. The sets $U_i \cup L_i = I^n \setminus W_i$ and $W_i \cup L_i = I^n \setminus U_i$ are closed, they cover $I^n$, and they meet in $L_i$. Define
$$ v_i(x) = d_i(x) \ \text{ for } x \in U_i \cup L_i , \qquad v_i(x) = -d_i(x) \ \text{ for } x \in W_i \cup L_i . $$
On $L_i$ both formulas give $0$, so $v_i$ is continuous by the pasting lemma (@thm:tmap-pasting). Let $f(x) = x + (v_1(x), \dots, v_n(x))$. This map is continuous from $I^n$ to $\mathbb{R}^n$.

*Step 3: $f$ maps $I^n$ into $I^n$.* Fix $i$ and $x \in I^n$, and put $f_i(x) = x_i + v_i(x)$. If $x \in L_i$, then $f_i(x) = x_i$. Let $x \in U_i$. The segment $\sigma = \{ x + s e_i : 0 \le s \le 1 - x_i \}$ lies in $I^n$, it is connected, it starts at $x \in U_i$, and it ends at a point of $B_i \subseteq W_i$. If $\sigma$ missed $L_i$, the disjoint open sets $U_i$ and $W_i$ would split it. So $\sigma$ contains a point $y = x + s e_i$ of $L_i$, and
$$ 0 \le d_i(x) \le d(x, y) = s \le 1 - x_i . $$
So $x_i \le f_i(x) \le 1$. If $x \in W_i$, the segment from $x$ to the point $x - x_i e_i$ of $A_i$ meets $L_i$ in the same way, so $d_i(x) \le x_i$ and $0 \le f_i(x) \le x_i$. In all cases $f_i(x) \in [0, 1]$.

*Step 4: the fixed point.* By @lem:eucd-cube-ball the map $f \colon I^n \to I^n$ has a fixed point $x^*$. Then $v_i(x^*) = 0$, so $d_i(x^*) = 0$ and $x^* \in L_i$, for each $i$.
:::

@fig:eucd-faces shows the map $f$ for two partitions of the square. Points move towards $L_1$ in the horizontal direction and towards $L_2$ in the vertical direction, and only the common point of $L_1$ and $L_2$ stays still.

::: figure fig:eucd-faces {fig=g27-eucd-faces width=0.75}
The map $f$ of the proof for two partitions of $I^2$. Each arrow starts at a point $x$ of a grid and points to $f(x)$, drawn at $0.4$ of its length. The arrows point towards $L_1$ horizontally and towards $L_2$ vertically. The common point $p$ of $L_1$ and $L_2$ is the fixed point.
:::

Engelking gives a second proof [@engelking1978, Theorem 1.8.1]. He builds continuous $f_i \colon I^n \to [0, 1]$ with $f_i^{-1}(\frac12) = L_i$, $f_i = 1$ on $A_i$ and $f_i = 0$ on $B_i$. If the $L_i$ had no common point, the map $(f_1, \dots, f_n)$ would miss the centre $a$ of the cube. Followed by the projection from $a$ onto $\partial I^n$, it would give a map of $I^n$ into $\partial I^n$. This map sends $A_i$ into $B_i$ and $B_i$ into $A_i$, so it has no fixed point. Both proofs need only the fixed point theorem for the cube, so the route of Chapter 1 through Sperner's lemma is enough, and no homology is needed.

The theorem holds for each box $P = \prod_i [a_i, b_i]$ with $a_i < b_i$ and its faces $\{ x_i = a_i \}$ and $\{ x_i = b_i \}$. The affine map $x \mapsto ((x_i - a_i)/(b_i - a_i))_i$ is a homeomorphism of $P$ onto $I^n$. It carries faces to faces and partitions to partitions, since a homeomorphism carries open sets to open sets.

::: example ex:eucd-two-partitions (Two partitions of the square)
Let $L_1 = [\frac13, \frac23] \times [0, 1]$, a closed band, and let $L_2$ be the circle of radius $\frac14$ about $(\frac12, \frac12)$ together with the segment $[0, 1] \times \{ \frac{1}{10} \}$. Then $L_1$ is a partition between $A_1$ and $B_1$, with $U_1 = [0, \frac13) \times [0, 1]$ and $W_1 = (\frac23, 1] \times [0, 1]$. The set $I^2 \setminus L_2$ has three parts: the open strip $[0, 1] \times [0, \frac1{10})$, the open disc inside the circle, and the rest. Put the strip in $U_2$ and the other two parts in $W_2$. These parts are open, so $L_2$ is a partition between $A_2$ and $B_2$. The theorem says $L_1 \cap L_2 \ne \varnothing$, and here the intersection contains the segment $[\frac13, \frac23] \times \{ \frac1{10} \}$ and two arcs of the circle. A partition can have several pieces, and only one of them needs to reach across the square.
:::

::: check chk:eucd-faces
1. Take $n = 1$ and $L_1 = \{ \frac13 \}$ in $I^1 = [0, 1]$, with $U_1 = [0, \frac13)$ and $W_1 = (\frac13, 1]$. Compute the map $f$ of the proof.
2. In Step 3, where does the proof use $B_i \subseteq W_i$?
3. In @ex:eucd-two-partitions, could you put the open disc inside the circle in $U_2$ instead? What changes?
:::
