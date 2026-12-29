---
title: Farkas's lemma with a closure
---

Farkas's lemma of C4 (@thm:cvxs-farkas) decides whether $A x = b$ has a solution $x \ge 0$. Its proof uses that the cone $\{ A x : x \ge 0 \}$ is closed. For a general cone and a linear map the image need not be closed, and the lemma then describes its closure.

## The lemma

Let $X$ and $Z$ be locally convex spaces, and let $T : X \to Z$ be a continuous linear map. Its adjoint $T^* : Z^* \to X^*$ is $T^* y = y \circ T$, so that $\langle T x, y \rangle = \langle x, T^* y \rangle$. For a cone $K \subseteq X$ the dual cone $K^* \subseteq X^*$ is taken in the dual pair $(X, X^*)$, as in @def:csep-polar.

::: theorem thm:csep-farkas (Farkas's lemma with a closure) {lean="none: the statement for continuous linear maps of locally convex spaces is left to a later pass"}
Let $X$ and $Z$ be locally convex spaces, let $K \subseteq X$ be a convex cone, and let $T : X \to Z$ be a continuous linear map. For $b \in Z$ the following are equivalent.

1. The point $b$ lies in the closure of $T(K)$ in $Z$.
2. $\langle b, y \rangle \ge 0$ for each $y \in Z^*$ with $T^* y \in K^*$.
:::

::: proof
Let $D$ be the closure of $T(K)$. It is a closed convex cone. Let $y \in Z^*$ have $T^* y \in K^*$. For $k \in K$ we get $\langle T k, y \rangle = \langle k, T^* y \rangle \ge 0$. So $y \ge 0$ on $T(K)$, and on $D$ by continuity. This proves that 1 gives 2.

Let $b \notin D$. Part 2 of @thm:csep-separation, for the point $b$ and the closed convex set $D$, gives $y \in Z^*$ with $\langle b, y \rangle < \inf_D y$. As $D$ is a cone that contains $0$, the infimum is $0$: it is at most $0$, and a $d \in D$ with $\langle d, y \rangle < 0$ would give $\langle t d, y \rangle \to -\infty$. So $\langle b, y \rangle < 0$, and $\langle k, T^* y \rangle = \langle T k, y \rangle \ge 0$ for $k \in K$. So $T^* y \in K^*$, and 2 fails.
:::

By @cor:csep-mazur the closure depends only on the dual $Z^*$, so the weak topology of $Z$ gives the same closure.

When $T(K)$ is closed, the lemma decides solvability. Exactly one of the two systems has a solution.

1. $T x = b$ with $x \in K$.
2. $T^* y \in K^*$ with $\langle b, y \rangle < 0$.

Both cannot hold: $\langle b, y \rangle = \langle T x, y \rangle = \langle x, T^* y \rangle \ge 0$. If 1 fails and $T(K)$ is closed, then $b$ is not in the closure, and the lemma gives a $y$ for 2. The image is closed when $K = \mathbb{R}^k_+$ and $T$ is a matrix, by @prop:cvxs-cone-closed, and when $K$ is locally compact and $\ker T \cap K = \{ 0 \}$, by @cor:csep-closed-image.

## A cone with an image that is not closed

The Lorentz cone of $\mathbb{R}^3$ is $L = \{ x : x_3 \ge (x_1^2 + x_2^2)^{1/2} \}$. It is self-dual, $L^* = L$. Indeed, if $v_3 \ge \lVert (v_1, v_2) \rVert$ and $x \in L$, then $\langle x, v \rangle \ge x_3 v_3 - \lVert (x_1, x_2) \rVert \, \lVert (v_1, v_2) \rVert \ge 0$, by the Cauchy-Schwarz inequality. Conversely, for $v \in L^*$ with $(v_1, v_2) \ne 0$, the point $x = (-v_1, -v_2, \lVert (v_1, v_2) \rVert)$ of $L$ gives $\lVert (v_1, v_2) \rVert (v_3 - \lVert (v_1, v_2) \rVert) \ge 0$, and $x = e_3$ gives $v_3 \ge 0$.

::: example ex:csep-image-not-closed (An image of the Lorentz cone)
Let $T : \mathbb{R}^3 \to \mathbb{R}^2$ be $T x = (x_3 - x_1, x_2)$. Then
$$ T(L) = \{ (u, v) : u > 0 \} \cup \{ (0, 0) \} . $$
So $b = (0, 1)$ lies in the closure of $T(L)$ and not in $T(L)$.
:::

::: proof
For $x \in L$ we have $x_3 \ge \lvert x_1 \rvert$, so $u = x_3 - x_1 \ge 0$. If $u = 0$, then $x_1 = x_3 \ge (x_1^2 + x_2^2)^{1/2}$ forces $x_2 = 0$, so $T x = 0$. Conversely let $u > 0$. For $v \ne 0$ the function $s \mapsto (s^2 + v^2)^{1/2} - s$ decreases from $\infty$ to $0$ on $\mathbb{R}$, so some $s$ has $T(s, v, (s^2 + v^2)^{1/2}) = (u, v)$. For $v = 0$ the point $(0, 0, u)$ of $L$ works.
:::

The images $((s^2 + 1)^{1/2} - s, 1)$ of the points $(s, 1, (s^2 + 1)^{1/2})$ of $L$ tend to $b$ as $s \to \infty$ (@fig:csep-cone-image).

::: figure fig:csep-cone-image {fig=c17-csep-cone-image width=0.95}
Left: the Lorentz cone $L$, cut at a height, with the ray of $(t, 0, t)$ that $T$ maps to $0$. Right: the image $T(L)$, the open half-plane $u > 0$ and the origin. The images of $(s, 1, (s^2 + 1)^{1/2})$ for $s = 0, 0.75, 2, 5$ approach the point $(0, 1)$, which is not in $T(L)$.
:::

Here the lemma confirms that $b$ lies in the closure. With $\langle T x, y \rangle = y_1 (x_3 - x_1) + y_2 x_2$ we get $T^* y = (-y_1, y_2, y_1)$. This lies in $L^* = L$ exactly when $y_1 \ge (y_1^2 + y_2^2)^{1/2}$, that is, when $y_2 = 0$ and $y_1 \ge 0$. Then $\langle b, y \rangle = y_2 = 0$. So no $y$ certifies that $T x = b$ has no solution in $L$, and still there is none. The cause is the ray of $(1, 0, 1)$, which lies in $\ker T \cap L$, so @cor:csep-closed-image does not apply.

## A method for a system by hand

To decide whether $T x = b$ has a solution $x \in K$, look for a certificate of one of the two answers.

1. Try to solve. Guess which coordinates or which face of $K$ carries the solution, solve the linear equations there, and check that the solution lies in $K$. A solution is a certificate of the answer yes.
2. If the guesses fail, look for $y$ with $T^* y \in K^*$ and $\langle b, y \rangle < 0$. The hyperplanes $\langle \cdot , y \rangle = 0$ through the faces of $T(K)$ are the first candidates. Such a $y$ is a certificate of the answer no.
3. If neither search succeeds, test whether $T(K)$ is closed, with @prop:cvxs-cone-closed or @cor:csep-closed-image. Neither certificate exists exactly when $b$ lies in the closure of $T(K)$ and not in $T(K)$, so this cannot happen when $T(K)$ is closed.

A by-hand example. Let $K = \mathbb{R}^3_+$, and let the columns of $T$ be $(1, 0)$, $(1, 1)$ and $(-1, 2)$. For $b = (0, 3)$, the guess $x = (0, 1, 1)$ gives $T x = (1, 1) + (-1, 2) = (0, 3)$, so the answer is yes. For $b = (-2, 1)$, take $y = (2, 1)$. The products of $y$ with the columns are $2$, $3$ and $0$, so $T^{\mathsf T} y \ge 0$, and $\langle b, y \rangle = -3 < 0$. So the answer is no. The vector $y$ is normal to the column $(-1, 2)$, which spans an edge of the cone $T(K)$.

::: check chk:csep-farkas
1. Decide whether $x_1 + x_2 = 1$, $x_2 - x_3 = 2$ has a solution with $x \ge 0$, and give a certificate.
2. With $T$ and $L$ as in @ex:csep-image-not-closed, is $(1, 5) \in T(L)$? Give a point of $L$ that maps to it.
3. Why does the lemma not decide solvability for $b = (0, 1)$ in @ex:csep-image-not-closed?
:::
