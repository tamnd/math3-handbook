---
title: One-trees and prices
---

A linear program with cuts is a heavy tool. Is there a bound that needs spanning trees only? A tour minus one edge is a spanning tree, so 31 is a bound for the map. This wastes one edge. We can do better with a tree that has one edge more.

## A tree with one more edge

Take one town out, say A. The other seven towns lie on a path of the tour, and this path costs at least as much as a cheapest spanning tree on them. On the map this tree has the roads BE, BH, DE, DG, BC and CF with 26 km. The town A needs two edges, and the two cheapest ones are AB and AH with 10 km. So each tour has at least 36 km. This is as good as the disks without the moat.

::: definition def:trsp-one-tree (One-tree) {lean="none: Mathlib has no one-trees"}
Let $V$ be a set of $n \ge 3$ vertices, and let $s \in V$ be a chosen vertex, the *special vertex*. A **one-tree** is a set of $n$ pairs of $V$: the edges of a spanning tree on $V \setminus \{s\}$, and two edges at $s$.
:::

A cheapest one-tree is a cheapest spanning tree on $V \setminus \{s\}$ with the two cheapest edges at $s$. This takes $O(n^2)$ steps. A tour is a one-tree with the degree 2 at each vertex, for every choice of $s$. So the cost of a cheapest one-tree is at most $\operatorname{opt}$. On the map the special towns A to H give the bounds 36, 35, 37, 37, 36, 37, 37 and 35.

## Prices on the towns

