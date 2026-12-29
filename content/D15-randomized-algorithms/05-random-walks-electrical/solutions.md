---
title: Solutions
---

## Check yourself

::: answer chk:rwg-opening

1. $H(1, 2) = 3$. The walk goes to $2$ in one step only with probability $\frac{1}{2}$. Otherwise it goes to $0$, and from there it needs more steps.
2. The two paths from $0$ to $1$ have the resistances $1$ and $3$ in parallel, so $R(0, 1) = \frac{3}{4}$. The guess $2mR = 2 \cdot 4 \cdot \frac{3}{4} = 6$ is right: $H(0, 1) = H(1, 0) = 3$.
:::

::: answer chk:rwg-walks

1. The degrees are $5$ at the centre and $1$ at each leaf, and $2m = 10$. So $\pi(0) = \frac{5}{10} = \frac{1}{2}$, each leaf has $\pi = \frac{1}{10}$, and the mean return time to a leaf is $10$.
2. $C_4$ has $m = 4$, so $H(0, 1) + H(1, 0) \le 8$, and $H(0, 1) \le 7$ since $H(1, 0) \ge 1$. The exact value is $H(0, 1) = 1 \cdot 3 = 3$.
:::

::: answer chk:rwg-cover

1. With $n = 3$ in @ex:rwg-path, $H(1, 3) = 9 - 1 = 8$. By the symmetry $k \mapsto 3 - k$, $H(3, 0) = H(0, 3) = 9$.
2. The closed walk is $u, a, u, b, u, c, u$. It has $6 = 2(n - 1)$ steps and crosses each edge twice.
:::

::: answer chk:rwg-electrical

1. The edge $01$ has the resistance $1$, and the other path $0, 3, 2, 1$ has $3$ in series. In parallel, $R(0, 1) = (1 + \frac{1}{3})^{-1} = \frac{3}{4}$.
2. The neighbours of $3$ are $1$, $2$ and $4$, with the voltages $5$, $4$ and $0$, and $\varphi(3) = 3$. The currents out of $3$ sum to $(3 - 5) + (3 - 4) + (3 - 0) = 0$.
:::

::: answer chk:rwg-commute

1. The network has $m = 7$ and $R(0, 4) = \frac{8}{7}$, so $C(0, 4) = 2 \cdot 7 \cdot \frac{8}{7} = 16$.
2. For $L(4, 3)$: $3 + 3 \cdot 4 \cdot 3 + 9 = 48$. For $L(5, 2)$: $4 + 2 \cdot 5 \cdot 4 + 4 = 48$. Both are $48$.
:::

::: answer chk:rwg-sat

1. If $X_t = n$, the assignment $a_t$ is $a^*$, which satisfies $F$, so the walk has stopped at the time $t$ or before. If it finds another solution first, it stops earlier, and $\tau$ is only smaller. The proof bounds the time until the walk stops, so either event ends it.
2. For $k = 3$ the factor $(k - 1)^{k-3}$ is $1$, so $1/q = 31 \cdot (\frac{4}{3})^{10} = \frac{32\,505\,856}{59\,049} \approx 550.5$.
:::

::: answer chk:rwg-aldous-broder

1. The vertex $1$ is entered first from $0$, then $3$ from $0$, then $2$ from $3$. The tree has the edges $01$, $03$ and $32$.
2. The tree $F_t$ is made from the walk after the time $t$, and its root is $X_t$. So $F_t$ is a function of $F_{t+1}$ and the earlier vertex $X_t$, and the chain of trees runs from the future to the past.
:::

::: answer chk:rwg-wilson

1. The last visit to $0$ is at the time $4$, and the next vertex is $3$. The last visit to $3$ is at the time $5$, and the next vertex is $4$, the end. So the loop-erasure is $0, 3, 4$.
2. On $C_n$ an edge has $R = 1 \cdot (n - 1)/n$, by the parallel rule for the edge and the path of $n - 1$ edges. The spanning trees of $C_n$ are the $n$ paths that leave out one edge, and $n - 1$ of them contain a given edge.
:::

