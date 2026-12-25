---
title: Filling a cycle
---

We draw two consequences from the deformation theorem. Both use one simple remark: a whole number that is smaller than $1$ in absolute value is $0$.

## The isoperimetric inequality

A current $T$ with $\partial T = 0$ is a *cycle*, and a current $R$ with $\partial R = T$ is a *filling* of $T$. The cone of @cor:curr-integral-cone is one filling, but it can be large. Take two circles of radius $0.3$ with parallel planes at the distance $4$, as in @fig:fefl-isoperimetric. The cone with its vertex halfway between them has the area $3.81$, and it grows with the distance. The two discs have the area $0.57$ together.

::: figure fig:fefl-isoperimetric {fig=n20-fefl-isoperimetric width=0.95}
A cycle of two small circles far apart, and two fillings. (a) The cone over both circles. Its area grows with the distance. (b) Two discs. Their area depends only on the lengths of the circles.
:::

::: theorem thm:fefl-isoperimetric (Isoperimetric inequality for integral currents) {lean="none: Mathlib has no currents"}
Let $2 \le m \le n$. There is a constant $c = c(n, m)$ such that each integral current $T$ of dimension $m - 1$ on $\mathbb{R}^n$ with compact support and $\partial T = 0$ has an integral filling $R$ with compact support and
$$ \mathbf{M}(R)^{(m-1)/m} \le c \, \mathbf{M}(T) . $$ {#eq:fefl-isoperimetric}
:::

::: proof
For $T = 0$ take $R = 0$. Let $T \ne 0$, and let $c$ be the constant of @thm:fefl-deformation in dimension $m - 1$, which lies between $1$ and $n - 1$. Choose $\varepsilon$ with $\varepsilon^{m-1} = 2c \, \mathbf{M}(T)$, and write $T = P + \partial R + S$. Since $\partial T = 0$, we have $\mathbf{M}(S) = 0$. The numbers $p_F$ are whole, and each face has the measure $\varepsilon^{m-1}$. So $\mathbf{M}(P)$ is a whole multiple of $\varepsilon^{m-1}$. But $\mathbf{M}(P) \le c \, \mathbf{M}(T) = \frac12 \varepsilon^{m-1}$. So $P = 0$ and $T = \partial R$, with
$$ \mathbf{M}(R) \le c \, \varepsilon \, \mathbf{M}(T) = c \, (2c)^{1/(m-1)} \, \mathbf{M}(T)^{m/(m-1)} . $$
Take the power $\frac{m-1}{m}$ of both sides.
:::

For $m = n$ the filling is $[\![\mathbb{R}^n]\!] \llcorner u$ with the function $u$ of @thm:curr-codim-one, and for $u = \mathbf{1}_E$ this is the inequality for the perimeter in @cor:fper-isoperimetric.

Two cases are excluded for good reasons. For $m = 1$ the cycle $[\![q]\!] - [\![p]\!]$ has the mass $2$ for all $p \ne q$. The slices of a filling by the coordinate along the line through $p$ and $q$ show that its mass is at least $|p - q|$. So no bound by $\mathbf{M}(T)$ exists.

For real multiplicities the inequality is false too. Let $S_r$ be a circle of radius $r$ in the plane and $T = \delta [\![S_r]\!]$. The only filling in the plane is $\delta [\![D_r]\!]$, with $\mathbf{M}(R)^{1/2} = \sqrt{\pi \delta} \, r$, while $\mathbf{M}(T) = 2 \pi \delta r$. The quotient grows without bound for $\delta \to 0$. In the proof, a small $P$ need not be $0$.

## Weak convergence is flat convergence

For a closed ball $B \subset \mathbb{R}^n$ and $K > 0$ let $\mathcal{I}_m(B, K)$ be the set of the integral currents $T$ of dimension $m$ with $\operatorname{supp} T \subset B$ and $\mathbf{M}(T) + \mathbf{M}(\partial T) \le K$. For $m = 0$ the second term is $0$. The integral flat norm $\mathbf{F}_{\mathbb{Z}}$ is that of @def:curr-flat-norm.

::: theorem thm:fefl-totally-bounded (Finitely many currents are enough) {lean="none: Mathlib has no currents"}
Let $0 \le m \le n$. For each $\delta > 0$ there are finitely many integral currents $P_1, \dots, P_N$ such that every $T \in \mathcal{I}_m(B, K)$ has an $i$ with $\mathbf{F}_{\mathbb{Z}}(T - P_i) \le \delta$.
:::

::: proof
By @thm:fefl-deformation, and by the remarks after it for $m = n$ and $m = 0$, we have $T = P + \partial R + S$ with integral currents. So $\mathbf{F}_{\mathbb{Z}}(T - P) \le \mathbf{M}(R) + \mathbf{M}(S) \le c \, \varepsilon K$. Choose $\varepsilon \le 1$ so small that this is at most $\delta$. The chain $P = \sum_F p_F [\![F]\!]$ uses only faces that meet the ball with the radius of $B$ plus $2 \sqrt n$. There are finitely many of them. Since $\sum_F |p_F| \, \varepsilon^m = \mathbf{M}(P) \le cK$, each whole number $p_F$ has finitely many values. So there are finitely many $P$.
:::

The proof needs whole numbers. A multiple $s [\![F]\!]$ of one face with $0 \le s \le 1$ already takes infinitely many values. For real multiplicities there is still a finite $\delta$-net, because $p_F$ lies in a bounded interval.

::: corollary cor:fefl-weak-flat (Weak and flat convergence agree) {lean="none: Mathlib has no currents"}
Let $T_j \in \mathcal{I}_m(B, K)$, and let $T$ be an integral current with support in $B$. If $T_j \to T$ weakly, then $\mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0$.
:::

::: proof
It is enough to find a subsequence with $\mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0$, because we can apply this to every subsequence of $(T_j)$. For each $\delta$ one of the finitely many balls of radius $\delta$ around the $P_i$ contains infinitely many $T_j$. Take $\delta = 2^{-k}$ for $k = 1, 2, \dots$ and a diagonal sequence. So we may assume $\mathbf{F}_{\mathbb{Z}}(T_{j+1} - T_j) < 2^{2-j}$. Then
$$ T_{j+1} - T_j = A_j + \partial B_j , \qquad \sum_j \big( \mathbf{M}(A_j) + \mathbf{M}(B_j) \big) < \infty $$ {#eq:fefl-telescope}
with integral $A_j$ and $B_j$. The nearest point map $\mathbb{R}^n \to B$ has the Lipschitz constant $1$ and fixes the points of $B$. Its image leaves $T_j$ fixed and does not increase masses. So we may assume that $A_j$ and $B_j$ have their supports in $B$.

Fix $k$ and let $A = \sum_{j \ge k} A_j$ and $Q = \sum_{j \ge k} B_j$. These sums converge in mass, so $A$ and $Q$ are rectifiable. The sum of @eq:fefl-telescope over $j \ge k$ converges weakly, and it gives $T - T_k = A + \partial Q$. Then $\partial A = \partial T - \partial T_k$ and $\partial Q = T - T_k - A$ are rectifiable, so $A$ and $Q$ are integral. Hence $\mathbf{F}_{\mathbb{Z}}(T - T_k) \le \sum_{j \ge k} (\mathbf{M}(A_j) + \mathbf{M}(B_j)) \to 0$ for $k \to \infty$.
:::

The other direction holds without any bound, by @eq:curr-flat-bound. So on the set $\mathcal{I}_m(B, K)$ weak convergence is the convergence of one distance. Is a weak limit of integral currents always integral? The corollary assumes it. The next three sections prove it.

::: check chk:fefl-isoperimetric
1. Let $T$ be a circle of radius $r$ in $\mathbb{R}^3$. Compute $\frac{\mathbf{M}(R)^{1/2}}{\mathbf{M}(T)}$ for the flat disc $R$. Does it depend on $r$?
2. Where does the proof of @thm:fefl-isoperimetric use $\partial T = 0$?
3. Let $T_j$ be the unit circle, moved by the vector $j e_1$. Does a subsequence converge weakly? Is there a $\delta$-net as in @thm:fefl-totally-bounded for these currents?
:::
