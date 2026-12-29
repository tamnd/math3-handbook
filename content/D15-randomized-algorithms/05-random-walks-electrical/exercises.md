---
title: Exercises
---

::: exercise exr:rwg-star-stationary {level=1}
Find the stationary law of the walk on the star with a centre and $s \ge 1$ leaves. Check detailed balance on one edge.
:::

::: exercise exr:rwg-star-return {level=1}
On the star with $s$ leaves, find the mean return time to the centre. Then find $H(a, b)$ for two leaves $a \ne b$, by first steps from the centre.
:::

::: exercise exr:rwg-cube {level=1}
Find $R(u, v)$ for opposite corners $u, v$ of the cube $\{0, 1\}^3$, with unit resistances. Use symmetry: all vertices at the same distance from $u$ have the same voltage. Then find $C(u, v)$.
:::

::: exercise exr:rwg-path-commute {level=1}
Find the commute time between the two ends of the path with $N \ge 2$ vertices, in two ways: by @ex:rwg-path and by @thm:rwg-commute-time.
:::

::: exercise exr:rwg-cycle-hitting {level=1}
On the cycle $C_n$, show that $H(0, j) = j(n - j)$. Give the values for $n = 5$.
:::

::: exercise exr:rwg-k4-trees {level=1}
Find the number of spanning trees of $K_4$ and the number of them that contain a fixed edge. Compare the share with @cor:rwg-edge-resistance.
:::

::: exercise exr:rwg-triangle {level=2}
Show that $R(u, w) \le R(u, v) + R(v, w)$ for all vertices $u, v, w$ of a connected graph. Hint: compare hitting times first.
:::

::: exercise exr:rwg-foster {level=2}
Prove Foster's theorem, $\sum_{uv \in E}R(u, v) = n - 1$, without spanning trees. Use the mean return time to each vertex $x$ and @thm:rwg-commute-time. Check it on $C_4$.
:::

::: exercise exr:rwg-cycle-cover {level=2}
Show that the cover time of $C_n$ is $n(n - 1)/2$ from every vertex. Hint: the visited vertices always form an arc, and the walk stands at one end of it.
:::

::: exercise exr:rwg-asymmetric {level=2}
The lollipop graph $L(6, 3)$ of @ex:rwg-lollipop is the path $0, 1, \dots, 8$ with $10$ more edges in the clique. Compare $H(0, 8)$ and $H(8, 0)$ in $L(6, 3)$ with the values on the path. Show that adding edges to a graph can raise one hitting time while it lowers the commute time.
:::

::: exercise exr:rwg-two-sat-stop {level=2}
Show that the walk for 2-SAT never stops on a formula with no solution. Give an algorithm that runs the walk at most $2rn^2$ moves in total, never errs on a formula with no solution, and errs with probability at most $2^{-r}$ on a satisfiable one.
:::

::: exercise exr:rwg-max-hitting {level=2 compute=true}
For each $n \le 8$, find the largest hitting time $H(u, v)$ over all connected graphs with $n$ vertices and all pairs $u, v$, by exact linear algebra. Which graphs reach it? Compare with the lollipop graphs and with @eq:rwg-lollipop.
:::

::: exercise exr:rwg-aldous-broder-cycle {level=2}
Run the Aldous-Broder algorithm on $C_4$ from the vertex $0$. Find the exact probability that each edge is the one left out, with the formula of gambler's ruin: the walk on $0, 1, \dots, N$ from $a$ hits $N$ before $0$ with probability $a/N$.
:::

::: exercise exr:rwg-wilson-grid {level=2 compute=true}
Run Wilson's algorithm $10^5$ times on the $4 \times 4$ grid with the root at a corner and the generator `rand.NewPCG(2026, 7)`. For each edge compare the share of trees that contain it with $R(e)$ from the Laplacian. Which edges have the largest and the smallest $R$, and why?
:::

