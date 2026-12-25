---
title: Exercises
---

::: exercise exr:shea-ball {level=1}
For a real number $R > 0$ let $A$ be the set of all $(x, y, z) \in \mathbb{Z}^3$ with $x^2 + y^2 + z^2 \le R^2$.

1. Take $R^2 = 2$ and then $R^2 = 3$. Count the points of $A$ and of its three shadows, and compute the bound $\sqrt{|A_{12}| \, |A_{13}| \, |A_{23}|}$.
2. Let $R \to \infty$. Show that $|A|$ divided by the bound tends to $\frac4{3 \sqrt\pi} = 0.752$.
:::

::: exercise exr:shea-equal-bits {level=1}
Let $X_1 = X_2 = X_3$ be one fair bit, written three times.

1. Compute both sides of @eq:shea-han, and the numbers $h_k$ and $g_k$ for $k = 1, 2, 3$.
2. For which laws of three variables does @eq:shea-han hold with equality?
:::

::: exercise exr:shea-family {level=1}
Five variables have $H(X_1, X_2, X_3) \le 3$, $H(X_3, X_4, X_5) \le 3$, $H(X_1, X_4) \le 2$ and $H(X_2, X_5) \le 2$.

1. Bound $H(X_1, \ldots, X_5)$ with @thm:shea-shearer. Is the bound attained?
2. Now the condition on $(X_2, X_5)$ is dropped. Find the best bound from @cor:shea-weighted, and variables that attain it.
:::

::: exercise exr:shea-hundred-edges {level=1}
A graph has 100 edges. Which bound does @prop:shea-triangles give for its triangles? Find a graph with 100 edges and at least 400 triangles.
:::

::: exercise exr:shea-loomis-whitney {level=2}
Let $A \subset \mathbb{Z}^d$ be finite and not empty.

1. Show that a box $A = I_1 \times \cdots \times I_d$ gives equality in @eq:shea-loomis-whitney.
2. Replace each point of $A$ by a unit cell. A face of a cell is *free* if there is no other cell of $A$ on its other side. Show that there are at least $2 d \, |A|^{(d-1)/d}$ free faces.
3. What is the smallest number of free faces for 27 cells in dimension 3?
:::

::: exercise exr:shea-three-sums {level=2}
Let $A$, $B$ and $C$ be finite sets in an abelian group, not empty. Write $A + B$ for the set of all sums $a + b$, and $A + B + C$ for the set of all sums $a + b + c$.

1. Prove that $|A + B + C|^2 \le |A + B| \, |A + C| \, |B + C|$. Put each of the three sets in a fixed order. For each $s \in A + B + C$ take the triple $(a, b, c)$ with the sum $s$ that comes first, where first $a$, then $b$ and then $c$ is compared. Look at the projections of the set of these triples.
2. Find sets with 2, 3 and 4 elements for which equality holds.
:::

::: exercise exr:shea-dual {level=2}
Let $S_1, \ldots, S_m \subseteq [n]$, and let each $i \in [n]$ lie in *at most* $t$ of these sets.

1. Prove that $\sum_{j=1}^m H(X_{S_j} \mid X_{[n] \setminus S_j}) \le t \, H(X_1, \ldots, X_n)$.
2. Check it for two fair bits and their sum modulo 2, with the three pairs.
3. Deduce $g_k \le g_n$ for each $k$, without @thm:shea-han-averages.
:::

::: exercise exr:shea-cube-boundary {level=2}
In the cube graph on $\{0, 1\}^n$ two words are adjacent if they differ at exactly one place. Let $A \subseteq \{0, 1\}^n$ be not empty, and let $\partial A$ be the set of the edges between $A$ and its complement.

1. Prove that $|\partial A| \ge |A| \log \frac{2^n}{|A|}$. Use a uniform word $X$ from $A$ and the numbers $H(X_i \mid X_{\setminus i})$.
2. Fix the bits at some places, and let $A$ be the set of all words with these bits. Show that equality holds.
:::

::: exercise exr:shea-triangle-families {level=2}
Let $n \ge 3$, and let $\mathcal{F}$ be a set of graphs on the vertices $1, \ldots, n$, seen as sets of edges. Suppose that $G \cap G'$ contains a triangle for all $G, G' \in \mathcal{F}$.

1. Split the vertices into two parts whose sizes differ by at most 1, and let $E_0$ be the set of all pairs inside the parts. Show that the sets $G \cap E_0$ with $G \in \mathcal{F}$ are at most $2^{|E_0| - 1}$ different sets.
2. Use all such splits and @cor:shea-projections to prove $|\mathcal{F}| \le 2^{\binom n2 - 2}$.
3. Find a family $\mathcal{F}$ with $2^{\binom n2 - 3}$ graphs.
:::

::: exercise exr:shea-derangements {level=2}
1. Show that $K_{n,n}$ gives equality in @thm:shea-bregman.
2. Remove a perfect matching from $K_{n,n}$, for $n \ge 2$. How many perfect matchings has the rest? Compare with the bound for $n = 4$.
3. Show that the number in part 2 divided by the bound tends to 1 for $n \to \infty$.
:::

::: exercise exr:shea-four-cycles {level=2}
1. Show that a graph with $m \ge 1$ edges has at most $\frac{m^2}2$ cycles of length 4, with @thm:shea-friedgut-kahn.
2. Compare with $K_n$ for $n \to \infty$.
3. Prove the better bound $\frac{m (m-1)}2$ without entropy, by the pairs of opposite edges.
:::