## Exercises

::: solution exr:rwg-star-stationary
The centre has the degree $s$, each leaf has the degree $1$, and $2m = 2s$. So $\pi(\text{centre}) = \frac{1}{2}$ and $\pi(\text{leaf}) = \frac{1}{2s}$. On the edge from the centre to a leaf $a$, $\pi(\text{centre})P(\text{centre}, a) = \frac{1}{2} \cdot \frac{1}{s}$ and $\pi(a)P(a, \text{centre}) = \frac{1}{2s} \cdot 1$, which agree.
:::

::: solution exr:rwg-star-return
By @prop:rwg-stationary the mean return time to the centre is $1/\pi(\text{centre}) = 2$. Indeed every walk from the centre comes back after exactly $2$ steps. Let $h = H(\text{centre}, b)$. From the centre the walk goes to $b$ with probability $\frac{1}{s}$, and otherwise to another leaf, from which it comes back in one step. So $h = 1 + (1 - \frac{1}{s})(1 + h)$, which gives $h = 2s - 1$. From a leaf $a \ne b$ the first step goes to the centre, so $H(a, b) = 1 + h = 2s$. The tests check these values for $s \le 9$.
:::

::: solution exr:rwg-cube
Put the battery between $u = 000$ and $v = 111$. By symmetry the three vertices at distance $1$ from $u$ have one voltage, and so do the three at distance $2$. Vertices with the same voltage can be joined without a change of the currents. So the network is three groups in series: $3$ edges in parallel, $6$ edges in parallel and $3$ edges in parallel. Thus $R(u, v) = \frac{1}{3} + \frac{1}{6} + \frac{1}{3} = \frac{5}{6}$. The cube has $m = 12$, so $C(u, v) = 2 \cdot 12 \cdot \frac{5}{6} = 20$.
:::

::: solution exr:rwg-path-commute
Number the vertices $0, \dots, N - 1$. By @ex:rwg-path with $n = N - 1$, $H(0, N - 1) = (N - 1)^2$, and by the symmetry $k \mapsto N - 1 - k$ also $H(N - 1, 0) = (N - 1)^2$. So $C = 2(N - 1)^2$. By the series rule, $R(0, N - 1) = N - 1$, and $m = N - 1$, so @thm:rwg-commute-time gives $C = 2(N - 1)(N - 1)$, the same.
:::

::: solution exr:rwg-cycle-hitting
Let $h(j) = j(n - j)$ for $0 \le j \le n$, where $j = n$ is the vertex $0$ again. Then $h(0) = h(n) = 0$, and for $1 \le j \le n - 1$,
$$ 1 + \tfrac{1}{2}\bigl((j - 1)(n - j + 1) + (j + 1)(n - j - 1)\bigr) = 1 + \tfrac{1}{2}\bigl(2j(n - j) - 2\bigr) = h(j) . $$
So $h(j)$ solves the first-step equations for $H(j, 0)$, and by @lem:rwg-maximum it is the solution. The reflection $x \mapsto j - x$ modulo $n$ is an automorphism of $C_n$ that swaps $0$ and $j$, so $H(0, j) = H(j, 0) = j(n - j)$. For $n = 5$ the values for $j = 1, 2, 3, 4$ are $4$, $6$, $6$ and $4$.
:::

::: solution exr:rwg-k4-trees
By Cayley's formula (@thm:cayley-formula), $K_4$ has $4^2 = 16$ spanning trees. Each has $3$ edges, and the $6$ edges play the same role, so each edge lies in $16 \cdot 3/6 = 8$ trees. The share is $\frac{1}{2}$, and $R = \frac{2}{4} = \frac{1}{2}$ by @ex:rwg-complete-resistance.
:::

