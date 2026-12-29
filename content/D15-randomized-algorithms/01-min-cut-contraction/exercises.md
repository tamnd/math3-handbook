---
title: Exercises
---

::: exercise exr:mcut-cycle-four {level=1}
Run @alg:mcut-contract by hand on the cycle $C_4$ with the vertices $1, 2, 3, 4$ and the edges $12$, $23$, $34$ and $41$. Show that each run returns a minimum cut. List the 6 minimum cuts by one side of each, and find the probability of each.
:::

::: exercise exr:mcut-tree {level=1}
Let $T$ be a tree with $n \ge 2$ vertices. Show that $\lambda(T) = 1$ and that $T$ has exactly $n - 1$ minimum cuts. Show that each run of @alg:mcut-contract on $T$ returns a minimum cut, and use @prop:mcut-kruskal to show that each of them comes out with probability $1/(n - 1)$.
:::

::: exercise exr:mcut-complete {level=1}
Show that the complete graph $K_n$ has $\lambda(K_n) = n - 1$, and that it has exactly $n$ minimum cuts for $n \ge 3$. How many does $K_2$ have? Compare with the bound of @cor:mcut-count.
:::

::: exercise exr:mcut-runs-fifty {level=1}
A connected graph has 50 vertices. How many runs of @alg:mcut-contract does the bound of @prop:mcut-amplify ask for, so that the smallest cut found is a minimum cut with probability at least $1 - 10^{-6}$? How many runs does the exact form $(1 - 1/\binom{50}{2})^k \le 10^{-6}$ ask for?
:::

::: exercise exr:mcut-stop-time {level=1}
A Las Vegas algorithm has the mean running time $\tau$ on an input. It is stopped with the answer "fail" when it has run for $c\tau$ steps without an answer, for a number $c > 0$. Show that it fails with probability at most $1/c$. Which value of $c$ gives @prop:mcut-stop-early?
:::

::: exercise exr:mcut-product {level=2}

1. Prove by induction on $n$ that $\prod_{i=3}^{n} (1 - 2/i) = 2/(n(n - 1))$ for $n \ge 2$, where the empty product for $n = 2$ is 1.
2. Prove that $\prod_{i=r+1}^{n} (1 - r/i) = 1/\binom{n}{r}$ for integers $1 \le r \le n$.
:::

::: exercise exr:mcut-st-cut {level=2}
The proof of @thm:mcut-karger does not work for a minimum cut between two given vertices $s$ and $t$. Let $G = K_{2, n-2}$ with $n \ge 4$, with $s$ and $t$ as the two vertices of the small side.

1. Show that the cut with the side $\{s\}$ is a minimum $s$-$t$ cut of $G$, with $n - 2$ edges, and find $\lambda(G)$.
2. Show that @alg:mcut-contract returns this cut with probability exactly $1/\binom{2n-4}{n-2}$, and show that this is less than $2^{-(n-2)}$.
3. Which step of the proof of @thm:mcut-karger fails?
:::

::: exercise exr:mcut-six-vertices {level=2}
The cycle $C_6$ has $\binom{6}{2} = 15$ minimum cuts, the bound of @cor:mcut-count. Find another connected simple graph with 6 vertices and 15 minimum cuts, or show that none exists. You may use a program. How many minimum cuts does the multigraph have that is $C_6$ with each edge doubled?
:::

::: exercise exr:mcut-ks-recurrence {level=2}
Let $q_0 = 1/15$ and $q_{h+1} = q_h - q_h^2/4$, as in the proof of @thm:mcut-karger-stein, and let $z_h = 4/q_h - 1$.

1. Show that $z_{h+1} = z_h + 1 + 1/z_h$, and that $h + 59 \le z_h \le h + 59 + h/59$.
2. Show that the depth $D$ of the tree of calls satisfies $D \ge 2\log_2 (n/6)$.
3. Conclude that $q_D \log_2 n \to 2$ as $n \to \infty$.
:::

::: exercise exr:mcut-bridge-exact {level=2 compute=true}
For the two copies of $K_4$ joined by a bridge in @fig:mcut-bridge, compute the exact probability that @alg:mcut-contract returns the bridge. Keep a table of the partitions of the vertices into groups that the run can reach, with their probabilities, and go from $k$ groups to $k - 1$ groups. Check that you get $6571/15015$.
:::

::: exercise exr:mcut-weighted {level=2}
Let $G$ be a connected graph with a weight $w(e) > 0$ on each edge. The size of a cut is the sum of the weights of its edges, and $\lambda_w(G)$ is the least size. Change line 3 of @alg:mcut-contract so that it picks each edge $e$ with probability $w(e)/W$, where $W$ is the sum of the weights of the edges left. A contraction keeps the weights of the edges. Show that a fixed minimum cut comes out with probability at least $2/(n(n - 1))$.
:::

::: exercise exr:mcut-cycle-near {level=2}
Let $n \ge 3$. Count the cuts of the cycle $C_n$ with at most $3k/2$ edges, where $k = \lambda(C_n) = 2$. Compare the count with the bounds $3\binom{n}{3}$ and $n^3$ of @prop:mcut-near-minimum for $\alpha = 3/2$.
:::

