---
title: The smallest cut of all
---

Where is the whole network weakest? Now no source and no sink are given.

::: definition def:fcut-global (Global minimum cut)
Let $G = (V, E)$ be a graph with $n \ge 2$ vertices and finite capacities $u \ge 0$. A **global minimum cut** of $G$ is a set $U$ with $\emptyset \ne U \ne V$ and the smallest capacity $u(\delta(U))$. This smallest capacity is $\lambda(G)$.
:::

So $\lambda(G)$ is the smallest $\lambda(x, y)$ over all pairs, and the smallest label of a Gomory-Hu tree. If $G$ is not connected, then $\lambda(G) = 0$. We can also fix one vertex $s$ and compute $\lambda(s, v)$ for the other $n - 1$ vertices, because $s$ is on some side of each cut. Both ways need $n - 1$ flows. The two methods of this section need no flow. They work by *contraction*: merge two vertices to one, delete the edges between them, and keep all other edges, also parallel ones. The cuts of the new graph are the cuts of $G$ that do not separate the two vertices.

## Always the vertex with the strongest connection

Start on the map with the set $\{A\}$. Add again and again the town with the largest capacity of roads to the set. From A the roads go to B with 2, to C with 4 and to H with 3, so add C. Now B has $2 + 1 = 3$ and H has 3; take B first. Continue by hand to the end. You get the order A, C, B, H, E, D, G, F. When the last town F comes, all other towns are in the set, and the capacity to them is $1 + 4 = 5$.

From the table in @sec:fcut-opening, $\lambda(G, F) = 5$. So the last town has the smallest cut between itself and the second to last. This is always true. Call an order $v_1, \dots, v_n$ of the vertices an *order of largest adjacency* if for $i \ge 2$ the vertex $v_i$ has the largest capacity $u(A_{i-1}, v)$ among all $v \notin A_{i-1}$. Here $A_i = \{v_1, \dots, v_i\}$, and $u(X, v)$ is the capacity of all edges between $v$ and the set $X$.

::: lemma lem:fcut-last-two (The last two vertices) {lean="none: Mathlib has no cuts with capacities; checked by the Go tests"}
In an order of largest adjacency with $n \ge 2$, the set $\{v_n\}$ is a smallest cut between $v_{n-1}$ and $v_n$.
:::

