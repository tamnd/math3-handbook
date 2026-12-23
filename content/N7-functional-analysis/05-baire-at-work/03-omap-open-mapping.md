---
title: The open mapping theorem
---

A continuous map pulls open sets back to open sets. An [[open-map|open map]] does the reverse: it maps open sets to open sets. The projection $(x, y) \mapsto x$ of $\mathbb{R}^2$ onto $\mathbb{R}$ is open, and a linear map of $\mathbb{R}^n$ onto $\mathbb{R}^m$ is open. The notes of N3 promised that the theorem of Baire extends this to Banach spaces. Throughout, $B_X$ is the open unit ball of $X$, and $B(y, r)$ is the open ball in $Y$ with center $y$ and radius $r$.

::: theorem thm:omap-open-mapping (Open mapping theorem)
Let $X$ and $Y$ be Banach spaces, and let $T \in B(X, Y)$ be onto.

1. $T$ maps each open set of $X$ to an open set of $Y$.
2. There is a constant $c$ such that each $y \in Y$ is $T x$ for some $x$ with $\lVert x \rVert \le c \lVert y \rVert$.
:::

::: lean thm:omap-open-mapping
:::

This is the **open mapping theorem for Banach spaces**. The proof has three steps. The first step uses the completeness of $Y$ and the theorem of Baire. The second step uses the completeness of $X$.

::: proof
*Step 1: the closure of $T(B_X)$ contains a ball.* Let $K$ be the closure of $T(B_X)$. The set $T(B_X)$ is convex and symmetric, $-y \in T(B_X)$ for each $y \in T(B_X)$, and so is its closure $K$. Since $T$ is onto, $Y = \bigcup_n T(n B_X) \subseteq \bigcup_n n K$. Each $n K$ is closed, and $Y$ is complete. By part 3 of @cor:baire-category, some $n K$ contains a ball $B(y_0, r)$. By symmetry $n K$ contains $B(-y_0, r)$. Each $y$ with $\lVert y \rVert < r$ is the midpoint $\frac12 (y_0 + y) + \frac12 (-y_0 + y)$ of two points of $n K$, so $y \in n K$ by convexity. With $\delta = r/n$ this gives $B(0, \delta) \subseteq K$, as in @fig:omap-baire-step. By scaling, the closure of $T(t B_X)$ contains $B(0, t \delta)$ for each $t > 0$.