In the one-tree for A the towns A to H have the degrees 2, 4, 2, 2, 2, 1, 1, 2. The town B is too popular, and F and G are not popular enough. Let us make B more expensive and F and G cheaper. Give each vertex $v$ a price $p_v$ of any sign, and use the new costs
$$ c^p(uv) = c(uv) + p_u + p_v . $$
What happens to a tour? It has two edges at each vertex, so its cost grows by $2 \sum_v p_v$. This is the same number for every tour. *The best tours stay the best tours.* But a one-tree with the degree $\deg(v)$ at $v$ changes by $\sum_v p_v \deg(v)$, and so another one-tree can become the cheapest one. Its cost, minus what we added to the tours, is a new bound:
$$ L(p) = \min_{B} \Bigl( c(B) + \sum_{v} p_v \bigl( \deg_B(v) - 2 \bigr) \Bigr) \ \le \ \operatorname{opt} \qquad \text{for every } p \in \mathbb{R}^V . $$ {#eq:trsp-one-tree-bound}
Here $B$ runs over all one-trees with the special vertex $s$. The inequality holds because each tour is one of the $B$, and all brackets $\deg_B(v) - 2$ are 0 for it.

::: example ex:trsp-six-towns (Three rounds for six towns)
Take only the towns C, D, E, F, G, H, with their distances from Section 12.1, and the special town G. The first and the last round are in @fig:trsp-one-tree.

*Round 1.* All prices are 0. The cheapest tree on C, D, E, F, H has the edges DE, EH, CD, CF with $4 + 4 + 5 + 5 = 18$. The cheapest edges at G are GD and GF with $4 + 6 = 10$. The bound is 28. The degrees of C to H are 2, 3, 2, 2, 2, 1.

*Round 2.* The town D gets the price 1 and H gets $-1$. Now DE costs 5, CD costs 6, GD costs 5 and EH costs 3. The same one-tree is a cheapest one, and it costs $5 + 3 + 6 + 5 + 5 + 6 = 30$. The prices have the sum 0, so the bound is 30.

*Round 3.* The degrees are the same, so D gets the price 2 and H gets $-2$. Now CD costs $5 + 2 = 7$, and CH costs $9 - 2 = 7$ too. There are two cheapest one-trees, and both cost 32. One of them has the edges EH, CF, DE, CH, GD, GF. This is the tour C, F, G, D, E, H. Its length is $5 + 6 + 4 + 4 + 4 + 9 = 32$, and it is equal to the bound. So it is a best tour.
:::

::: figure fig:trsp-one-tree {fig=c7-trsp-one-tree width=0.95}
Six towns with the special town G. The number at a town is its price. (a) Without prices the cheapest one-tree has 28 km. The town D has three edges, and H has one. (b) With the price 2 at D and $-2$ at H, the edge CH costs as much as CD. A cheapest one-tree is now a tour of 32 km.
:::

## The best prices

How good can the bound become? The largest value of $L$ is the **Held-Karp bound**. Held and Karp are also the names on a table for the exact solution (@thm:dyp-held-karp). These are two different things. The table is dynamic programming over subsets, and it needs exponential time. The bound here needs spanning trees and prices. The table is from 1962 [@held1962], and the bound is from two papers of 1970 and 1971 [@heldkarp1970; @heldkarp1971].

::: theorem thm:trsp-held-karp (Held and Karp) {lean="none: needs the spanning tree polytope and the duality theorem for the integer hull"}
Let $n \ge 3$, let $s$ be any special vertex, and let $c$ be any costs. Then
$$ \max_{p \in \mathbb{R}^V} L(p) = \operatorname{sub} . $$
So the Held-Karp bound is equal to the value of the subtour relaxation, and it does not depend on $s$.
:::

::: proof
*One-trees as whole points of a polytope.* Let $Q$ be the set of all $x \in \mathbb{R}^E$ such that

- $x(\delta(s)) = 2$, and $0 \le x_e \le 1$ for each edge $e$ at $s$;
- the entries of $x$ on the pairs of $V \setminus \{s\}$ form a point of the spanning tree polytope of the complete graph on $V \setminus \{s\}$.

The two conditions speak about different entries, so $x$ is a corner of $Q$ if and only if both parts are corners. The second part has corners with entries 0 and 1 by @thm:spst-tree-polytope. In the first part, suppose that some entry is not whole. The sum is 2, so there are two entries strictly between 0 and 1. Raise one and lower the other by the same small number, and also the other way around. Then the point is the middle of two others and no corner. So all corners of $Q$ are whole, and the bounded polyhedron $Q$ is integral. Its whole points have entries 0 and 1. In the second part such a point is a mixture of trees, and a vector of zeros and ones is a mixture of such vectors only if all of them are equal to it. So the whole points of $Q$ are exactly the one-trees.

*Prices for the other degrees.* We apply @thm:tuni-geoffrion with the maximum of $-cx$, with this $Q$, and with the equations $x(\delta(v)) = 2$ for $v \neq s$. A tour satisfies all of them, so the assumption of the theorem holds, and the values are finite. The constraints are equations, so the prices are free. The function of the theorem is
$$ \max_{B} \Bigl( - c(B) + \sum_{v \neq s} p_v \bigl( 2 - \deg_B(v) \bigr) \Bigr) = - L(p) . $$
The price of $s$ is not there, and it plays no role in $L$ either, since $\deg_B(s) = 2$ for each one-tree. The theorem says that the smallest value of $-L$ is attained. Because $Q$ is integral, it is equal to the value of the linear program. With the opposite sign:
$$ \max_p L(p) = \min \{cx : x \in Q, \ x(\delta(v)) = 2 \text{ for each } v \in V\} . $$ {#eq:trsp-held-karp-program}

*The same polytope.* It remains to show that the set $R$ on the right side of @eq:trsp-held-karp-program is the subtour polytope. Both sets satisfy all degree equations, so @eq:trsp-inside holds in both, $2 x(E[U]) + x(\delta(U)) = 2 \lvert U \rvert$.

Let $x$ be in the subtour polytope. For $\emptyset \neq U \subsetneq V$ we get $x(E[U]) \le \lvert U \rvert - 1$ from $x(\delta(U)) \ge 2$. For $U = \{u, v\}$ this is $x_{uv} \le 1$, which is needed at $s$. For all nonempty $U \subseteq V \setminus \{s\}$ these are the inequalities of the spanning tree polytope on $V \setminus \{s\}$. For $U = V \setminus \{s\}$ we have $x(\delta(U)) = x(\delta(s)) = 2$, so $x(E[U]) = \lvert U \rvert - 1$, as we need. So $x \in R$.

Let $x \in R$. Then $x \ge 0$. Let $\emptyset \neq U \subsetneq V$. The sets $U$ and $V \setminus U$ have the same cut, so we may assume $s \notin U$. Then $x(E[U]) \le \lvert U \rvert - 1$, and so $x(\delta(U)) = 2 \lvert U \rvert - 2 x(E[U]) \ge 2$. So $x$ is in the subtour polytope.
:::

The theorem also says that spanning trees with prices cannot do more than the linear program. This is the general rule of Section 7.8: prices give more than a linear program only if the easy problem has fractional corners. And it explains the disks. A price $p_v$ in this section is a radius with the opposite sign. A popular town gets a smaller disk.

## Climbing with spanning trees

Look at one more consequence of @eq:trsp-one-tree-bound. Let $B$ be a cheapest one-tree for the prices $p$. For any other prices $q$ we have
$$ L(q) \ \le \ c(B) + \sum_v q_v \bigl( \deg_B(v) - 2 \bigr) = L(p) + \sum_v (q_v - p_v) \bigl( \deg_B(v) - 2 \bigr) . $$ {#eq:trsp-ascent-direction}
So the vector $\deg_B - 2$ is a direction in which $L$ can grow. If all degrees are 2, the sum is 0 for all $q$, and $p$ is optimal. This is the [[subgradient-method|subgradient method]] for the concave function $L$, and it does what we did by hand: too many edges make a town more expensive.

::: algorithm alg:trsp-ascent (Ascent with one-trees) {lean="none: the statement is about an algorithm; checked by the Go tests"}
Input: costs $c$ for $n \ge 3$ vertices, a special vertex $s$, a number $N$ of rounds, and step lengths $\alpha_1, \dots, \alpha_N > 0$.

1. set $p = 0$ and $\ell = -\infty$
2. for $j = 1, \dots, N$:
3. | find a cheapest one-tree $B$ for the costs $c^p$, and set $\ell = \max \bigl( \ell, \ c^p(B) - 2 \sum_v p_v \bigr)$
4. | if all degrees in $B$ are 2, return $\ell$ and the tour $B$
5. | add $\alpha_j (\deg_B(v) - 2)$ to $p_v$ for each vertex $v$
6. return $\ell$
:::

::: proposition prop:trsp-ascent (The ascent is correct) {lean="none: Mathlib has no spanning trees with costs, so the one-tree bound has no Lean form"}
1. For all step lengths, the returned $\ell$ satisfies $\ell \le \operatorname{sub} \le \operatorname{opt}$. If the algorithm returns a tour in step 4, this tour is a best one, and $\ell = \operatorname{opt}$.
2. The algorithm needs $O(n^2)$ steps for each round.
3. Let $p^*$ be prices with $L(p^*) = \operatorname{sub}$. Then
$$ \operatorname{sub} - \ell \ \le \ \frac{\lVert p^* \rVert^2 + 4 n^2 \sum_{j \le N} \alpha_j^2}{2 \sum_{j \le N} \alpha_j} . $$
So $\ell$ tends to $\operatorname{sub}$ if the steps tend to 0 and their sum is infinite, for example for $\alpha_j = 1/j$.
:::

::: proof
*Part 1.* Each number in step 3 is some value $L(p)$, and $L(p) \le \operatorname{sub}$ by @thm:trsp-held-karp. If $B$ is a tour, then $L(p) = c(B)$ by @eq:trsp-one-tree-bound, so $\operatorname{opt} \le c(B) = L(p) \le \operatorname{opt}$.

*Part 2.* The algorithm of Prim finds the tree in $O(n^2)$ steps, and the rest needs $O(n)$.

*Part 3.* The function $-L$ is a maximum of finitely many affine functions, so it is convex. By @eq:trsp-ascent-direction the vector $g$ with $g_v = 2 - \deg_B(v)$ is a subgradient of $-L$ at $p$, and step 5 replaces $p$ by $p - \alpha_j g$. We need a bound for $g$. The degrees are at least 1 and have the sum $2n$, so the positive entries of $g$ are 1 and their number is less than $n$. The sum of all entries is 0. So $\sum_v \lvert g_v \rvert \le 2n$, and the length of $g$ is at most $2n$. Prices $p^*$ exist by @thm:trsp-held-karp.

If the algorithm stops in step 4, then $\ell = \operatorname{opt} = \operatorname{sub}$. Otherwise we argue as for @thm:prox-subgradient-rate in C4. Let $p_j$ be the prices in round $j$ and $g_j$ the subgradient there. By @eq:trsp-ascent-direction with $q = p^*$ we have $g_j \cdot (p_j - p^*) \ge \operatorname{sub} - L(p_j) \ge \operatorname{sub} - \ell$, so
$$ \lVert p_{j+1} - p^* \rVert^2 = \lVert p_j - p^* \rVert^2 - 2 \alpha_j \, g_j \cdot (p_j - p^*) + \alpha_j^2 \lVert g_j \rVert^2 \le \lVert p_j - p^* \rVert^2 - 2 \alpha_j (\operatorname{sub} - \ell) + 4 n^2 \alpha_j^2 . $$
Add this for $j = 1, \dots, N$. The start is $p_1 = 0$ with $\lVert p_1 - p^* \rVert^2 = \lVert p^* \rVert^2$, and the last square is at least 0. This gives the bound.

Let $\alpha_j \to 0$ with an infinite sum. The quotient $\sum \alpha_j^2 / \sum \alpha_j$ is a mean of the $\alpha_j$ with the weights $\alpha_j$, and the total weight tends to infinity. So it tends to 0 with the $\alpha_j$.
:::

```go file=examples/C7/tour/onetree.go region=ascent
p := Zero(len(d))
for k := 1; k <= rounds; k++ {
    t := FindOneTree(d, p, s)
    log = append(log, AscentRound{p, t})
    if best == nil || t.Bound.Cmp(best) > 0 {
        best = t.Bound // each bound is true, so the largest one stays
    }
    a, q, done := step(k, t), make([]*big.Rat, len(p)), true
    for v := range p {
        q[v] = new(big.Rat).Mul(a, big.NewRat(int64(t.Degree[v]-2), 1))
        q[v].Add(q[v], p[v])
        done = done && t.Degree[v] == 2
    }
    if done {
        break
    }
    p = q
}
return log, best
```

The prices are fractions, so each bound is exact. Good steps are an art. The tests start with steps of 16 and make them smaller by the factor $\frac45$ after each ten rounds. The sum of these steps is finite, so part 3 promises nothing, but the results are good. For the 40 random towns of Section 12.9 we get 5075.14 after 150 rounds, and $\operatorname{sub} = 5075.5$.

::: check chk:trsp-held-karp
1. Find a cheapest one-tree of the eight towns with the special town G. What is its cost?
2. Add 10 to all prices. How does $L(p)$ change?
3. In round 2 of @ex:trsp-six-towns, what would the step length 3 give instead of 1? Is the bound better or worse than 28?
4. Can $L(p)$ be negative?
:::