::: proof
Let $U$ be any cut between $v_{n-1}$ and $v_n$. We show $u(\delta(U)) \ge u(A_{n-1}, v_n)$, the capacity of $\{v_n\}$. Call $v_i$ with $i \ge 2$ *critical* if exactly one of $v_{i-1}$ and $v_i$ is in $U$. Let $U_i$ be the capacity of all edges in $\delta(U)$ with both ends in $A_i$. We claim that
$$ u(A_{i-1}, v_i) \le U_i \quad \text{for each critical } v_i . $$ {#eq:fcut-critical}
Since $v_n$ is critical and $U_n = u(\delta(U))$, this is enough.

For the first critical vertex $v_i$, all of $A_{i-1}$ is on the other side. So all edges between $A_{i-1}$ and $v_i$ are in $\delta(U)$, and both sides of @eq:fcut-critical are equal. Now let the claim be true for the critical vertex $v_i$, and let $v_j$ be the next critical vertex. Then
$$ u(A_{j-1}, v_j) = u(A_{i-1}, v_j) + u(A_{j-1} \setminus A_{i-1}, v_j) . $$
When $v_i$ was chosen, $v_j$ was not in the set. So $u(A_{i-1}, v_j) \le u(A_{i-1}, v_i) \le U_i$. The vertices $v_i, \dots, v_{j-1}$ are all on the same side, and $v_j$ is on the other side. So all edges between $A_{j-1} \setminus A_{i-1}$ and $v_j$ are in $\delta(U)$. They are not counted in $U_i$, because $v_j \notin A_i$. Hence the sum is at most $U_j$.
:::

::: theorem thm:fcut-stoer-wagner (Stoer and Wagner) {lean="none: Mathlib has no cuts with capacities; checked by the Go tests"}
Let $G$ have $n \ge 2$ vertices and finite capacities $u \ge 0$. Repeat $n - 1$ times: find an order of largest adjacency, note the cut that separates its last vertex $t$ from the rest, and contract the last two vertices $s$ and $t$. The cheapest cut that was noted is a global minimum cut of $G$. All together this takes $O(n^3)$ steps.
:::

::: proof
A global minimum cut either separates $s$ and $t$ or it does not. In the first case the noted cut is as cheap, by @lem:fcut-last-two. In the second case it is a cut of the contracted graph. So $\lambda(G)$ is the smaller one of the noted capacity and $\lambda$ of the contracted graph. Induction on $n$ gives the result: with two vertices there is only one cut, and it is noted. Each noted cut is a cut of $G$ with the same capacity.

Store the capacities in a matrix, with the sum for parallel edges. One order takes $O(n^2)$ steps: after each new vertex, add its row to the sums and look for the largest sum. A contraction adds two rows. With $n - 1$ orders this is $O(n^3)$.
:::

On the map the program starts each order at A. A vertex that stands for some towns is written with all of them.

| order | noted cut | capacity |
| --- | --- | --- |
| A, C, B, H, E, D, G, F | F | 5 |
| A, C, B, H, E, D, FG | F, G | 4 |
| A, C, B, H, E, DFG | D, F, G | 3 |
| A, C, B, H, DEFG | D, E, F, G | 10 |
| A, C, DEFGH, B | B | 13 |
| A, BDEFGH, C | C | 7 |
| A, BCDEFGH | all but A | 9 |

The smallest is 3, for the group of @fig:fcut-opening. Nobody had to name A and F. This is one order in Go.

```go file=examples/C7/flows/global.go region=stoer-wagner
order := []int{alive[0]}
sum := make([]int, n) // sum[v] is the capacity between v and the vertices of the order
inOrder := make([]bool, n)
inOrder[alive[0]] = true
for len(order) < len(alive) {
    last, u := order[len(order)-1], -1
    for _, v := range alive {
        if !inOrder[v] {
            sum[v] += weight[last][v]
            if u < 0 || sum[v] > sum[u] {
                u = v
            }
        }
    }
    order, inOrder[u] = append(order, u), true
}
s, t := order[len(order)-2], order[len(order)-1]
if sum[t] < best { // the cut around t is a smallest cut between s and t
    best, side = sum[t], set(n, part[t]...)
}
```

With a heap that can raise a value in constant time on average, all orders together take $O(n(m + n \log n))$ steps [@stoerwagner1997].

## Contract at random

Choose an edge at random and contract it. Repeat until two vertices are left. They stand for two groups of towns. Return this cut. Why should this find a small cut? A small cut has few edges, so they are seldom chosen. On the map the total capacity is 33. Choose a road with a probability proportional to its capacity. Then the first step destroys the cut around D, F, G with the probability $3/33$ only.

::: algorithm alg:fcut-contraction (Random contraction) {lean="none: checked by the Go tests"}
Input: a connected graph with $n \ge 2$ vertices and finite capacities $u > 0$. This is the **random contraction algorithm**.

1. While there are more than two vertices, choose an edge $e$ with the probability $u(e) / u(E')$, where $E'$ is the set of the edges that are left. Contract $e$.
2. Return the set of the original vertices that one of the last two vertices stands for.
:::

The graph stays connected, so there is always an edge to choose. After $n - 2$ contractions the algorithm stops.

::: figure fig:fcut-contraction {fig=c7-fcut-contraction width=0.95}
One run on the map that finds the best cut. From left to right: the map, the graph with five vertices after three contractions, and the last two vertices after six. A number is the sum of the capacities between two vertices. The roads that were contracted before each picture are named below it. The run never chose one of the three thick roads CD, CF and DE.
:::

@fig:fcut-contraction shows a run with luck. How much luck is necessary?

::: theorem thm:fcut-karger (Karger) {lean="none: the proof needs a probability space for a run of random contractions; checked by the Go tests with 100000 runs"}
Let $G$ be a connected graph with $n \ge 2$ vertices and finite capacities $u > 0$. Let $\delta(U)$ be a fixed global minimum cut. Then @alg:fcut-contraction returns this cut with a probability of at least $\frac{2}{n(n-1)}$. Hence $G$ has at most $\frac{n(n-1)}{2}$ global minimum cuts, where $U$ and $V \setminus U$ count as one cut.
:::

::: proof
The run returns the cut if and only if it never chooses an edge of $\delta(U)$. Suppose that this is true so far, and that $i \ge 3$ vertices are left. Each of them stands for a set of vertices of $G$, not empty and not all of $V$. So the edges at each vertex have together at least the capacity $\lambda = \lambda(G)$. Each edge has two ends, so all edges that are left have together at least $i\lambda/2$. The edges of $\delta(U)$ are all left and have $\lambda$. So the next edge is in $\delta(U)$ with a probability of at most $2/i$. The cut survives all steps with a probability of at least
$$ \prod_{i=3}^{n} \Bigl(1 - \frac{2}{i}\Bigr) = \prod_{i=3}^{n} \frac{i-2}{i} = \frac{1 \cdot 2}{(n-1)n} . $$ {#eq:fcut-survive}
A run returns one cut only. So the events that it returns the first, the second, and so on of the global minimum cuts exclude each other, and their probabilities have at most the sum 1. So there are at most $n(n-1)/2$ of these cuts.
:::

The second part has nothing random in it, but a random algorithm is its proof.

::: example ex:fcut-cycle-cuts (The cycle has the most)
Take the cycle with $n \ge 3$ vertices and all capacities 1. A cut contains an even number of edges of the cycle, and at least two, so $\lambda = 2$. Any two edges form one cut: without them the cycle falls into two paths. So there are exactly $n(n-1)/2$ global minimum cuts, and the bound of @thm:fcut-karger cannot be improved. A run returns each of them with a probability of at least $2/(n(n-1))$, and the sum is at most 1. So each probability is exactly $2/(n(n-1))$.
:::

Repeat the run with new random choices, and keep the best cut. After $r$ runs the probability that all have missed a fixed global minimum cut is at most
$$ \Bigl(1 - \frac{2}{n(n-1)}\Bigr)^r \le e^{-2r/(n(n-1))} . $$
So $r \ge \frac{n(n-1)}{2} \ln \frac1\delta$ runs make it at most $\delta$. On the map $n(n-1)/2 = 28$, and 194 runs give an error of at most $0.001$. This holds for each input, because the algorithm makes the random choices.

In the program one run takes $O(nm)$ steps, so all runs together are slower than Stoer and Wagner. But the danger comes near the end of a run, and Karger and Stein repeat only the end. They find a global minimum cut with high probability in $O(n^2 \log^3 n)$ steps [@kargerstein1996]. We state this without a proof.

::: pitfall pit:fcut-uniform-edge (The capacity must count)
Do not choose the edge uniformly when the capacities differ. Let a town be joined to the rest by 1000 parallel edges with the capacity $0.001$, and let the other nine towns form a tree of eight edges with the capacity 5. The best cut has the capacity 1. The uniform choice destroys it in the first step with the probability $1000/1008$.
:::

::: check chk:fcut-global
1. Find an order of largest adjacency for the map that starts at F. Which cut does it give?
2. In the proof of @thm:fcut-karger, where do we need that $\delta(U)$ is a *smallest* cut?
3. The map has only one global minimum cut. How many runs does the bound ask for, if the error may be $0.01$?
:::