*Step 2: successive approximation.* Let $\lVert y \rVert < \delta$. By step 1 there is $x_1$ with $\lVert x_1 \rVert < 1$ and $\lVert y - T x_1 \rVert < \delta/2$. By step 1 with $t = \frac12$, there is $x_2$ with $\lVert x_2 \rVert < \frac12$ and $\lVert y - T x_1 - T x_2 \rVert < \delta/4$. By induction we get $x_k$ with
$$ \lVert x_k \rVert < 2^{1-k} , \qquad \lVert y - T s_k \rVert < \delta \, 2^{-k} , \qquad s_k = x_1 + \dots + x_k , $$ {#eq:omap-approximation}
as in @fig:omap-approximation. The series $\sum_k x_k$ converges absolutely, so it converges to some $x$ in the Banach space $X$ (@thm:nsp-absolute-series). Then $\lVert x \rVert \le \sum_k \lVert x_k \rVert < 2$, and $T x = \lim_k T s_k = y$. This shows $B(0, \delta) \subseteq T(2 B_X)$, so $B(0, \delta/2) \subseteq T(B_X)$.

*Step 3: open sets.* Let $U \subseteq X$ be open, and let $x \in U$ with $x + \varepsilon B_X \subseteq U$. By step 2, $T(U)$ contains $T x + \varepsilon T(B_X) \supseteq B(T x, \varepsilon \delta / 2)$. So $T(U)$ is open. For part 2, let $y \ne 0$ and $y' = \frac{\delta}{4 \lVert y \rVert} y$. Step 2 gives $x' \in B_X$ with $T x' = y'$, and $x = \frac{4 \lVert y \rVert}{\delta} x'$ has $T x = y$ and $\lVert x \rVert \le \frac{4}{\delta} \lVert y \rVert$.
:::

::: figure fig:omap-baire-step {fig=n7-omap-baire-step width=0.95}
Step 1 of the proof. Left: the closed convex sets $n K$ cover $Y$, so one of them contains a ball. Right: the ball moves to the origin by symmetry and convexity.
:::

::: figure fig:omap-approximation {fig=n7-omap-approximation width=0.95}
Step 2 of the proof, for $T(a, b) = (a, 0.8 \, b)$ on $\mathbb{R}^2$. Each correction $x_k$ is half as long as the one before, the partial sums $s_k$ converge to $x$, and $T s_k$ converges to $y$.
:::

Step 1 finds a ball only in the closure of $T(B_X)$, since the theorem of Baire works with closed sets, and step 2 removes the closure. The image of the closed unit ball need not be closed. For $T a = \sum_k (1 - \frac1k) a_k$ on $\ell^1$, each $a$ with $\lVert a \rVert_1 \le 1$ has $|T a| \le \sum_k (1 - \frac1k) |a_k| < 1$, while $T e_k = 1 - \frac1k \to 1$. So the image of the closed unit ball is $(-1, 1)$.

Step 2 uses only two facts: the closure of $T(B_X)$ contains a ball about $0$, and $X$ is complete. Section 5.4 uses step 2 once more without Baire.

A linear map $T$ with $T(B_X) \supseteq B(0, \delta)$ is onto, since its range is a subspace that contains a ball about $0$. So an open linear map is onto, and the condition of the theorem is necessary. Without completeness the theorem fails: the identity of $C[0, 1]$ from the max norm to the norm $\lVert f \rVert_1 = \int_0^1 |f|$ is bounded and onto, and Section 5.4 shows that it is not open.

## Solutions with control

Part 2 says that the equation $T x = y$ has a solution whose norm is controlled by the norm of $y$. The theorem gives a constant $c$, but no formula for it. In simple examples we can find the best constant. Let $X = C^1[0, 1]$ with the norm $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$. This is a Banach space, as Section 5.5 shows. The operator $D f = f'$ from $X$ to $C[0, 1]$ is bounded with $\lVert D \rVert \le 1$. It is onto, since $D(V g) = g$ for $(V g)(x) = \int_0^x g$.

The solutions of $f' = g$ are the functions $V g + C$ with a constant $C$. Let $m$ and $M$ be the least and the largest value of $V g$. Then $M - m \le \lVert g \rVert_\infty$, since $|V g(x) - V g(t)| \le |x - t| \, \lVert g \rVert_\infty$. With $C = -\frac12 (m + M)$ we get $\lVert V g + C \rVert_\infty \le \frac12 \lVert g \rVert_\infty$. So part 2 holds with $c = \frac32$. No smaller constant works. For $g = 1$ each solution is $f(x) = x + C$, and $\lVert x + C \rVert_\infty \ge \frac12$, so $\lVert f \rVert_{C^1} \ge \frac32 \lVert g \rVert_\infty$.

Part 1 says the same thing near each point. If $g$ is close to $f_0'$, then $g = f'$ for a function $f$ close to $f_0$, for example $f = f_0 + V(g - f_0')$, with $\lVert f - f_0 \rVert_{C^1} \le 2 \lVert g - f_0' \rVert_\infty$.

::: check chk:omap-open-mapping
1. Is the projection $(x, y) \mapsto x$ of $\mathbb{R}^2$ closed, that is, does it map closed sets to closed sets? Consider the set $x y = 1$.
2. In step 2, why does $x$ lie in $2 B_X$ and not only in its closure?
3. Let $T(a, b) = (a, 0.5 \, b)$ on $\mathbb{R}^2$ with the Euclidean norm. Find the largest $\delta$ with $B(0, \delta) \subseteq T(B_X)$. Compare the constant $c = 4/\delta$ of the proof with the smallest possible $c$.
:::
