---
title: A strongly polynomial algorithm
---

By @thm:fcut-optimality a flow is cheapest exactly when its residual network has no negative cycle. So here is an algorithm in one line: *while there is a negative cycle, send as much as possible around it.* Each round makes the flow cheaper. For integral data it stops. But how many rounds does it need?

That depends on the cycles. Take the network of @fig:flw-slow with an extra arc from $t$ to $s$ of cost $-1$ and capacity $2C$, and with the cost 0 on all other arcs. A cheapest circulation is a largest flow from $s$ to $t$ that returns over the extra arc. A bad choice of cycles needs $2C$ rounds, as in D12. Goldberg and Tarjan found that one good rule is enough: *take a cycle whose mean cost is smallest.*

## Two rounds by hand

A circulation on four vertices starts with $f = 0$.

| arc | $1 \to 2$ | $2 \to 3$ | $3 \to 1$ | $3 \to 4$ | $4 \to 1$ |
| --- | --- | --- | --- | --- | --- |
| capacity | 3 | 3 | 2 | 2 | 2 |
| cost | 1 | $-3$ | 0 | $-2$ | 1 |

There are two cycles. The cycle 1, 2, 3 has the cost $-2$ and the mean $-\frac23$. The cycle 1, 2, 3, 4 has the cost $-3$ and the mean $-\frac34$. The second mean is smaller, so we send 2 units around it, and then $3 \to 4$ and $4 \to 1$ are full. Now 1 unit still fits around 1, 2, 3. Then $1 \to 2$ and $2 \to 3$ are full. The flow is $3, 3, 1, 2, 2$, with the cost $2 \cdot (-3) + 1 \cdot (-2) = -8$.

The residual network now has the reverse arcs of all five arcs, and $3 \to 1$ in the forward direction with room 1. The only cycle, apart from an arc with its own reverse arc, would need $2 \to 3$ or $1 \to 2$ forward. The reverse cycles have the costs $+2$ and $+3$. So the flow is cheapest.

## The theorem

*Minimum mean canceling* starts with any feasible flow $f$. While $D_f$ has a negative cycle, it takes a [[minimum-mean-cycle|minimum mean cycle]] $C$ of $D_f$ and sends as much as possible around $C$.

::: theorem thm:fcut-mean-cycle (Goldberg and Tarjan) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Let $D$ have $n$ vertices and $m$ arcs, with capacities $0 \le u \le \infty$ and real costs $c$. Let $D$ have no negative cycle of arcs with infinite capacity. Then minimum mean canceling, from each feasible flow, stops with a minimum cost flow after at most $m^2 \lceil n \ln(2n) \rceil = O(n m^2 \log n)$ rounds.
:::