::: solution exr:rwg-triangle
From $u$, the walk must reach $v$ before it can go on from $v$. More precisely, $\tau_w \le \tau_v + \tau_w \circ \theta_{\tau_v}$, where $\theta_{\tau_v}$ starts the walk again at the time $\tau_v$. By the strong Markov property (@thm:mkv-strong-markov), $H(u, w) \le H(u, v) + H(v, w)$. In the same way, $H(w, u) \le H(w, v) + H(v, u)$. Add the two: $C(u, w) \le C(u, v) + C(v, w)$. Divide by $2m$ and use @thm:rwg-commute-time.
:::

::: solution exr:rwg-foster
Fix $x$. The walk from $x$ makes one step to a uniform neighbour $y$ and then needs $H(y, x)$ steps in the mean. By @prop:rwg-stationary the mean return time is $2m/d(x)$. So
$$ \frac{2m}{d(x)} = 1 + \frac{1}{d(x)}\sum_{y \sim x}H(y, x) , \qquad \text{that is,} \qquad \sum_{y \sim x}H(y, x) = 2m - d(x) . $$
Sum over $x$. The left side becomes the sum of $H(y, x)$ over all ordered pairs of neighbours, and each edge $uv$ gives $H(u, v) + H(v, u) = C(u, v)$. The right side becomes $2mn - 2m$. So $\sum_{uv \in E}C(u, v) = 2m(n - 1)$, and @thm:rwg-commute-time gives $\sum_{uv \in E}R(u, v) = n - 1$. On $C_4$ each edge has $R = \frac{3}{4}$, and $4 \cdot \frac{3}{4} = 3$.
:::

::: solution exr:rwg-cycle-cover
The visited vertices always form an arc, since each new vertex is next to the arc. Let the arc have $k$ vertices, $1 \le k \le n - 1$, with the walk at one end. Number the arc with its two outer neighbours $0, 1, \dots, k + 1$, with the walk at $1$; for $k = n - 1$ the two outer neighbours are the same vertex. Until a new vertex is seen, the walk moves on this path. The mean time to hit $\{0, k + 1\}$ from $a$ is $a(k + 1 - a)$: this function is $0$ at both ends and solves the first-step equations, as in @exr:rwg-cycle-hitting, and @lem:rwg-maximum gives uniqueness. So the next new vertex comes after $k$ steps in the mean, and then the walk stands at an end of an arc of $k + 1$ vertices. By the strong Markov property the cover time is $\sum_{k=1}^{n-1}k = n(n - 1)/2$.
:::

::: solution exr:rwg-asymmetric
On the path $0, \dots, 8$ we have $H(0, 8) = H(8, 0) = 64$ by @ex:rwg-path. In $L(6, 3)$, @eq:rwg-lollipop gives $H(0, 8) = 5 + 3 \cdot 6 \cdot 5 + 9 = 104$. For $H(8, 0)$, the walk first goes from $8$ to the junction $5$, which takes $3^2 = 9$ steps by @ex:rwg-path. Let $h_5 = H(5, 0)$ and let $h_c$ be the time to $0$ from one of $1, \dots, 4$. The time from $6$ to $5$ is $9 - 4 = 5$. First steps give
$$ h_c = 1 + \tfrac{3}{5}h_c + \tfrac{1}{5}h_5 , \qquad h_5 = 1 + \tfrac{4}{6}h_c + \tfrac{1}{6}(5 + h_5) . $$
So $h_c = \frac{5}{2} + \frac{h_5}{2}$, then $h_5 = \frac{7}{2} + \frac{h_5}{2}$, and $h_5 = 7$. Thus $H(8, 0) = 9 + 7 = 16$. The $10$ added edges raise $H(0, 8)$ from $64$ to $104$, and they lower $H(8, 0)$ from $64$ to $16$. The commute time drops from $128$ to $120 = 2 \cdot 18 \cdot \frac{10}{3}$. The tests check all these values.
:::

