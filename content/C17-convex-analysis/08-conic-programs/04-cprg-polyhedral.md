---
title: A cone made from few inequalities
---

Linear programs are older and often faster to solve than second-order programs. So can a polyhedral cone stand in for $\mathbb{L}^{n+1}$? Not exactly, since $\mathbb{L}^{n+1}$ is not polyhedral. In the plane a polygon $Q$ with $\mathbb{B} \subseteq Q \subseteq (1 + \varepsilon) \mathbb{B}$, where $\mathbb{B}$ is the closed unit disc, needs many sides. Each side lies on a line at distance at least $1$ from $0$. Inside the disc of radius $1 + \varepsilon$, such a line meets an arc of angle at most $2 \arccos(1/(1 + \varepsilon))$, seen from $0$. The sides of $Q$ cover all directions, so $Q$ has at least
$$ m \ge \frac{\pi}{\arccos(1/(1 + \varepsilon))} \ge \frac{\pi}{\sqrt{3}} \cdot \frac{1}{\sqrt{\varepsilon}} $$ {#eq:cprg-polygon-bound}
sides. For the second step let $\theta = \arccos(1/(1 + \varepsilon)) \in [0, \pi/2)$. Then $\cos \theta \le 1 - \theta^2/2 + \theta^4/24 \le 1 - \theta^2/3$, since $\theta^2 \le \pi^2/4 \le 4$. So $\theta^2 \le 3 (1 - \cos \theta) = 3 \varepsilon/(1 + \varepsilon) \le 3 \varepsilon$.

The way out is extra variables: a shadow of a polyhedral cone in a higher dimension can have many more faces than inequalities.

## Folds

Fix $k \ge 1$, put $N = 2^{k+1}$ and $\varphi_j = \pi/2^{j+1}$ for $j = 1, \dots, k$. So $\varphi_1 = \pi/4$ and $\varphi_k = \pi/N$. Let $\Pi_N$ be the regular polygon of the $x \in \mathbb{R}^2$ with $x_1 \cos \theta + x_2 \sin \theta \le 1$ for the $N$ angles $\theta = (2 i + 1) \pi/N$. Its sides touch the unit circle, and its vertices lie at the angles $2 i \pi/N$, at the distance $1/\cos(\pi/N)$. The *system of $k$ folds* in the variables $\xi_0, \eta_0, \eta_1, \dots, \eta_k$ is
$$ \begin{gathered} \xi_0 \ge \lvert x_1 \rvert , \quad \eta_0 \ge \lvert x_2 \rvert , \quad \eta_j \ge \lvert -\sin \varphi_j \, \xi_{j-1} + \cos \varphi_j \, \eta_{j-1} \rvert \quad (1 \le j \le k) , \\ \xi_k \le t , \quad \eta_k \le \tan \varphi_k \, \xi_k , \end{gathered} $$ {#eq:cprg-folds}
where $\xi_j = \cos \varphi_j \, \xi_{j-1} + \sin \varphi_j \, \eta_{j-1}$ is a linear expression, not a new variable. Each $\lvert a \rvert \le b$ is the pair $\pm a \le b$. So @eq:cprg-folds has $k + 2$ variables and $2 k + 6$ homogeneous linear inequalities in $(x, t)$ and the variables. The step from $(\xi_{j-1}, \eta_{j-1})$ to $(\xi_j, \lvert \cdot \rvert)$ is the *fold* $F_{\varphi}(p) = (\cos \varphi \, p_1 + \sin \varphi \, p_2, \lvert -\sin \varphi \, p_1 + \cos \varphi \, p_2 \rvert)$ with $\varphi = \varphi_j$: a rotation $R$ by $-\varphi$, then a reflection of the lower half-plane onto the upper one (@fig:cprg-folds).

::: figure fig:cprg-folds (Folds) {fig=c17-cprg-folds}
(a) The unit circle, the square of one fold and the octagon of two folds. Their vertices lie on the axes, at the distances $\sqrt2$ and $1/\cos(\pi/8)$. (b) One fold with $\varphi = \pi/4$: the point $p$ of the quadrant goes to $R p$ by the rotation by $-\varphi$, and then to $F_\varphi(p)$ in the wedge of angle $\varphi$.
:::

::: lemma lem:cprg-folds (The polygon of k folds) {lean="none: Mathlib has no polyhedral approximation of cones"}
Let $k \ge 1$ and $N = 2^{k+1}$. A point $(x, t) \in \mathbb{R}^2 \times \mathbb{R}$ admits a solution of @eq:cprg-folds if and only if $t \ge 0$ and $x \in t \Pi_N$.
:::

::: proof
Every variable is $\ge 0$: $\xi_0, \eta_0$ and the $\eta_j$ are bounded below by absolute values, and then each $\xi_j \ge 0$. So a solution forces $t \ge \xi_k \ge 0$. Fix $t \ge 0$ and put $P = t \Pi_N$. For $\psi \in \mathbb{R}$ let $R_\psi$ be the rotation by the angle $\psi$, and put $P_j = R_{-(\varphi_1 + \dots + \varphi_j)} P$ for $0 \le j \le k$. Since $\varphi_1 + \dots + \varphi_j = \pi/2 - \varphi_j$ and $P$ is invariant under $R_{\pi/2}$, we get $P_j = R_{\varphi_j} P$. Its outer normals have the angles $(2 i + 1 + 2^{k-j}) \pi/N$. For $j < k$ these are the odd multiples of $\pi/N$, so $P_j = P$. For $j = k$ they are the even multiples, so $P_k \subseteq \{ \xi \le t \}$. Each $P_j$ is convex and symmetric under $(\xi, \eta) \mapsto (\xi, -\eta)$, since the set of the angles of its normals is symmetric under $\theta \mapsto -\theta$.

The fold keeps the polygons: for $p \in \mathbb{R}^2$ and $1 \le j \le k$,
$$ p \in P_{j-1} \iff R_{-\varphi_j} p \in P_j \iff F_{\varphi_j}(p) \in P_j . $$
The first step is the definition of $P_j$, the second the symmetry of $P_j$.

Let $x \in P$. Take equality in each inequality of the first line of @eq:cprg-folds, so $p_0 = (\lvert x_1 \rvert, \lvert x_2 \rvert)$ and $p_j = (\xi_j, \eta_j) = F_{\varphi_j}(p_{j-1})$. By the symmetry of $P$ in both axes $p_0 \in P$, and by the fold step $p_k \in P_k$, so $\xi_k \le t$. The point $p_0$ has its angle in $[0, \pi/2] = [0, 2 \varphi_1]$. The rotation by $-\varphi_j$ takes the angles $[0, 2 \varphi_j]$ to $[-\varphi_j, \varphi_j]$, and the reflection takes them to $[0, \varphi_j] = [0, 2 \varphi_{j+1}]$. So $p_k$ has its angle in $[0, \varphi_k]$, that is $\eta_k \le \tan \varphi_k \, \xi_k$. All of @eq:cprg-folds holds.

Conversely, take a solution. First, $p_k = (\xi_k, \eta_k) \in P_k$. Indeed $p_k$ has the angle $\theta \in [0, \pi/N]$ and $\lVert p_k \rVert \cos \theta = \xi_k \le t$. A normal of $P_k$ at the angle $2 i \pi/N \ne 0$ (modulo $2\pi$) makes with $p_k$ an angle of at least $2\pi/N - \theta \ge \theta$, so its inner product with $p_k$ is at most $\lVert p_k \rVert \cos \theta \le t$. Next, let $(\xi_j, \eta_j) \in P_j$ for some $j \ge 1$. The point $q = (\xi_j, \lvert -\sin \varphi_j \, \xi_{j-1} + \cos \varphi_j \, \eta_{j-1} \rvert)$ lies on the segment from $(\xi_j, \eta_j)$ to $(\xi_j, -\eta_j)$, and both ends lie in $P_j$. So $q = F_{\varphi_j}(\xi_{j-1}, \eta_{j-1}) \in P_j$, and the fold step gives $(\xi_{j-1}, \eta_{j-1}) \in P_{j-1}$. By induction $(\xi_0, \eta_0) \in P$. The four points $(\pm \xi_0, \pm \eta_0)$ lie in $P$, and their convex hull is a rectangle that contains $x$. So $x \in P$.
:::

The proof shows more. Write $G_k(x)$ for the least $t \ge 0$ with $x \in t \Pi_N$. Then $G_k(x) \le G_k(y)$ whenever $\lvert x_1 \rvert \le \lvert y_1 \rvert$ and $\lvert x_2 \rvert \le \lvert y_2 \rvert$, by the rectangle step. And since $\mathbb{B} \subseteq \Pi_N \subseteq \mathbb{B}/\cos(\pi/N)$,
$$ \lVert x \rVert \le G_k(x) \le (1 + \delta(k)) \lVert x \rVert , \qquad \delta(k) = \frac{1}{\cos(\pi/2^{k+1})} - 1 \le \frac{\pi^2}{4^{k+1}} . $$ {#eq:cprg-fold-error}
The bound holds because $1 - \cos \theta \le \theta^2/2$ and $\cos \theta \ge 1/\sqrt2$ for $\theta = \pi/N \le \pi/4$, so $\delta(k) = (1 - \cos \theta)/\cos \theta \le \theta^2$. The factor $1 + \delta(k)$ is exact: the vertex $(1/\cos(\pi/N), 0)$ lies in $\Pi_N$.

Here is a hand example with $k = 3$, so $N = 16$, five variables and twelve inequalities. For $x = (1, 0)$ the equality choice gives
$$ p_0 = (1, 0) , \quad p_1 = (\cos \tfrac{\pi}{4}, \sin \tfrac{\pi}{4}) , \quad p_2 = (\cos \tfrac{\pi}{8}, \sin \tfrac{\pi}{8}) , \quad p_3 = (\cos \tfrac{\pi}{16}, \sin \tfrac{\pi}{16}) . $$
For instance $\xi_3 = \cos \frac{\pi}{16} \cos \frac{\pi}{8} + \sin \frac{\pi}{16} \sin \frac{\pi}{8} = \cos \frac{\pi}{16}$, and $\eta_3 = \lvert \sin(\frac{\pi}{8} - \frac{\pi}{16}) \rvert$. Here $\eta_3 = \tan \varphi_3 \, \xi_3$ holds with equality, and $G_3(1, 0) = \cos \frac{\pi}{16} \approx 0.98079$. The error is $\delta(3) = 1/\cos(\pi/16) - 1 \approx 0.019591$.

Compare with @eq:cprg-polygon-bound for $\varepsilon = \delta(k)$. It gives $m \ge \pi/(\pi/N) = N$, so the regular polygon is the best polygon, and in the plane $N$ inequalities without extra variables are needed. The folds use $2 k + 6 = 2 \log_2 N + 2$ of them.

The function `FoldFeasible` of the program tests @eq:cprg-folds with the equality choice.

```go file=examples/C17/cones/folds.go region=folds
xi, eta := math.Abs(x1), math.Abs(x2)
for j := 1; j <= k; j++ {
    phi := math.Pi / math.Ldexp(1, j+1)
    c, s := math.Cos(phi), math.Sin(phi)
    xi, eta = c*xi+s*eta, math.Abs(-s*xi+c*eta) // rotate by -phi, then fold
}
phik := math.Pi / math.Ldexp(1, k+1)
return xi <= t+tol && eta <= math.Tan(phik)*xi+tol
```

The tests compare it with the $N$ inequalities of $\Pi_N$ at random points for $k \le 8$. They also find the largest $r$ with $(r \cos \theta, r \sin \theta)$ feasible for $4096$ angles, and check that $\max r - 1$ equals $\delta(k)$ up to $10^{-9}$.

## A tower of folds

For $\mathbb{L}^{n+1}$ we combine the polygons in a binary tree.

::: theorem thm:cprg-ben-tal-nemirovski (Polyhedral approximation of the Lorentz cone) {lean="none: Mathlib has no polyhedral approximation of cones"}
Let $n \ge 2$ and $0 < \varepsilon \le 1$, and put $\beta = \log_2(1/\varepsilon)$. There are a number $p < n (7 + \beta/2)$ and a polyhedral cone $P \subseteq \mathbb{R}^n \times \mathbb{R} \times \mathbb{R}^p$, given by fewer than $n (14 + \beta)$ homogeneous linear inequalities, such that the shadow $S = \{ (x, t) : (x, t, u) \in P \text{ for some } u \}$ satisfies
$$ \mathbb{L}^{n+1} \subseteq S \subseteq \{ (x, t) : \lVert x \rVert \le (1 + \varepsilon) t \} . $$
:::

::: proof
Pair the entries $x_1, \dots, x_n$, and give each pair $(a, b)$ a new variable $y$ and a copy of @eq:cprg-folds for $(a, b, y)$. By @lem:cprg-folds the copy says $G_k(a, b) \le y$. Pair the new variables in the same way, level by level, until one entry is left, and put it equal to $(1 + \varepsilon) t$. By @eq:cprg-fold-error the errors of the levels multiply. With $\delta(k_\ell) \le \varepsilon/2^{\ell+1}$ on level $\ell$, their product is at most $e^{\varepsilon/2} \le 1 + \varepsilon$. @exr:cprg-tower carries out this plan in full, with the count of the variables and inequalities.
:::

For $0 < \varepsilon \le \frac12$ both counts are below $15 n \log_2(1/\varepsilon)$. Ben-Tal and Nemirovski found this construction [@bentalnemirovski2001a]. Their lecture notes state it for $0 < \varepsilon < \frac12$, with $O(1) \, n \ln(1/\varepsilon)$ variables and inequalities [@bentalnemirovski2023, Theorem 2.5.1]. The constants above come from the choice of $k_\ell$ in the solution of @exr:cprg-tower.

For $n = 1000$ and $\varepsilon = 10^{-6}$ the program builds $10$ levels with $15646$ variables and $31294$ inequalities. A polygon in one plane with the same accuracy needs more than $1800$ sides by @eq:cprg-polygon-bound.

::: check chk:cprg-polyhedral
(a) Run the equality choice of @eq:cprg-folds for $k = 1$ at $x = (1, 1)$, and find the least $t$. (b) How many sides has the polygon of $k = 5$ folds, and how many inequalities does @eq:cprg-folds use? (c) How many levels and polygons does the tower use for $n = 5$?
:::