The bound does not depend on the sizes of the numbers. The proof measures how far a flow is from the best one. For a feasible flow $f$ let $\varepsilon(f)$ be the smallest number $\varepsilon \ge 0$ for which there is a function $\pi$ with
$$ c_\pi(e) \ge -\varepsilon \quad \text{for each arc } e \text{ of } D_f . $$ {#eq:fcut-epsilon}
By @thm:fcut-optimality, $f$ is cheapest exactly if $\varepsilon(f) = 0$. If $D_f$ has a negative cycle, let $\mu < 0$ be the smallest mean. By @eq:spst-mean-dual, $\varepsilon(f) = -\mu$. In the example $\varepsilon$ is $\frac34$, then $\frac23$, then 0.

::: proof
Each round is possible: a negative cycle has an arc with finite room, since reverse arcs have finite room and $D$ has no negative cycle of arcs with infinite capacity.

*Step 1: $\varepsilon$ never grows.* Let $C$ be the cycle of a round, let $\varepsilon = \varepsilon(f)$, and let $\pi$ satisfy @eq:fcut-epsilon. The mean of $c$ on $C$ is $-\varepsilon$, and so is the mean of $c_\pi$. No arc of $C$ has $c_\pi(e) < -\varepsilon$, so all arcs of $C$ have exactly $c_\pi(e) = -\varepsilon$. The new residual arcs are reverse arcs of arcs of $C$, and they have the reduced cost $+\varepsilon$. So @eq:fcut-epsilon holds after the round with the same $\pi$ and $\varepsilon$.

*Step 2: in $m$ rounds $\varepsilon$ falls by the factor $1 - \frac1n$ or better, or the algorithm stops.* Let $\varepsilon_0$ be the value before these rounds, and fix a $\pi$ for it. As long as all arcs of the chosen cycles have $c_\pi(e) < 0$, all new residual arcs have a positive reduced cost, and the arc with the smallest room disappears. So each such round lowers the number of residual arcs with $c_\pi(e) < 0$. At the start this number is at most $m$, because $a$ and $\bar a$ have opposite reduced costs. If all $m$ rounds are of this kind, no residual arc with a negative reduced cost is left, and the flow is cheapest. Otherwise look at the first round whose cycle $C$ has an arc with $c_\pi(e) \ge 0$. Up to then all residual arcs have $c_\pi(e) \ge -\varepsilon_0$. The cycle has $\lvert C \rvert \le n$ arcs, so its mean is at least
$$ \frac{(\lvert C \rvert - 1)(-\varepsilon_0)}{\lvert C \rvert} \ge -\Bigl(1 - \frac1n\Bigr) \varepsilon_0 . $$
So $\varepsilon$ is at most $(1 - \frac1n) \varepsilon_0$ before this round, and by step 1 also later.

*Step 3: an arc with a large reduced cost is fixed.* Let $f'$ be a flow of the run with $\varepsilon' = \varepsilon(f') > 0$, and let $\pi'$ satisfy @eq:fcut-epsilon for $f'$ and $\varepsilon'$. Let $e$ be a forward or a reverse arc with $c_{\pi'}(e) \le -2n\varepsilon'$. We claim that the flow on the arc of $e$ is the same in $f'$ and in all later flows $f''$. First, $e$ is not in $D_{f'}$, since its reduced cost is less than $-\varepsilon'$. So if the flow on it changes, then by @lem:fcut-difference for $f'$ and $f''$ there is a cycle $C$ in $D_{f'}$ that contains the reverse of $e$. This arc has the reduced cost at least $2n\varepsilon'$, and the at most $n - 1$ other arcs of $C$ have at least $-\varepsilon'$. So $c(C) \ge 2n\varepsilon' - (n - 1)\varepsilon' > n\varepsilon'$. The change from $f'$ to $f''$ sends a positive amount around $C$. So all arcs of $C$ can be used backward in $D_{f''}$. The cycle in the other direction has at most $n$ arcs and a cost below $-n\varepsilon'$. Its mean is below $-\varepsilon'$, and hence $\varepsilon(f'') > \varepsilon'$. This contradicts step 1.

*Step 4: the count.* Let $K = m \lceil n \ln(2n) \rceil$. By step 2, in $K$ rounds $\varepsilon$ falls at least by the factor
$$ \Bigl(1 - \frac1n\Bigr)^{n \ln(2n)} \le e^{-\ln(2n)} = \frac{1}{2n} , $$
if the algorithm does not stop before. Cut the run into blocks of $K$ rounds. Let $f$ be the flow at the start of a block, $C$ the first cycle of the block, and $f'$ the flow at its end, with $\varepsilon' > 0$ and $\pi'$ as in step 3. The mean of $c_{\pi'}$ on $C$ is $-\varepsilon(f) \le -2n\varepsilon'$. So some arc $e$ of $C$ has $c_{\pi'}(e) \le -2n\varepsilon'$. By step 3 its flow is fixed from the end of the block on. It was not fixed before the block, because the first round changed it. So each block fixes a new arc. After $m$ blocks all arcs are fixed. But a round changes some arcs. So the run ends after at most $mK$ rounds. At the end there is no negative cycle, and the flow is cheapest.
:::

The factor in step 2 is an equation in the worst case, and real runs are far faster. The test of the Go package counts the rounds on 200 random networks and compares them with the bound.

A round needs the smallest mean of a cycle. By @thm:spst-karp this takes $O(nm)$ steps. So the algorithm needs $O(n^2 m^3 \log n)$ additions, comparisons and divisions, for all real costs and capacities. It is [[strongly-polynomial-algorithm|strongly polynomial]] in the sense of @def:gopt-strongly-polynomial. The first algorithm of this kind is due to Tardos [@tardos1985]. For integral costs with $\lvert c(a) \rvert \le C$ there is a second bound, with a short proof. At the start $\varepsilon \le C$, with $\pi = 0$. If $0 < \varepsilon(f)$, then a cycle has an integral negative cost and at most $n$ arcs, so $\varepsilon(f) \ge \frac1n$. By step 2 this is over after $O(nm \log(nC))$ rounds.

Three facts follow at once.

- *Existence.* If there is a feasible flow and no negative cycle of arcs with infinite capacity, there is a cheapest flow. This is a second proof, without linear programming.
- *Integral flows.* If the capacities and the supplies are integers, start with an integral feasible flow. All rounds send integral amounts. So there is a cheapest flow that is integral, also if the costs are not integers.
- *Negative costs are welcome.* The algorithm does not ask for a feasible potential at the start, as @alg:fcut-successive does. It finds one at the end.

::: example ex:fcut-mean-transport (The transport again)
The first plan of @sec:fcut-costs has one negative cycle with the cost $-2$ and four arcs. So $\varepsilon = \frac12$. One round sends 1 ton around it, because the route QZ has room for one ton only. Then $\varepsilon = 0$, and the potential at the end is a list of prices.
:::

::: pitfall pit:fcut-cheapest-cycle (The smallest mean is not the smallest cost)
The cycle with the smallest cost is a natural choice too. But to find it is NP-hard: if all costs are $-1$, it is a longest cycle. The smallest mean is easy to find, and it is the right measure for the proof. In step 1 all arcs of the cycle are equally far from the bound.
:::

::: check chk:fcut-mean-cycle
1. In the example with four vertices the cost of $3 \to 4$ changes from $-2$ to $-1$. Which cycle comes first now, and what is the cost at the end?
2. Why is the number of residual arcs with $c_\pi(e) < 0$ at most $m$, although $D_f$ can have $2m$ arcs?
3. All costs are multiplied by 1000. What happens to the run and to $\varepsilon$?
:::