::: solution exr:rwg-two-sat-stop
The walk stops only at an assignment that satisfies the formula, so it never stops on a formula with no solution. The algorithm runs the walk for at most $r$ blocks of $2n^2$ moves. It returns the assignment if the walk stops, and says "unsatisfiable" after the last block. On a formula with no solution it is always right. Now let the formula be satisfiable. @prop:rwg-two-sat holds for every start and every rule, and a rule may depend on the past. So, given the first $j$ blocks, the walk stops in the next block with probability at least $\frac{1}{2}$, by Markov's inequality $\mathbb{P}(\tau > 2n^2) \le n^2/(2n^2)$. So all $r$ blocks fail with probability at most $2^{-r}$. The test with `rand.NewPCG(2026, 12)`, $n = 20$, $60$ clauses and $4000$ runs found that at most half of the runs from a random start needed more than one block.
:::

::: solution exr:rwg-max-hitting
The program lists the connected graphs with $n \le 8$ vertices up to isomorphism, $11\,117$ of them for $n = 8$, and solves the hitting times exactly. The largest values for $n = 1, \dots, 8$ are $0$, $1$, $4$, $9$, $18$, $31$, $48$ and $73$. In every case only lollipop graphs reach the maximum, with the end of the path as the target. For $n = 4$ both the path and $L(3, 1)$ reach $9$. For $n = 7$ both $L(4, 3)$ and $L(5, 2)$ reach $48$. For all other $n \le 8$ one graph reaches it, for example $L(5, 3)$ with $73$ for $n = 8$. Each value agrees with @eq:rwg-lollipop at the best size of the clique, and $\lfloor (2n + 1)/3\rfloor$ is a best size, as Brightwell and Winkler state.
:::

::: solution exr:rwg-aldous-broder-cycle
Let the walk start at $0$, and suppose that it first steps to $1$; the case of $3$ is the mirror image. The visited set is an arc, and each new vertex is entered from one end of it. The walk at $1$ enters $2$ from $1$ before it enters $3$ from $0$ with probability $\frac{2}{3}$, by gambler's ruin on $3, 0, 1, 2$ from the position $2$.

1. After $\{0, 1, 2\}$, the walk at $2$ enters $3$ from $2$ with probability $\frac{3}{4}$, by gambler's ruin on $3, 0, 1, 2, 3$ from the position $3$. Then $03$ is left out. Otherwise $3$ is entered from $0$, and $23$ is left out.
2. After $\{3, 0, 1\}$, the walk at $3$ enters $2$ from $3$ with probability $\frac{3}{4}$, and then $12$ is left out. Otherwise $2$ is entered from $1$, and $23$ is left out.

Given the first step to $1$, the edge $03$ is left out with probability $\frac{2}{3} \cdot \frac{3}{4} = \frac{1}{2}$, the edge $12$ with $\frac{1}{3} \cdot \frac{3}{4} = \frac{1}{4}$, and $23$ with $\frac{2}{3} \cdot \frac{1}{4} + \frac{1}{3} \cdot \frac{1}{4} = \frac{1}{4}$. Given the first step to $3$, the edge $01$ is left out with probability $\frac{1}{2}$, and $12$ and $23$ each with $\frac{1}{4}$. Averaging, each of the four edges is left out with probability $\frac{1}{4}$, and each tree has the probability $\frac{1}{4} = 1/\tau(C_4)$.
:::

::: solution exr:rwg-wilson-grid
Number the vertices $4i + j$ and use the root $0$. By symmetry the $24$ edges fall into four classes, and the Laplacian gives
$$ R = \tfrac{157}{224} \text{ at the } 8 \text{ edges at a corner}, \quad R = \tfrac{75}{112} \text{ at the } 4 \text{ middle edges of the sides}, $$
$$ R = \tfrac{127}{224} \text{ at the } 8 \text{ edges from the side to the inside}, \quad R = \tfrac{61}{112} \text{ at the } 4 \text{ inner edges} . $$
In $10^5$ runs the share of each edge differs from its $R$ by at most $0.0020$, about the size of the standard error $\sqrt{R(1 - R)/10^5} \approx 0.0016$. The sum is $8 \cdot \frac{157}{224} + 4 \cdot \frac{75}{112} + 8 \cdot \frac{127}{224} + 4 \cdot \frac{61}{112} = 15 = n - 1$, as Foster's theorem says. An edge at a corner has the largest $R$: a corner has only two edges, so a tree must often use both. The inner edges have the smallest $R$, since many other paths join their ends.
:::

