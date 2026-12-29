---
title: Exercises
---

::: exercise exr:lnx-small {level=1}
Let $V$ be the poset with $a < b$ and $a < c$ only. List the linear extensions of $V$ and of the poset with $b < a$ and $c < a$ only. Then use @prop:lnx-sums to compute $e(2 + 1 + 1)$ and $e(B_2 + 1)$.
:::

::: exercise exr:lnx-dual {level=1}
The dual $P^*$ of a poset $P$ has the same elements, with $x \le y$ in $P^*$ exactly when $y \le x$ in $P$. Show that reversing a list maps the linear extensions of $P$ onto those of $P^*$. Deduce that $e(P^*) = e(P)$, that $p(x, y)$ in $P^*$ equals $p(y, x)$ in $P$, and that $\delta(P^*) = \delta(P)$. Then show that $e(P) = n! / \prod_{x \in P} \lvert \{y : y \ge x\} \rvert$ when each element of $P$ covers at most one element.
:::

::: exercise exr:lnx-zigzag {level=1}
The fence with five elements has $a < b$, $c < b$, $c < d$ and $e < d$ only. Use @eq:lnx-last once, and then @prop:lnx-sums, to show that it has $16$ linear extensions.
:::

::: exercise exr:lnx-omega-small {level=1}
(a) For a chain with $n$ elements, show that $c_k = \binom{n - 1}{k - 1}$ in @thm:lnx-order-polynomial. Check that @eq:lnx-omega-sum then gives $\binom{m + n - 1}{n}$. (b) For the poset $V$ of @exr:lnx-small, show that $\Omega(V, m) = 1^2 + 2^2 + \dots + m^2 = m (m + 1)(2m + 1)/6$. Read $e(V)$ from the leading coefficient.
:::

::: exercise exr:lnx-chain-point {level=1}
Let $n \ge 1$, and let $P$ be a chain $a_1 < \dots < a_n$ and one more element $c$ that is incomparable to all $a_i$. Show that $p(c, a_i) = i/(n + 1)$. Deduce that $\delta(P) = \lfloor (n + 1)/2 \rfloor / (n + 1)$, and that $\delta(P) \ge 1/3$ with equality only for $n = 2$.
:::

::: exercise exr:lnx-grid-three {level=2}
Let $P$ be the nine pairs $(i, j)$ with $1 \le i, j \le 3$, with $(i, j) \le (i', j')$ when $i \le i'$ and $j \le j'$. Show that a down-set is given by three numbers $3 \ge \lambda_1 \ge \lambda_2 \ge \lambda_3 \ge 0$, where row $i$ contains the pairs $(i, 1), \dots, (i, \lambda_i)$. Show that there are $20$ down-sets. Fill the table of @alg:lnx-count by hand and show that $e(P) = 42$.
:::

::: exercise exr:lnx-disjoint-union {level=2}
(a) Let $P_1, \dots, P_k$ be finite posets with $n_1, \dots, n_k$ elements, and let $n = n_1 + \dots + n_k$. Show that $e(P_1 + \dots + P_k) = \frac{n!}{n_1! \cdots n_k!} \, e(P_1) \cdots e(P_k)$. (b) Show that $F(P + Q) = \binom{k + m}{k} F(P) \, F(Q)$ for posets with $k$ and $m$ elements. So if $e = F$ holds for $P$ and for $Q$, it holds for $P + Q$. (c) Compute $e(2 + 2 + 2)$.
:::

::: exercise exr:lnx-binary-15 {level=2}
Let $T$ be the complete binary tree with $15$ nodes and four levels, as a poset with the root as the greatest element. Show that $e(T) = 21964800$.
:::

::: exercise exr:lnx-strict-chains {level=2}
Let $P$ be a finite poset and $k \ge 1$. (a) Show that the order-preserving maps from $P$ onto $[k]$ correspond one to one to the chains of down-sets $\varnothing = D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_k = P$. (b) For $k = n$, show that each step adds one element, and deduce $c_n = e(P)$ again. (c) Show that $c_2 = 2^n - 2$ for an antichain with $n$ elements, and that $c_2 = 4$ for $2 + 1$.
:::

::: exercise exr:lnx-omega-ordinal {level=2}
Let $A_k$ be an antichain with $k$ elements. Show that
$$ \Omega(A_k \oplus A_l, m) = \sum_{t=1}^{m} \bigl( t^k - (t - 1)^k \bigr) (m - t + 1)^l . $$
Use the largest value $t$ on $A_k$. Check the formula for $k = l = 1$, and for $k = l = 2$ and $m = 2$ by a list of the maps. What is $e(A_k \oplus A_l)$?
:::

::: exercise exr:lnx-compute-delta {level=2 compute=true}
Write a program that computes $\delta(P)$ for all posets with at most five elements. You may use the functions `Count` and `Delta` of `examples/D13/linext`, or write your own. Check the lists of values in @sec:lnx-balance. Find a poset with five elements and $\delta(P) = 4/11$.
:::

::: exercise exr:lnx-swap-graph-antichain {level=2}
Let $P$ be an antichain with $n$ elements. Join two linear extensions by an edge when one comes from the other by one swap of neighbours. Show that each vertex has $n - 1$ neighbours, that the distance of two orders is the number of pairs in different order, and that the largest distance is $\binom{n}{2}$. Show that the graph is bipartite. Draw it for $n = 3$.
:::

