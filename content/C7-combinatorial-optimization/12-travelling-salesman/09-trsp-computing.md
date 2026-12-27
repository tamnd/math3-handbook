---
title: Below 3/2, and computing
---

## A tiny step

From 1976 to 2020 nobody had an algorithm for all metric instances with a ratio below $\frac32$. Then Karlin, Klein and Oveis Gharan wrote this sentence: "For some $\varepsilon > 10^{-36}$ we give a randomized $3/2 - \varepsilon$ approximation algorithm for metric TSP" [@karlinkleinoveisgharan2021]. TSP is the short name of our problem. The step is far too small to see in any tour. But it proves that $\frac32$ is not the limit. @fig:trsp-history shows its size.

The algorithm changes only one thing in @alg:trsp-christofides: the tree. We saw in Section 12.5 that $\frac{n-1}{n} x$ is a mixture of spanning trees. So take the mixture as a rule of chance, and choose a tree at random with these weights. Its expected cost is at most $\operatorname{sub}$, about as good as before. Now remember the generous step in the proof. The point $\frac12 x$ has the value 1 on each cut with $x(\delta(U)) = 2$, but a join needs this only if the cut has an odd number of odd vertices on each side. For a random tree, many of these cuts are even with some probability. Then one can lower $\frac12 x$ a little there. The hard part is to do this for all cuts at the same time, and the mixture must be chosen with care. The bound is for the expected cost of the tour.

Later papers made three more steps. The same authors showed that the expected cost is at most $\frac32 - \varepsilon$ times $\operatorname{sub}$, so the integrality gap is below $\frac32$ too [@karlinkleinoveisgharan2022]. They removed the chance from the algorithm [@karlinkleinoveisgharan2023]. Gurvits, Klein and Leake gave a shorter analysis with the larger number $\varepsilon = 2.18 \cdot 10^{-34}$ [@gurvitskleinleake2024]. We state all these results without proof. A preprint of September 28, 2026 claims a gain above $2.78 \cdot 10^{-18}$ for a random algorithm and for the integrality gap [@song2026]. On December 27, 2026 it had no referee, and nothing in this chapter uses it.

::: figure fig:trsp-history {fig=c7-trsp-history width=0.95}
The number $\varepsilon$ in the best known ratio $\frac32 - \varepsilon$ for all metric instances, on a logarithmic scale. Before 2020 there is only the ratio $\frac32$ itself, drawn as the dashed line at the bottom. The filled squares are refereed results. The hollow circle is the claim of 2026 without a referee, for an algorithm and for the relaxation. The line at the top is the gain $\frac16$ that belongs to the conjecture $\frac43$.
:::

There is also a limit from the other side. If P $\neq$ NP, no polynomial algorithm for the metric problem has a ratio below $\frac{123}{122}$, and for costs with a direction none has a ratio below $\frac{75}{74}$ [@karpinskilampisschmied2015]. So between $1.008$ and almost $1.5$ nobody knows the best possible ratio.

## One map, with a proof

A ratio is a promise for all maps. If you have one map, you want the best tour and a proof. The subtour relaxation gives a lower bound that is often within one percent. Branch and cut closes the rest (@alg:tuni-branch-and-cut).

::: algorithm alg:trsp-branch-and-cut (Branch and cut for tours) {lean="none: checked by the Go tests"}
Input: a metric instance with whole numbers as costs, and any tour $C$. A *node* is a set of pairs that must be used, a set of pairs that must not be used, and the cut inequalities found so far.

1. Start with a list that contains one node, with no fixed pairs and no cuts.
2. If the list is empty, return $C$. Otherwise take a node off the list.
3. Solve the program with the degree equations, the fixed pairs and the cuts of the node. If its value is greater than $c(C) - 1$, store the dual solution and go to 2. If it has no solution, its dual program is unbounded, since $c \ge 0$. Store a dual solution with a value above $c(C) - 1$ and go to 2.
4. Let $x$ be the solution. Find a smallest cut for the capacities $x$. If its value is below 2, add its inequality to the node, and go to 3.
5. If $x$ is whole, it is a shorter tour. Put it in the place of $C$, and go to 3.
6. Choose a pair $e$ with a fraction $x_e$. Put two copies of the node on the list: one must use $e$, and one must not use it. Go to 2.
:::

This is the method of Section 7.9 with the cuts of the subtour relaxation, and it is correct by @prop:tuni-branch-correct. All costs are whole numbers, so a value above $c(C) - 1$ means that no tour of the node is shorter than $C$. Each step 5 makes $C$ shorter by at least 1.

But must we believe the program? It has a simplex method, a smallest cut and a list with copies. A mistake in one of them could close a node too early. So the program writes down a proof, and a second small program reads it. The proof is a binary tree of nodes. For each node without children it has prices $p_v$ and widths $y_U \ge 0$, as in @eq:trsp-dual.