::: exercise exr:mcut-kruskal-ties {level=3}
Give each of the $m$ edges of a connected multigraph $G$ a weight drawn uniformly from $\{1, 2, \dots, K\}$, independently for all edges. Sort the edges by weight and run the algorithm of Kruskal to two trees.

1. Suppose that edges with equal weights are put in an independent uniformly random order. Show that the edges are then in a uniformly random order, so that @prop:mcut-kruskal applies.
2. Suppose instead that edges with equal weights stay in a fixed order. Show that the run returns a fixed minimum cut with probability at least $2/(n(n - 1)) - \binom{m}{2}/K$.
3. Show by an example that the law of the cut can differ from that of @alg:mcut-contract in part 2.
:::

::: exercise exr:mcut-any-alpha {level=3}
Let $G$ be a connected multigraph with $n \ge 2$ vertices, and let $\alpha \ge 1$ be any real number. Let $r = \lceil 2\alpha \rceil$. Show that $G$ has fewer than $n^{2\alpha}$ $\alpha$-minimum cuts. Use these steps.

1. For $0 < \theta \le 1$ and $0 \le y \le 1$, show that $(1 - y)^\theta \le 1 - \theta y$.
2. For $r \le n$, show that a fixed $\alpha$-minimum cut survives the contraction to $r$ vertices with probability at least $\binom{n}{r}^{-2\alpha/r}$.
3. Show that $2^{r-1} - 1 < (r!)^{(r-1)/r}$ for each $r \ge 2$, and finish the proof as in @prop:mcut-near-minimum. Do not forget the case $r > n$.
:::

::: exercise exr:mcut-matrix {level=3}
Keep a multigraph with the vertices $1, \dots, n$ as an $n \times n$ table $M$, where $M[u][v]$ is the number of edges between $u$ and $v$, with the degrees $\deg(u)$ and the number $m$ of edges.

1. Show that the following picks each edge with probability $1/m$: pick $u$ with probability $\deg(u)/(2m)$, and then $v$ with probability $M[u][v]/\deg(u)$.
2. Show that each pick takes $O(n)$ steps, and that the contraction of $uv$ can update $M$, the degrees and $m$ in $O(n)$ steps.
3. Conclude that a run of @alg:mcut-contract takes $O(n^2)$ steps, and that the contraction from $n$ to $t$ vertices in @alg:mcut-karger-stein does too.
:::

::: exercise exr:mcut-sampling {level=4 source=karger1999}
Let $G$ be a connected multigraph with $n \ge 2$ vertices and $\lambda(G) = k$, and let $0 < \varepsilon \le 1$. Keep each edge with probability $p$, independently. For a cut $C$ let $X_C$ be the number of kept edges in $C$. Show that if $pk \ge 24 \ln n/\varepsilon^2$, then with probability at least $1 - 4/n^2$ we have $|X_C - p|C|| \le \varepsilon p|C|$ for all cuts $C$ at once. Use these steps.

1. Use the bounds $\mathbb{P}(X \ge (1 + \varepsilon)\mu) \le e^{-\varepsilon^2\mu/3}$ and $\mathbb{P}(X \le (1 - \varepsilon)\mu) \le e^{-\varepsilon^2\mu/2}$ for a sum $X$ of independent coins with mean $\mu$. They follow from @thm:chernoff-bound, and Chapter 2 proves them. Bound the failure for one cut.
2. Put each cut with more than $(r - 1)k/2$ and at most $rk/2$ edges in the group $r$, for $r = 2, 3, \dots$. Bound the number of cuts in the group $r$ by @prop:mcut-near-minimum.
3. Add the failures with @thm:union-bound.
:::

::: exercise exr:mcut-lean-product {level=2 lean=true}
In Lean, prove @exr:mcut-product, part 1, in $\mathbb{Q}$.

```lean
theorem prod_one_sub_two_div (n : ℕ) (hn : 2 ≤ n) :
    ∏ i ∈ Finset.Icc 3 n, (1 - 2 / (i : ℚ)) = 2 / ((n : ℚ) * (n - 1)) := by
  sorry
```
:::

## Talk about it

- Explain to a friend why a random edge rarely lies in a minimum cut. Use the degrees of the vertices, and the graph of @fig:mcut-bridge as the example.
- Las Vegas or Monte Carlo: which kind would you choose for a program that runs a bank, and which for a program that plans the route of a delivery van? Discuss what a wrong answer and a late answer cost in each case.
- @pit:mcut-merge says to keep the parallel edges. Find a friend who has not read this chapter, play the game of Section 1.1 on $K_4$ with both rules, and see who wins more often.
- *Teach it.* Explain at a blackboard why the algorithm of Karger and Stein branches at about $n/\sqrt{2}$ vertices. Draw @fig:mcut-survive, mark where the product reaches $1/2$, and then draw the first two levels of @fig:mcut-recursion.
- Project: Write a program that runs @alg:mcut-contract on random graphs with 20 vertices, in which each edge is present with probability $1/2$, and keep the connected ones. Measure the fraction of runs that find a minimum cut, check it against a flow program, and compare it with the bound $1/190$.
