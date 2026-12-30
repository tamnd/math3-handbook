---
title: Kakutani's theorem
---

The equilibria of a game are the fixed points of the best-response correspondence $B$ of @sec:nfix-correspondences. **Kakutani's fixed point theorem** gives fixed points of such correspondences, and it was Nash's first tool [@nash1950].

::: theorem thm:nfix-kakutani (Kakutani's fixed point theorem) {lean="none: Mathlib has no Kakutani fixed point theorem"}
Let $K \subseteq \mathbb{R}^d$ be a nonempty compact convex set, and let $F \colon K \rightrightarrows K$ have nonempty convex values and a closed graph. Then $F$ has a fixed point: there is an $x \in K$ with $x \in F(x)$.
:::

The plan of the proof:

- for $\varepsilon > 0$, choose finitely many points $x_j$ of $K$ that come within $\varepsilon$ of every point, and choose $y_j \in F(x_j)$;
- glue the $y_j$ with a [[partition-of-unity|partition of unity]] into a continuous map $g_\varepsilon \colon K \to K$, and take a fixed point $x_\varepsilon$ by Brouwer's theorem;
- $x_\varepsilon$ is a convex combination of points $y_j$ with $x_j$ near $x_\varepsilon$, and by Carathéodory's theorem $d + 1$ of them are enough;
- let $\varepsilon \to 0$ along a subsequence: the closed graph puts the limits of the $y_j$ into $F(x)$, and the convexity of $F(x)$ puts $x$ into $F(x)$.

::: proof
Step 1: a finite net. Fix $\varepsilon > 0$. Choose points $x_1, x_2, \dots$ of $K$ one after the other, each at distance at least $\varepsilon$ from all earlier ones, as long as such a point exists. The choice stops after finitely many steps. If not, the infinite sequence has no convergent subsequence, since any two of its points are at least $\varepsilon$ apart, and this contradicts @thm:bolzano-weierstrass-rn. So there are $x_1, \dots, x_N \in K$ such that every $x \in K$ has $|x - x_j| < \varepsilon$ for some $j$.

Step 2: a continuous map. Put $\psi_j(x) = \max(0, \varepsilon - |x - x_j|)$. Each $\psi_j$ is continuous, and $\sum_j \psi_j(x) > 0$ for every $x \in K$ by Step 1. So
$$ \phi_j = \frac{\psi_j}{\psi_1 + \dots + \psi_N} $$
are continuous functions on $K$ with $\phi_j \ge 0$ and $\sum_j \phi_j = 1$, and $\phi_j(x) > 0$ only if $|x - x_j| < \varepsilon$. Choose $y_j \in F(x_j)$, and put $g(x) = \sum_j \phi_j(x) \, y_j$. Then $g$ is continuous, and $g(x) \in K$ since $K$ is convex. By @thm:nfix-brouwer there is an $x_\varepsilon \in K$ with $g(x_\varepsilon) = x_\varepsilon$. @fig:nfix-kakutani shows this step for a correspondence on $[0, 1]$.

Step 3: few points. The point $x_\varepsilon$ lies in the convex hull of the $y_j$ with $\phi_j(x_\varepsilon) > 0$. By @thm:cvxs-caratheodory it is a convex combination of at most $d + 1$ of them. Repeat a point with the weight $0$ if necessary. Then
$$ x_\varepsilon = \sum_{l = 0}^{d} \lambda_l \, y^l , \qquad y^l \in F(x^l) , \qquad | x^l - x_\varepsilon | < \varepsilon , $$
with $\lambda \in \Delta_{d + 1}$, where each pair $(x^l, y^l)$ is one of the pairs $(x_j, y_j)$.

Step 4: the limit. Do Step 3 for $\varepsilon = 1/k$, $k = 1, 2, \dots$, and write $x_k$, $\lambda_k$, $x^l_k$, $y^l_k$ for the points. All of them lie in the compact sets $K$ and $\Delta_{d + 1}$. Apply @thm:bolzano-weierstrass-rn to the sequence of the tuples $(x_k, \lambda_k, y^0_k, \dots, y^d_k)$. Along a subsequence $x_k \to x$, $\lambda_k \to \lambda$ and $y^l_k \to y^l$, with limits in $K$ and $\Delta_{d + 1}$. Since $|x^l_k - x_k| < 1/k$, also $x^l_k \to x$. The graph of $F$ is closed and $y^l_k \in F(x^l_k)$, so $y^l \in F(x)$ for each $l$. In the limit, $x = \sum_l \lambda_l y^l$. This is a convex combination of points of the convex set $F(x)$, so $x \in F(x)$.
:::

::: figure fig:nfix-kakutani {fig=c21-nfix-kakutani width=0.6}
Step 2 of the proof on $K = [0, 1]$. The correspondence $F$ in gray is $\{ 1 \}$ for $x < \frac12$, $[0, 1]$ at $x = \frac12$, and $\{ 0 \}$ for $x > \frac12$, the best replies of the column player of matching pennies. The accent curve is $g_\varepsilon$ for $\varepsilon = 0.15$. The dots are the pairs $(x_j, y_j)$ for $x_j = 0, 0.15, \dots, 0.9$. The graph of $g_\varepsilon$ crosses the diagonal at the point $x_\varepsilon$ near $\frac12$, the only fixed point of $F$.
:::

All hypotheses are needed. Without convex values the step correspondence of @fig:nfix-kakutani with $F(\frac12) = \{ 0, 1 \}$ has no fixed point (@exr:nfix-kakutani-convex). Without a closed graph, the function $f(x) = 1$ for $x < \frac12$ and $f(x) = 0$ for $x \ge \frac12$ gives a correspondence with convex values and no fixed point.

## Nash's theorem again

Let $G$ be a finite game. By @sec:nfix-correspondences, the correspondence $B \colon \Sigma \rightrightarrows \Sigma$ has nonempty convex values and a closed graph, and $\Sigma$ is a nonempty compact convex set in $\mathbb{R}^m$. By @thm:nfix-kakutani, $B$ has a fixed point, and its fixed points are the equilibria. This is a second proof of @thm:nfix-nash. It needs no special map such as $\varphi$, and it extends to games in which the sets of strategies are convex sets and not simplices. The next section does this.

Kakutani's theorem also contains Brouwer's theorem, and for two players it contains the minimax theorem (@exr:nfix-kakutani-brouwer). So the three theorems of this chapter, Sperner's, Brouwer's and Kakutani's, are close relatives.

::: check chk:nfix-kakutani
1. In Step 2, why is $\sum_j \psi_j(x) > 0$ for every $x \in K$?
2. Where does the proof use that the values of $F$ are not empty?
:::