::: exercise exr:lnx-sums-of-two-one {level=3}
(a) Let $P$ and $Q$ be finite posets. Show that $p(x, y)$ in $P \oplus Q$ equals $p(x, y)$ in $P$ for $x, y \in P$, and the same for $Q$. Deduce that $\delta(P \oplus Q) = \max(\delta(P), \delta(Q))$. (b) Show that each ordinal sum of single elements and copies of $2 + 1$, with at least one copy of $2 + 1$, has $\delta = 1/3$. (c) Find $\delta$ for each of the five posets with three elements, up to isomorphism. Show that $2 + 1$ is the only one with $\delta = 1/3$.
:::

::: exercise exr:lnx-automorphism {level=3}
An automorphism of $P$ is a bijection $\sigma : P \to P$ with $x \le y$ exactly when $\sigma(x) \le \sigma(y)$. (a) Show that $p(\sigma(u), \sigma(v)) = p(u, v)$ for all $u \ne v$. (b) Let $\sigma(x) = y$ and $\sigma(y) = x$ with $x \ne y$. Show that $x$ and $y$ are incomparable and $p(x, y) = 1/2$. (c) Let $x, \sigma(x), \sigma^2(x)$ be different, with $\sigma^3(x) = x$. Show that these three elements are pairwise incomparable and $1/3 \le p(x, \sigma(x)) \le 2/3$. So the conjecture holds for $P$.
:::

::: exercise exr:lnx-sorting {level=3}
(a) Assume the $1/3$-$2/3$ conjecture. Show that an unknown linear extension of a finite poset $P$ can be found with at most $\log_{3/2} e(P) = \log_2 e(P) / \log_2 (3/2)$ questions. Ask about a balanced pair each time, and use the poset $Q$ of @sec:lnx-balance. (b) Show that the conjecture is not needed when $P$ has width at most $2$.
:::

::: exercise exr:lnx-centroid {level=4 source=kahnlinial1991}
This exercise proves the bound of @sec:lnx-balance: if $\overline{r}(x) \le \overline{r}(y)$, then $p(x, y) \ge 1/e$. It follows [@kahnlinial1991, p. 365], where the bound is stated for $\overline{r}(x) = \overline{r}(y)$. The preprint [@aireschanpakpanova2026, Lemma 2.1] notes that the proof covers $\overline{r}(x) \le \overline{r}(y)$. Let $P$ have $n$ elements. Its order polytope is the set $\mathcal{O}(P)$ of the functions $f : P \to [0, 1]$ with $f(u) \le f(v)$ whenever $u \le v$. We see $f$ as a point of $\mathbb{R}^n$.

1. For a linear extension $L = x_1, \dots, x_n$, let $\Delta_L$ be the set of the $f$ with $0 \le f(x_1) \le \dots \le f(x_n) \le 1$. Show that $\Delta_L$ has the volume $1/n!$, and that $\mathcal{O}(P)$ is the union of the $e(P)$ sets $\Delta_L$, which overlap only in sets of volume $0$.
2. Let $U_1, \dots, U_n$ be independent and uniform on $[0, 1]$, and let $U_{(k)}$ be the $k$-th smallest. Use $\mathbb{E}\, U_{(k)} = k/(n + 1)$ to show that the centroid $g$ of $\mathcal{O}(P)$ has $g(u) = \overline{r}(u)/(n + 1)$.
3. Show that $p(x, y)$ is the share of the volume of $\mathcal{O}(P)$ in the half-space $f(x) \le f(y)$.
4. Let $K$ be a convex body in $\mathbb{R}^n$, and let a hyperplane pass through its centroid. Grünbaum's inequality [@grunbaum1960] says that each closed side of the hyperplane contains at least $(n/(n + 1))^n$ of the volume of $K$. Apply it to the hyperplane $f(y) - f(x) = g(y) - g(x)$, and show that $(n/(n + 1))^n > 1/e$.
:::

::: exercise exr:lnx-lean-extension {level=2 lean=true}
In Lean, give $2 + 1$ the elements $0, 1, 2$ of `Fin 3`, with $0 < 1$ as its only strict relation. The first statement says that each relation of $2 + 1$ holds in the order of `Fin 3`, so the list $0, 1, 2$ is a linear extension. The second is Szpilrajn's theorem for a partial order given as a relation $r$. Prove both. The name `IsLinearOrder α s` means that $s$ is a total order, and `r ≤ s` means that $r\,a\,b$ implies $s\,a\,b$.

```lean
example : ∀ x y : Fin 3, (x = y ∨ (x = 0 ∧ y = 1)) → x ≤ y := by
  sorry

example {α : Type*} (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s := by
  sorry
```
:::

## Talk about it

- Tell a friend why the judge of @sec:lnx-opening cannot do better than a split of $1$ to $2$ with one question. Then ask whether some poset forces each question to be worse.
- The forest formula of @thm:lnx-forest is exact, but the same quotient is only a lower bound for other posets. Find a poset where the bound is far from $e(P)$, and discuss why.
- The conjecture is easy to state and was open for decades. A proof for width $2$ fits on one page, but no proof was refereed for all posets on 29 December 2026. What makes a general proof hard?
- *Teach it.* Explain the walk in the proof of @thm:lnx-width-two at a blackboard with @fig:lnx-ladder. Ask your listener why the steps cannot jump over the interval from $1/3$ to $2/3$.
- Project: For each $n \le 7$, compute $\delta(P)$ for all posets with $n$ elements, up to isomorphism. List the posets with $\delta(P) = 1/3$, and compare them with the ordinal sums of @exr:lnx-sums-of-two-one.