::: proposition prop:trsp-certificate (What the proof shows) {lean="none: checked by the Go tests"}
Let $F$ be the pairs that must be used in a node, and let $D$ be the pairs that must not be used. Let $p_v$ be any numbers and $y_U \ge 0$ for some sets $\emptyset \neq U \subsetneq V$. Put
$$ r_{uv} = c(uv) - p_u - p_v - \sum_{U \,:\, uv \in \delta(U)} y_U . $$ {#eq:trsp-rest}
Then each tour of this node costs at least
$$ 2 \sum_v p_v + 2 \sum_U y_U + \sum_{e \in F} r_e + \sum_{e \notin F \cup D} \min(0, r_e) . $$
:::

::: proof
Let $C$ be a tour that contains $F$ and no pair of $D$. Add @eq:trsp-rest over the $n$ edges of $C$. Each vertex has two edges in $C$, so
$$ c(C) = 2 \sum_v p_v + \sum_U y_U \lvert C \cap \delta(U) \rvert + \sum_{e \in C} r_e . $$
The tour crosses each cut at least twice, and $y_U \ge 0$. The pairs of $F$ are all in $C$. The other pairs of $C$ are not in $D$, and each of them adds at least $\min(0, r_e)$.
:::

The second program needs only this formula. It does not know how the numbers were found. The numbers are fractions, so there is no error of rounding.

```go file=examples/C7/tour/proof.go region=proof
var visit func(k int) error
visit = func(k int) error {
    node := nodes[k]
    if node.In > 0 { // each tour uses the pair or does not use it
        if _, twice := fixed[node.Branch]; twice || node.In <= k || node.Out <= k || node.In == node.Out {
            return fmt.Errorf("node %d does not split its tours", k)
        }
        for child, in := range map[int]bool{node.In: true, node.Out: false} {
            fixed[node.Branch] = in
            if err := visit(child); err != nil {
                return err
            }
        }
        delete(fixed, node.Branch)
        return nil
    }
    bound := new(big.Rat)
    for _, p := range node.Prices {
        bound.Add(bound, p).Add(bound, p)
    }
    for i, y := range node.Widths {
        if y.Sign() < 0 || !splits(node.Sets[i]) {
            return fmt.Errorf("the set %d of the leaf %d is not allowed", i, k)
        }
        bound.Add(bound, y).Add(bound, y)
    }
    for _, e := range AllPairs(len(d)) { // all pairs, also those that no program has seen
        r := node.rest(d, e)
        if in, chosen := fixed[e]; chosen && in || !chosen && r.Sign() < 0 {
            bound.Add(bound, r)
        }
    }
    if smallest == nil || bound.Cmp(smallest) < 0 {
        smallest = bound
    }
    if !enough(bound, length) {
        return fmt.Errorf("the leaf %d gives only %s", k, bound.RatString())
    }
    return nil
}
```

## Forty towns

We take 40 random points in a square with the side 1000. The distances are rounded up to whole numbers, which keeps the triangle inequality. The table shows one run.

| Step | Number |
| --- | --- |
| cheapest spanning tree | 4259 |
| tour of @alg:trsp-christofides | 5469 |
| after changes of two pairs | 5339 |
| bound of the ascent, 150 rounds | 5075.14 |
| value of the subtour relaxation | 5075.5 |
| best tour | 5127 |

The search starts with the tour of 5339 and needs 9 nodes and 73 cuts. It looks only at 154 of the 780 pairs, each point with its nearest ones. The proof then takes all 780 pairs into account, and pairs with a negative $r_e$ go into the program for a new start. This happened once. The smallest bound of a node without children is 5126.5. So no tour costs less than 5127, and the second program confirms it. If we ask it to confirm 5128, it says no.

Here $\operatorname{opt} / \operatorname{sub} \approx 1.010$. The first tour was 6.7 percent too long, and this is far from the 50 percent of the worst case. The table of @thm:dyp-held-karp would need $2^{39}$ sets for the same task.

The best programs do the same with better parts [@applegate2006]. They use many more families of inequalities, one of them in @exr:trsp-comb, and faster ways to find good tours. So they reach 85,900 places. The form of the proof is always the same: a list of numbers that you can add.

::: check chk:trsp-computing
1. The gain is $10^{-36}$, and a best tour has the length of one light year, about $10^{16}$ m. How large is the difference between $\frac32$ and $\frac32 - 10^{-36}$ times this length?
2. Why can the program close a node when its value is 5126.5 and the best tour has 5127?
3. In @prop:trsp-certificate, let $F = D = \emptyset$, $y = 0$ and $p = 0$. Which bound do you get?
4. A tour that is found by luck has the cost 5127. Does the proof for 5127 still show that it is a best one?
:::
