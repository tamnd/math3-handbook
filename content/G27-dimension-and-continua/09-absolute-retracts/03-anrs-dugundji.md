---
title: Dugundji's extension theorem
---

The Tietze theorem extends maps into $\mathbb{R}$. Dugundji's theorem extends maps into a normed space, with new values in the convex hull of the old ones. A partition of unity replaces the coordinates.

For a set $S$ of a vector space, the convex hull $\operatorname{conv} S$ is the set of the sums $\lambda_1 s_1 + \dots + \lambda_k s_k$ with $s_i \in S$, $\lambda_i \ge 0$ and $\lambda_1 + \dots + \lambda_k = 1$.

::: theorem thm:anrs-dugundji (Dugundji's extension theorem) {lean="none: (new) Mathlib has no extension theorem for maps from a closed set of a metric space into a normed space; the tie waits for Math3/G27/Ch09Retracts.lean"}
Let $(X, d)$ be a metric space, let $A \subseteq X$ be closed and nonempty, let $E$ be a normed space, and let $f \colon A \to E$ be a map. Then there is a map $F \colon X \to E$ with $F = f$ on $A$ and $F(X) \subseteq \operatorname{conv} f(A)$.
:::

This result is **Dugundji's extension theorem**. The idea is in @fig:anrs-dugundji. Each point $x$ outside $A$ gets a ball whose size is half its distance to $A$, and a point $a_x$ of $A$ near $x$. On the ball the new map uses the value $f(a_x)$.

::: figure fig:anrs-dugundji {fig=g27-anrs-dugundji width=0.85}
A closed set $A$ (grey) in the plane and some of the balls $B_x = B(x, d(x, A) / 2)$ for points $x$ outside $A$. Each ball stays away from $A$, and the balls shrink as $x$ comes near $A$. A segment joins each centre $x$ to its chosen point $a_x \in A$, with $d(x, a_x) < 2 d(x, A)$.
:::

The proof has a plan in four lines. Cover $X \setminus A$ by the balls $B(x, d(x, A) / 2)$ and take a partition of unity under this cover. For each ball choose a point $a_x$ of $A$ within twice the distance of $x$ to $A$. Average the values $f(a_x)$ with the partition of unity. Near a point $a$ of $A$ all the chosen points are near $a$, so $F$ is continuous at $a$.

::: proof
If $A = X$, take $F = f$. Otherwise the open set $X \setminus A$ is not empty, and $d(x, A) > 0$ for $x \notin A$, since $A$ is closed.

*The cover.* For $x \notin A$ let $B_x = B(x, d(x, A) / 2)$. For $y \in B_x$ we have $d(y, A) \ge d(x, A) - d(x, y) > 0$, so $B_x \subseteq X \setminus A$, and the balls $B_x$ cover $X \setminus A$. The space $X \setminus A$ is metrizable, so it is paracompact and Hausdorff (@thm:metz-stone), and it has a partition of unity $(\varphi_x)_{x \in X \setminus A}$ dominated by $(B_x)$ (@thm:metz-partition). For each $x \notin A$ choose $a_x \in A$ with $d(x, a_x) < 2 d(x, A)$. This is possible, since $d(x, A)$ is an infimum and $2 d(x, A) > d(x, A)$.

*The extension.* Put $F(y) = f(y)$ for $y \in A$, and
$$ F(y) = \sum_{x \notin A} \varphi_x(y) \, f(a_x) \qquad (y \notin A) . $$
Each $y \notin A$ has a neighbourhood on which only finitely many $\varphi_x$ are not zero. On it the sum is a finite sum of continuous maps, so $F$ is continuous on the open set $X \setminus A$. Each value $F(y)$ is a convex combination of points $f(a_x)$ of $f(A)$, so $F(X) \subseteq \operatorname{conv} f(A)$.

*An estimate.* Let $y \notin A$ and $\varphi_x(y) > 0$. Then $y \in B_x$, so $d(x, y) < d(x, A) / 2$. The function $d(\cdot, A)$ changes by at most $d(x, y)$ between $x$ and $y$, so $d(x, A) < d(y, A) + d(x, A) / 2$, that is, $d(x, A) < 2 d(y, A)$. Hence
$$ d(y, a_x) \le d(y, x) + d(x, a_x) < \tfrac12 d(x, A) + 2 d(x, A) < 5 d(y, A) . $$
For each $a \in A$ we have $d(y, A) \le d(y, a)$, and so
$$ d(a_x, a) \le d(a_x, y) + d(y, a) < 5 d(y, A) + d(y, a) \le 6 d(y, a) . $$

*Continuity on $A$.* Let $a \in A$ and $\varepsilon > 0$. Since $f$ is continuous at $a$, there is $\delta > 0$ with $\lVert f(b) - f(a) \rVert < \varepsilon$ for all $b \in A$ with $d(b, a) < \delta$. Let $d(y, a) < \delta / 6$. If $y \in A$, then $\lVert F(y) - F(a) \rVert < \varepsilon$ by the choice of $\delta$. If $y \notin A$, then each $x$ with $\varphi_x(y) > 0$ has $d(a_x, a) < 6 d(y, a) < \delta$ by the estimate. The coefficients $\varphi_x(y)$ add up to $1$, so
$$ \lVert F(y) - f(a) \rVert = \Bigl\lVert \sum_x \varphi_x(y) \bigl( f(a_x) - f(a) \bigr) \Bigr\rVert \le \sum_x \varphi_x(y) \, \lVert f(a_x) - f(a) \rVert < \varepsilon . $$
So $F$ is continuous at each point of $A$, and $F$ is continuous.
:::

Dugundji covers $X \setminus A$ by open sets $S_x$ with diameter less than $\tfrac12 d(x, A)$ and takes a locally finite refinement. For each of its sets $U$ he chooses a point $x_U \in U$ and a point $a_U \in A$ with $d(x_U, a_U) < 2 d(x_U, A)$ [@dugundji1951, Lemma 2.1 and Theorem 4.1]. He proved the theorem for each locally convex space $E$, and @exr:anrs-locally-convex asks you to do the same.

Let $C$ be a nonempty convex set of $E$, and let $f \colon A \to C$. Then $\operatorname{conv} f(A) \subseteq C$, so the extension $F$ takes its values in $C$. If $A = \emptyset$, a constant map with a value in $C$ extends $f$. So each nonempty convex set of a normed space is an AE. @sec:anrs-examples uses this fact for balls, cubes and simplices.

::: check chk:anrs-dugundji
1. Let $X = \mathbb{R}$, $A = \{ 0, 1 \}$, $E = \mathbb{R}$, $f(0) = -1$ and $f(1) = 1$. Which values can the extension $F$ of the proof take?
2. Why does the theorem ask that $A$ be nonempty?
3. Why does the proof choose $a_x$ with $d(x, a_x) < 2 d(x, A)$, and not with $d(x, a_x) = d(x, A)$?
:::