::: solution exr:rwg-complete-cover
On $K_n$ every hitting time is $H(u, v) = n - 1$, since the walk hits $v$ at each step with probability $1/(n - 1)$. So $h_{\max} = n - 1$, and part 1 of @thm:rwg-matthews gives $t_{\mathrm{cov}}(u) \le (n - 1)H_{n-1}$. This is the exact cover time of @ex:rwg-complete. The lower bound is $mR_{\max} = \binom{n}{2} \cdot \frac{2}{n} = n - 1$, which is smaller by the factor $H_{n-1} \approx \ln n$. It sees only the time to reach one far vertex, while the walk must reach all of them, and the last ones are found slowly, as in the coupon collector (@prop:coupon-collector).
:::

::: solution exr:rwg-schoening-upper
Let $f(j)$ be the probability that $Y$ from $j$ ever reaches $0$. The process $M_t = (k - 1)^{-Y_t}$ is a martingale, since
$$ \tfrac{1}{k}(k - 1)^{-y+1} + \tfrac{k-1}{k}(k - 1)^{-y-1} = (k - 1)^{-y}\Bigl(\tfrac{k-1}{k} + \tfrac{1}{k}\Bigr) = (k - 1)^{-y} . $$
Let $0 < j < M$ and stop $Y$ at its first visit to $0$ or $M$. This time has a finite mean by @lem:markov-geometric-tail, and $M_t$ is bounded before it, so @thm:mart-optional-stopping gives $a + (1 - a)(k - 1)^{-M} = (k - 1)^{-j}$, where $a$ is the probability to reach $0$ before $M$. Let $M \to \infty$: $a$ grows to $f(j)$, so $f(j) = (k - 1)^{-j}$. In particular $P_j(3n) \le (k - 1)^{-j}$. Averaged over $D_0$ as in the proof, the success probability of $Y$ within $3n$ steps is at most $(k/(2(k - 1)))^n$. So the comparison with $Y$ gives at best $1/q$ of the order $(2(k - 1)/k)^n$, and only the polynomial factor can improve. The tests compute $P_j(3n)$ exactly and check both bounds for $k = 3, 4, 5$ and $n \le 10$.
:::

::: solution exr:rwg-paths
Let $S = \sum_i 1/\ell_i$. Send the flow $(1/\ell_i)/S$ along the path $i$, from $u$ to $v$. Each inner vertex of a path passes on what it gets, and the flows sum to $1$, so this is a unit flow. Since the paths share no edge, the energy is
$$ \sum_{i=1}^k \ell_i\Bigl(\frac{1/\ell_i}{S}\Bigr)^2 = \frac{1}{S^2}\sum_{i=1}^k\frac{1}{\ell_i} = \frac{1}{S} . $$
By @prop:rwg-thomson, $R(u, v) \le 1/S$, and $S \ge k/\ell$ gives $1/S \le \ell/k$. If the graph consists of the paths and they share no inner vertex, then the series and parallel rules give $R(u, v) = 1/S$ exactly. On $C_4$ with opposite corners, $k = 2$ and $\ell_1 = \ell_2 = 2$, so both bounds are $1$, and $R = 1$. For the three paths with $1$, $2$ and $3$ edges, $1/S = 1/(1 + \frac{1}{2} + \frac{1}{3}) = \frac{6}{11}$, which is the resistance, and $\ell/k = 1$.
:::