::: exercise exr:rwg-complete-cover {level=3}
Show that the upper bound of @thm:rwg-matthews is exact for $K_n$. Compare the lower bound $mR_{\max}$ with the cover time, and explain where the lower bound loses.
:::

::: exercise exr:rwg-schoening-upper {level=3}
Let $Y$ be the walk on the integers that goes down with probability $\frac{1}{k}$ and up with probability $\frac{k-1}{k}$. Show that $Y$ from $j \ge 0$ ever reaches $0$ with probability $(k - 1)^{-j}$. Conclude that the proof of @thm:rwg-schoening, which compares the walk with $Y$, cannot give a base smaller than $2(k - 1)/k$.
:::

::: exercise exr:rwg-paths {level=3}
Let $u$ and $v$ be joined by $k$ paths with $\ell_1, \dots, \ell_k$ edges that share no edge. With unit resistances, show by @prop:rwg-thomson that
$$ R(u, v) \le \Bigl(\frac{1}{\ell_1} + \dots + \frac{1}{\ell_k}\Bigr)^{-1} \le \frac{\ell}{k} , \qquad \ell = \max_i \ell_i . $$
Show that the first bound is exact when the graph consists of the paths and they share no inner vertex.
:::

::: exercise exr:rwg-recurrence {level=4}
This exercise follows Doyle and Snell [@doylesnell1984]. Let $B_N$ be the graph of the points of $\mathbb{Z}^d$ with $\lvert x_1\rvert + \dots + \lvert x_d\rvert \le N$, in which all points with $\lvert x_1\rvert + \dots + \lvert x_d\rvert = N$ are glued into one vertex $z$. Take for granted that @eq:rwg-energy, @prop:rwg-thomson and @prop:rwg-green hold for graphs with multiple edges, with the same proofs. Let $R_N = R(0, z)$, and let $p_N$ be the probability that the walk on $\mathbb{Z}^d$ from $0$ reaches distance $N$ before it returns to $0$.

1. Show that $p_N = 1/(2dR_N)$.
2. For $d = 2$, let $\Pi_k$ be the set of edges between the distances $k$ and $k + 1$. Show that $\lvert \Pi_k\rvert = 8k + 4$ and that $R_N \ge \sum_{k<N}1/\lvert\Pi_k\rvert$. Conclude that the walk on $\mathbb{Z}^2$ returns to $0$ with probability $1$.
3. For $d = 3$, send the flow $2(a + 1)/((n + 1)(n + 2)(n + 3))$ from the point $(a, b, c)$ with $a, b, c \ge 0$ and $a + b + c = n$ to $(a + 1, b, c)$, and the same with the roles of the coordinates exchanged. Show that this is a unit flow from $0$ to $z$ with energy less than $1$. Conclude that the walk on $\mathbb{Z}^3$ returns to $0$ with probability at most $\frac{5}{6}$.
:::

::: exercise exr:rwg-lean {level=2 lean=true}
Prove in Lean, over $\mathbb{Q}$, the step of @ex:rwg-path: the function $h(k) = n^2 - k^2$ solves the first-step equations of the path.

```lean
import Mathlib

theorem path_hitting_step (n k : ℚ) :
    n ^ 2 - k ^ 2 = 1 + ((n ^ 2 - (k - 1) ^ 2) + (n ^ 2 - (k + 1) ^ 2)) / 2 := by
  sorry

theorem path_hitting_end (n : ℚ) :
    n ^ 2 - 0 ^ 2 = 1 + (n ^ 2 - 1 ^ 2) := by
  sorry
```
:::

## Talk about it

- A friend says that a walk needs about $n^2$ steps to cross any graph with $n$ vertices. Use the complete graph, the path and the lollipop graph to answer.
- @cor:rwg-rayleigh says that an edge never raises a resistance, while @exr:rwg-asymmetric shows an edge that raises a hitting time. Why is there no contradiction?
- *Teach it.* Explain @thm:rwg-commute-time at a blackboard in ten minutes, with its currents $d(x)$ and the network of @ex:rwg-network.
