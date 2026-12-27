---
title: Exercises
---

::: exercise exr:inap-half-cut {level=1}
Take the vertices of a graph without loops in some order. Put each vertex on the side where it cuts at least half of its edges to earlier vertices. (a) Show that the cut has at least half of all edges. (b) Find a graph with a largest cut of $4$ edges, an order and a choice at each tie for which the rule cuts only $2$.
:::

::: exercise exr:inap-vertex-cover-two {level=1}
Take edges of a graph one after the other, as long as an edge is left that has no common end with an earlier one. Output both ends of all chosen edges. Show that this is a vertex cover with at most twice the least number of vertices, and find graphs for which the factor is exactly $2$.
:::

::: exercise exr:inap-random-assignment {level=1}
Each of $m$ clauses has exactly three literals on different variables. (a) Show that a random assignment satisfies $\frac78 m$ clauses on average. (b) Give an algorithm without random bits that satisfies at least $\frac78 m$ clauses in polynomial time. (c) Conclude that such a formula with $m \leq 7$ is satisfiable.
:::

::: exercise exr:inap-subset-sum {level=1}
Let $a_1, \dots, a_n$ and $B$ be positive integers. Find a set of indices whose sum is as large as possible, but at most $B$. (a) Show that this has a scheme with a time polynomial in the input length and in $1/\varepsilon$. (b) For which $\varepsilon$ is the answer exact? Why does this not show $\mathrm{P} = \mathrm{NP}$?
:::

::: exercise exr:inap-metric-tsp {level=2}
Let the distances be symmetric, at least $0$, and let them satisfy the triangle inequality, with $n \geq 3$ cities. (a) Find a tour of at most twice the least length from a [[minimum-spanning-tree|minimum spanning tree]]. (b) Improve the ratio to $\frac32$. (Hint: let $D$ be the set of the cities with odd degree in the tree. Add a perfect matching of least length on $D$, which is found in polynomial time [@edmonds1965a].)
:::

::: exercise exr:inap-small-values {level=2}
Let $P$ be a maximization problem with integer values and $\mathrm{opt}(x) \leq p(|x|)$ for a polynomial $p$. Assume that an algorithm with a time polynomial in $|x|$ and in $1/\varepsilon$ is a scheme for $P$. Show that the optimum is found exactly in polynomial time. What follows for the largest independent set? Why does the argument fail for knapsack?
:::

::: exercise exr:inap-compose {level=2}
Let $P$ L-reduce to $Q$ with the constants $\alpha_1$, $\beta_1$, and let $Q$ L-reduce to $R$ with $\alpha_2$, $\beta_2$. Show that $P$ L-reduces to $R$ with the constants $\alpha_1 \alpha_2$ and $\beta_1 \beta_2$.
:::

::: exercise exr:inap-clique-product {level=2}
The graph $G^{(k)}$ has the lists of $k$ vertices of $G$ as vertices. Two different lists are joined if in each place the entries are equal or joined in $G$. Let $\omega$ be the size of a largest clique. (a) Show that $\omega(G^{(k)}) = \omega(G)^k$. (b) An approximation algorithm for the largest clique has the constant ratio $\rho$ with $0 < \rho < 1$. Show that the problem then has a scheme.
:::

::: exercise exr:inap-sqrt-colours {level=2}
A graph with $n$ vertices has a proper colouring with three colours, but we do not know it. Find in polynomial time a proper colouring with at most $3 \lceil \sqrt n \, \rceil$ colours. (Hint: the neighbours of one vertex can be coloured with two colours.)
:::

::: exercise exr:inap-greedy-cover {level=2}
Take $2$ rows with $2^k - 1$ points each, $k \geq 2$. Divide the columns into blocks with $2^{k-1}, \dots, 2, 1$ columns. The sets are the two rows and the $k$ blocks. Show that the greedy rule takes $k$ sets, although $2$ are enough. Compare the ratio with $\ln n$ for the number $n$ of points.
:::

::: exercise exr:inap-label-trivial {level=2}
Find in polynomial time, for each label cover instance, a labelling that satisfies at least the part $1/|\Sigma_V|$ of the edges. What does this say about the alphabets in @cor:inap-label-cover?
:::

::: exercise exr:inap-full-program {level=2}
Let all weights be positive. (a) Show that $\mathrm{sdp}(G) = w(E)$ holds if and only if the graph has two sides, that is, some cut has all edges. (b) Unit vectors give the program a value of at least $(1 - \varepsilon) w(E)$. Show that the random plane cuts at least $(1 - \sqrt\varepsilon) w(E)$ on average. (Hint: $\sin t \geq \frac{2t}{\pi}$ for $0 \leq t \leq \frac\pi2$.)
:::

::: exercise exr:inap-unique-perfect {level=2}
Let $\Gamma$ be a unique game with $k$ labels. Decide in polynomial time if $\mathrm{val}(\Gamma) = 1$, and find a labelling that satisfies all edges if there is one. The graph need not be connected.
:::

::: exercise exr:inap-max-two-sat {level=3}
In MAX-2SAT each clause has one or two literals on different variables. Show that MAX-2SAT is APX-hard. (Hint: replace $a \vee b \vee c$ by the ten clauses $a$, $b$, $c$, $w$, $\bar a \vee \bar b$, $\bar b \vee \bar c$, $\bar c \vee \bar a$, $a \vee \bar w$, $b \vee \bar w$, $c \vee \bar w$ with a new variable $w$.)
:::

::: exercise exr:inap-steiner {level=3}
Given are a graph with edge lengths and a set of vertices, the *terminals*. A Steiner tree is a tree in the graph that contains all terminals, and we want one of least length. Show that this problem is APX-hard, even if all lengths are $1$. (Hint: start with a vertex cover problem of bounded degree. The terminals are the old edges. Join each of them with its two ends, and join all old vertices with each other.)
:::

::: exercise exr:inap-two-sat-vectors {level=4}
Find an approximation algorithm with random bits for MAX-2SAT whose mean value is at least $0.878\,\mathrm{opt}$. Use a unit vector $v_i$ for each variable and one more vector $v_0$ for the value "true". Assume that your program can be solved as in @eq:inap-accuracy, with the number $m$ of clauses in place of $w(E)$. (Hint: write the value of a clause as a sum of terms $\frac{1 \pm \langle v_i, v_j \rangle}{2}$ with positive factors.)
:::

::: exercise exr:inap-descent {level=2 compute=true}
Use `Vectors` and `Round` for the cycles with $3$, $5$, $7$ and $9$ vertices, the complete graphs with $4$, $5$ and $6$ vertices and the Petersen graph. (a) Compare the value of the vectors with the bound @eq:inap-eigenvalue-bound. (b) Find the largest cut by a full search, and compute the quotient. (c) Which mean do $10\,000$ random planes give?
:::

::: exercise exr:inap-lean-cut {level=2 lean=true}
Prove in Lean that each graph without loops has a cut with at least half of its edges. The set $E$ has pairs of vertices, and $s$ gives each vertex a side.

```lean
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

open Finset

theorem exists_large_cut {n : ℕ} (E : Finset (Fin n × Fin n)) (h : ∀ e ∈ E, e.1 ≠ e.2) :
    ∃ s : Fin n → Bool, E.card ≤ 2 * (E.filter fun e => s e.1 ≠ s e.2).card := by
  sorry
```
:::
