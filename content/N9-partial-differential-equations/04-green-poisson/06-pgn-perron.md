---
title: Perron's method
---

## The largest subharmonic function

Let $U$ be a bounded open set, and let $g$ be continuous on $\partial U$. Let $m$ and $M$ be the minimum and the maximum of $g$. Consider the family
$$ S_g = \{ v \text{ continuous on } \bar U , \text{ subharmonic on } U , \ v \le g \text{ on } \partial U \} . $$ {#eq:pgn-family}
It is not empty, since the constant $m$ belongs to it. If the Dirichlet problem with the data $g$ has a solution $h$, then $v \le h$ for each $v \in S_g$, by the comparison in @prop:plp-subharmonic-rules. Moreover $h$ belongs to $S_g$. So $h$ is the largest member of $S_g$.

::: definition def:pgn-perron (Perron solution)
The Perron solution for the data $g$ is the function
$$ u_g(x) = \sup \{ v(x) : v \in S_g \} , \qquad x \in U . $$ {#eq:pgn-perron}
The construction of a harmonic function as such a supremum is **Perron's method**.
:::

::: lean def:pgn-perron
:::

By the comparison with the constant $M$, each $v \in S_g$ satisfies $v \le M$. So the supremum is finite, and $m \le u_g \le M$.

Three properties of the family make the proof work. If $v_1, v_2 \in S_g$, then $\max(v_1, v_2) \in S_g$. If $v \in S_g$ and $\bar B \subset U$ is a closed ball, then the lift $V$ of $v$ on $B$ belongs to $S_g$ and $v \le V$. The lift exists by @thm:pgn-dirichlet-ball, and it does not change $v$ on $\partial U$. Finally, an increasing sequence of harmonic functions with an upper bound has a harmonic limit (@cor:plp-harnack-principle).

::: theorem thm:pgn-perron (The Perron solution is harmonic) {lean="none: needs the Harnack principle and the harmonic lift on balls of R^n, which Mathlib does not have"}
Let $U$ be a bounded open set and let $g$ be continuous on $\partial U$. Then $u_g$ is harmonic on $U$. If the Dirichlet problem for $U$ and $g$ has a solution, then $u_g$ is this solution on $U$.
:::

::: proof
The last claim was shown above, since $h \in S_g$ and $v \le h$ for all $v \in S_g$. Write $u = u_g$. Let $B$ be a ball with $\bar B \subset U$ and let $x_0 \in B$. It is enough to show that $u$ is harmonic on $B$. We build a harmonic function $V$ on $B$ that agrees with $u$ at $x_0$, and then we show that $V = u$ on all of $B$.

*Step 1.* Choose $w_k \in S_g$ with $w_k(x_0) \to u(x_0)$, and let $v_k = \max(m, w_1, \dots, w_k)$. Then $v_k \in S_g$, $v_1 \le v_2 \le \dots$, and $v_k(x_0) \to u(x_0)$. Let $V_k$ be the lift of $v_k$ on $B$. By @prop:plp-lift, $V_k \in S_g$, $v_k \le V_k$ and $V_1 \le V_2 \le \dots$. So $v_k(x_0) \le V_k(x_0) \le u(x_0)$, and $V_k(x_0) \to u(x_0)$. On $B$ the $V_k$ are harmonic, increasing and at most $M$. By Harnack's principle they converge on $B$ to a harmonic function $V$. We have $V \le u$ on $B$ and $V(x_0) = u(x_0)$.

*Step 2.* Suppose that $V(x_1) < u(x_1)$ for some $x_1 \in B$. By the definition of $u$ there is $w \in S_g$ with $V(x_1) < w(x_1)$. Let $w_k' = \max(V_k, w) \in S_g$, and let $W_k$ be its lift on $B$. The $w_k'$ increase, so the $W_k$ increase too. As in step 1 they converge on $B$ to a harmonic function $W \le u$. Since $V_k \le w_k' \le W_k$, we get $V \le W$ on $B$.

*Step 3.* At $x_0$ we have $u(x_0) = V(x_0) \le W(x_0) \le u(x_0)$. So the harmonic function $W - V \ge 0$ has the minimum $0$ at the point $x_0$ of $B$. A ball is connected, and by the strong maximum principle $W = V$ on $B$. But $W(x_1) \ge w(x_1) > V(x_1)$. This contradiction shows that $V = u$ on $B$.
:::

::: example ex:pgn-perron-disc (Functions that rise to the solution)
Let $U$ be the unit disc and $g(y) = y_1^2$ on the circle. The solution is $u = \frac12 (1 + x_1^2 - x_2^2)$. The function $v = x_1^2$ belongs to $S_g$, with $v = g$ on the circle. Its lift on the disc of radius $\rho < 1$ around $0$ is $\frac12 (\rho^2 + x_1^2 - x_2^2)$ there. As $\rho \to 1$ the lifts rise to $u$ (@fig:pgn-perron). Smaller members of $S_g$ are the constant $0$ and $2|x_1| s - s^2$ for $0 < s < 1$, since $(|y_1| - s)^2 \ge 0$.
:::

::: figure fig:pgn-perron {fig=n9-pgn-perron width=0.75}
Members of $S_g$ for the unit disc and $g = y_1^2$, on the line $x_2 = 0$: the function $\max(0, |x_1| - \frac14)$, the function $x_1^2$, and the lifts of $x_1^2$ on the discs of radius $0.5$ and $0.8$. The thick curve is the solution $\frac12(1 + x_1^2)$.
:::

## Which boundary values are taken

The limits of $u_g$ at the boundary can be wrong, as the next section shows.

::: definition def:pgn-regular (Regular boundary point)
Let $U$ be a bounded open set. A point $x_0 \in \partial U$ is a **regular boundary point** if $u_g(x) \to g(x_0)$ as $x \to x_0$, $x \in U$, for every continuous $g$ on $\partial U$.
:::

::: lean def:pgn-regular
:::

A test for regularity uses one comparison function. A *barrier* at $x_0$ is a function $\beta$ that is continuous on $\bar U$ and superharmonic on $U$, with $\beta(x_0) = 0$ and $\beta > 0$ on $\bar U \setminus \{x_0\}$.

::: lemma lem:pgn-barrier (Barriers) {lean="none: needs the Perron method and the maximum principle for subharmonic functions on R^n, which Mathlib does not have"}
Let $U$ be a bounded open set and $x_0 \in \partial U$.

1. If there is a barrier at $x_0$, then $x_0$ is regular.
2. It is enough to have a barrier near $x_0$: a number $\rho > 0$ and a function $\beta$ that is continuous on $\bar U \cap \bar B(x_0, \rho)$, superharmonic on $U \cap B(x_0, \rho)$, $0$ at $x_0$ and positive elsewhere.
:::

::: proof
*Part 1.* Let $\varepsilon > 0$. Choose $\delta > 0$ with $|g(y) - g(x_0)| \le \varepsilon$ for $y \in \partial U$, $|y - x_0| < \delta$. On the compact set $\bar U \setminus B(x_0, \delta)$ the barrier has a positive minimum. So there is $c > 0$ with $c\beta \ge 2 \max |g|$ there. Then for all $y \in \partial U$
$$ g(x_0) - \varepsilon - c\beta(y) \le g(y) \le g(x_0) + \varepsilon + c\beta(y) . $$ {#eq:pgn-barrier-bounds}
The left side, as a function on $\bar U$, is continuous and subharmonic. So it belongs to $S_g$, and it is at most $u_g$. For each $v \in S_g$ the function $v - c\beta$ is subharmonic, and by the right inequality it is at most $g(x_0) + \varepsilon$ on $\partial U$. By the comparison it is at most $g(x_0) + \varepsilon$ on $U$. Take the supremum over $v$. In total $|u_g(x) - g(x_0)| \le \varepsilon + c\beta(x)$ on $U$. As $x \to x_0$, $\beta(x) \to 0$, and the left side is at most $2\varepsilon$ near $x_0$.

*Part 2.* Let $E$ be the set of the points of $\bar U$ with $\frac{\rho}{2} \le |x - x_0| \le \rho$. It is compact. Let $s > 0$ be the minimum of $\beta$ on $E$, or $s = 1$ if $E$ is empty. Put $\beta' = \min(\beta, s)$ for $|x - x_0| \le \frac\rho2$ and $\beta' = s$ for the other $x \in \bar U$. On $E$ we have $\min(\beta, s) = s$, so $\beta'$ is continuous. Each point of $U$ has a neighborhood on which $\beta'$ is $\min(\beta, s)$ or the constant $s$. Both are superharmonic, by part 1 of @prop:plp-subharmonic-rules for $-\beta$ and $-s$. So $\beta'$ is a barrier.
:::

The set $U$ has an exterior ball at $x_0 \in \partial U$ if there is an open ball $B(a, R)$ with $B(a, R) \cap U = \emptyset$ and $|x_0 - a| = R$ (@fig:pgn-exterior-ball).

::: figure fig:pgn-exterior-ball {fig=n9-pgn-exterior-ball width=0.95}
(a) A region with an exterior ball at $x_0$. The smaller ball meets the closure of the region only at $x_0$. (b) The barrier $\beta(x) = \frac{1}{R} - \frac{1}{|x - a|}$ in $\mathbb{R}^3$ on the line from $a$ through $x_0$, for $R = 1$.
:::

::: theorem thm:pgn-regular (The Dirichlet problem on a bounded set) {lean="none: needs the Perron method with barriers, which Mathlib does not have"}
Let $U$ be a bounded open set in $\mathbb{R}^n$, $n \ge 2$.

1. If $U$ has an exterior ball at $x_0 \in \partial U$, then $x_0$ is a regular boundary point.
2. The Dirichlet problem
$$ \Delta u = 0 \ \text{ on } U , \qquad u = g \ \text{ on } \partial U , \qquad u \text{ continuous on } \bar U , $$ {#eq:pgn-dirichlet}
has a solution for every continuous $g$ on $\partial U$ if and only if each boundary point is regular. The solution is then unique, and it is $u_g$ on $U$.

In particular, @eq:pgn-dirichlet has exactly one solution for every continuous $g$ if $U$ has an exterior ball at each boundary point.
:::

::: proof
*Part 1.* Let $B(a, R)$ be the exterior ball. Replace it by the ball $B(a', R')$ with $R' = \frac R2$ and $a' = \frac12(a + x_0)$. Its closure lies in $B(a, R) \cup \{x_0\}$. The open ball $B(a, R)$ does not meet $U$, so it does not meet $\bar U$. Hence $\bar B(a', R') \cap \bar U = \{x_0\}$. Now let
$$ \beta(x) = \Phi(x_0 - a') - \Phi(x - a') . $$ {#eq:pgn-ball-barrier}
It is harmonic on $\mathbb{R}^n \setminus \{a'\}$ and $0$ for $|x - a'| = R'$. Since $\Phi(z)$ decreases strictly with $|z|$, it is positive for $|x - a'| > R'$, and so on $\bar U \setminus \{x_0\}$. So $\beta$ is a barrier, and @lem:pgn-barrier applies.

*Part 2.* Let all boundary points be regular. Put $u = u_g$ on $U$ and $u = g$ on $\partial U$. By @thm:pgn-perron it is harmonic on $U$. Let $x_0 \in \partial U$. For $x \in U$, $u(x) \to g(x_0)$ as $x \to x_0$ by regularity, and for $x \in \partial U$ by the continuity of $g$. So $u$ is continuous on $\bar U$, and it is a solution. It is the only one, by @cor:plp-uniqueness.

Conversely, suppose that there is a solution for every $g$. By @thm:pgn-perron it equals $u_g$ on $U$, and since it is continuous on $\bar U$, $u_g(x) \to g(x_0)$ for each $x_0 \in \partial U$. So each boundary point is regular. The last claim follows from both parts.
:::

A convex set has an exterior ball of each radius at each boundary point, on the other side of a supporting plane. So the Dirichlet problem can be solved on cubes, convex polyhedra and all other bounded convex open sets. Suppose that the boundary is locally the graph of a function of class $C^2$, with $U$ on one side only. Then $U$ has an exterior ball at each point, since the second derivatives bound the curvature. A corner that points into the region has no exterior ball. For $n = 2$, @exr:pgn-exterior-cone shows that an exterior cone is enough.

::: corollary cor:pgn-green-exists (Existence of the Green's function) {lean="none: needs the solution of the Dirichlet problem on a bounded open set, which Mathlib does not have"}
Let $U$ be a bounded open set whose boundary points are all regular. Then $U$ has a Green's function. If $f$ is of class $C^1$ on $\mathbb{R}^n$ and $0$ outside a ball, then $-\Delta u = f$ on $U$ with $u = g$ on $\partial U$ has exactly one solution that is continuous on $\bar U$, for each continuous $g$.
:::

::: proof
For $x \in U$ the function $y \mapsto \Phi(y - x)$ is continuous on $\partial U$, so the function $h_x$ of @def:pgn-green exists. For the second claim let $N$ be the Newtonian potential of $f$. By @thm:pgn-newtonian, $u$ is a solution if and only if $u - N$ is harmonic on $U$ with the boundary values $g - N$. There is exactly one such function.
:::

::: check chk:pgn-perron
1. Where does the proof of @thm:pgn-perron use the maximum of two members of $S_g$?
2. Let $U = (0, 1)$ and $n = 1$. Which functions are subharmonic, and what is $u_g$?
3. Let $U$ be the shell $1 < |x| < 2$. Which point $a$ and radius $R$ give an exterior ball at a point $x_0$ with $|x_0| = 1$?
:::