::: solution exr:rwg-recurrence
1. Until the walk on $\mathbb{Z}^d$ reaches the distance $N$, it moves as the walk on $B_N$ until $z$. So $p_N$ is the probability that the walk on $B_N$ from $0$ hits $z$ before it returns to $0$. This is the number $p$ of @prop:rwg-green, $1/(d(0)R_N)$, and $d(0) = 2d$.
2. A point at the distance $k \ge 1$ has $3$ edges outward if it is on an axis and $2$ otherwise. There are $4$ points on the axes and $4k - 4$ others, so $\lvert\Pi_k\rvert = 12 + 2(4k - 4) = 8k + 4$, and $\lvert\Pi_0\rvert = 4$. Let $i$ be the unit current from $0$ to $z$. Each step changes the distance by $1$, so $\Pi_k$ holds all edges out of the ball of radius $k$, and the current through it sums to $1$, the sum of the divergences inside. By Cauchy and Schwarz, $1 \le (\sum_{\Pi_k}\lvert i(e)\rvert)^2 \le \lvert\Pi_k\rvert\sum_{\Pi_k}i(e)^2$. The sets $\Pi_k$ are disjoint, so @eq:rwg-energy gives
$$ R_N = \mathcal{E}(i) \ge \sum_{k=0}^{N-1}\frac{1}{8k + 4} \ge \frac{1}{8}\sum_{k=0}^{N-1}\frac{1}{k + 1} = \frac{H_N}{8} , $$
which tends to $\infty$. A return to $0$ happens at a finite time, so the walk returns with probability $\lim_N(1 - p_N) = 1 - \lim_N 1/(4R_N) = 1$.
3. Write $\theta$ for the flow. A point $(a, b, c)$ at the level $n = a + b + c \ge 1$ gets $2a/(n(n + 1)(n + 2))$ from $(a - 1, b, c)$ and the like from the other two directions, together $2n/(n(n + 1)(n + 2)) = 2/((n + 1)(n + 2))$. It sends $2(a + 1 + b + 1 + c + 1)/((n + 1)(n + 2)(n + 3))$, the same amount. The origin sends $3 \cdot \frac{2}{6} = 1$. The flow from the level $N - 1$ enters $z$. So $\theta$ is a unit flow from $0$ to $z$. Between the levels $n$ and $n + 1$ the flow sums to $1$, and each value is at most $2(n + 1)/((n + 1)(n + 2)(n + 3)) = 2/((n + 2)(n + 3))$. So the energy there is at most $\max\theta \cdot \sum\theta = 2/((n + 2)(n + 3))$. The sum telescopes:
$$ \mathcal{E}(\theta) \le \sum_{n=0}^{N-1}2\Bigl(\frac{1}{n + 2} - \frac{1}{n + 3}\Bigr) = 2\Bigl(\frac{1}{2} - \frac{1}{N + 2}\Bigr) = \frac{N}{N + 2} < 1 . $$
By @prop:rwg-thomson, $R_N < 1$, so $p_N > \frac{1}{6}$ for every $N$. As in part 2, the walk returns with probability $\lim_N(1 - p_N) \le \frac{5}{6}$.

Doyle and Snell give these arguments with the shorting law of Nash-Williams and a flow in the octant [@doylesnell1984]. The tests check the counts $8k + 4$ for $k \le 30$, and the node law, the bounds and the telescoping sum of part 3 for $N \le 26$.
:::

::: solution exr:rwg-lean
Both sides are polynomials in $n$ and $k$, so `ring` proves both statements. Our test machine checked this proof with the Mathlib of the handbook.

```lean
import Mathlib

theorem path_hitting_step (n k : ℚ) :
    n ^ 2 - k ^ 2 = 1 + ((n ^ 2 - (k - 1) ^ 2) + (n ^ 2 - (k + 1) ^ 2)) / 2 := by
  ring

theorem path_hitting_end (n : ℚ) :
    n ^ 2 - 0 ^ 2 = 1 + (n ^ 2 - 1 ^ 2) := by
  ring
```
:::