::: exercise exr:shea-sum-entropy {level=2}
Let $X$ and $Y$ have finitely many values in an abelian group. They need not be independent.

1. Show that $H(X + Y) \le H(X) + H(Y)$. When does equality hold?
2. Show by an example that $H(X + Y) \ge H(X)$ can fail.
3. Let $X$ and $Y$ be independent. Show that $H(X + Y) = H(X)$ holds exactly if the law $p$ of $X$ has $p(x + y - y') = p(x)$ for all $x$ and all values $y, y'$ of $Y$ with positive chances.
:::

::: exercise exr:shea-paths {level=3}
Let $G$ be a graph with $n$ vertices and $m \ge 1$ edges. A *walk* with $k$ steps is a list $(x_0, \ldots, x_k)$ of vertices in which $x_{i-1}$ and $x_i$ are always adjacent.

1. Prove that $G$ has at least $\frac{8 m^3}{n^2}$ walks with 3 steps. Begin with a uniform random pair of adjacent vertices $(X_1, X_2)$, and choose $X_0$ and $X_3$ as random neighbours of $X_1$ and $X_2$.
2. Generalize to $k \ge 1$ steps, and show that a graph with equal degrees attains your bound.
3. Let $G$ be the path with 4 vertices. Compute the number of walks with 3 steps, the lower bound, and the upper bound from @thm:shea-friedgut-kahn.
:::

::: exercise exr:shea-kahn-weights {level=3}
Let $G$ be as in @thm:shea-kahn, and let $\lambda > 0$. Prove that
$$ \sum_I \lambda^{|I|} \le \left( 2 (1 + \lambda)^d - 1 \right)^{N/(2d)} , $$
where the sum runs over all independent sets $I$ of $G$. Show that disjoint copies of $K_{d,d}$ give equality. Choose $I$ with a chance proportional to $\lambda^{|I|}$.
:::

::: exercise exr:shea-latin {level=3}
A *Latin square* of order $n$ is a table with $n$ rows and $n$ columns such that each of the numbers $1, \ldots, n$ occurs once in each row and once in each column. Let $L_n$ be the number of these squares.

1. Fill the table row by row, and show with @thm:shea-bregman that $L_n \le \prod_{r=1}^n (r!)^{n/r}$. Compare with $L_4 = 576$.
2. Deduce that $\frac{\ln L_n}{n^2} \le \ln n - 2 + \delta_n$ with $\delta_n \to 0$. So each of the $n^2$ places has on average at most about $\frac n{e^2}$ choices.
:::

::: exercise exr:shea-zhao {level=4 source=zhao2010}
Let $G$ be a graph with $N$ vertices in which each vertex has the degree $d \ge 1$. The graph $G \times K_2$ has two copies $v_1$ and $v_2$ of each vertex $v$ of $G$. The edges are $u_1 v_2$ and $u_2 v_1$ for each edge $uv$ of $G$.

1. Show that $G \times K_2$ satisfies the conditions of @thm:shea-kahn.
2. Let $P$ and $Q$ be independent sets of $G$, and $W = P \cup Q$. Show that $W$ can be split into two independent sets of $G$.
3. For each set $W$ that can be split, fix one split $W = W_1 \cup W_2$. Let $P' = (P \cap W_1) \cup (Q \cap W_2)$ and $Q' = (Q \cap W_1) \cup (P \cap W_2)$. Show that the copies $v_1$ of $v \in P'$ and $v_2$ of $v \in Q'$ form an independent set of $G \times K_2$, and that $(P, Q)$ can be found from it.
4. Conclude that $i(G)^2 \le i(G \times K_2)$, and prove @thm:shea-zhao.
:::

::: exercise exr:shea-cubic-list {level=3 compute=true}
List all bipartite graphs with at most 12 vertices in which each vertex has the degree 3, one graph from each class of isomorphic graphs.

1. How many classes are there for 6, 8, 10 and 12 vertices?
2. Which numbers of independent sets occur? Compare the largest one with @thm:shea-kahn.
:::

::: exercise exr:shea-lean-projections {level=3 lean=true}
Prove $|A|^2 \le |A_{12}| \, |A_{13}| \, |A_{23}|$ in Lean, without entropy. Let $c(b)$ be the number of points of $A$ above $b \in A_{12}$. The inequality of Cauchy and Schwarz (`sq_sum_le_card_mul_sum_sq`) gives $|A|^2 \le |A_{12}| \sum_b c(b)^2$. The sum counts the pairs of points with the same shadow. Find an injective map from these pairs to $A_{13} \times A_{23}$.

```lean
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

open Finset

theorem card_sq_le_projections {α β γ : Type*} [DecidableEq α] [DecidableEq β]
    [DecidableEq γ] (A : Finset (α × β × γ)) :
    A.card ^ 2 ≤ (A.image fun p => (p.1, p.2.1)).card *
      (A.image fun p => (p.1, p.2.2)).card *
      (A.image fun p => (p.2.1, p.2.2)).card := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Show with sugar cubes why a set of cells with the shadows 4, 6 and 9 cannot have 15 cells. Which step needs entropy, and which step can one see?
- **Discuss.** Three tables with 1000 rows each are joined, as in @ex:shea-tables. The bound is 31,622 rows, but a real result is often much shorter. What do real tables have that the worst case does not have?
- **Project.** Take a table with many columns, for example the answers of a public survey. Compute $h_1, \ldots, h_6$ for 6 of the questions. What does the fall from $h_1$ to $h_6$ say about the questions?
