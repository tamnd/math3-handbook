---
title: Potentials
---

A small digraph with one negative cost has the arcs $s \to a$ with cost 3, $a \to t$ with cost $-2$ and $s \to t$ with cost 2. Is there a walk from $s$ to $t$ that costs less than 1? Give the vertices the numbers $\pi(s) = 0$, $\pi(a) = 3$ and $\pi(t) = 1$. No arc raises the number by more than its cost: the differences are 3, $-2$ and 1. So no walk from $s$ to $t$ costs less than 1, and the walk $s, a, t$ costs exactly 1.

## Feasible potentials

In this chapter a digraph $D = (V, A)$ is finite. Loops and parallel arcs are allowed. The facts of D12 that we use stay true. Of parallel arcs only the cheapest counts. A loop of cost at least 0 plays no role, and a loop of negative cost is a negative cycle. Each arc $a$ has a real cost $c(a)$. An arc from $v$ to $w$ is written $a = (v, w)$, also when there are parallel ones. A *walk* can repeat vertices and arcs, and its cost counts each arc as often as the walk uses it. A *path* repeats no vertex. D12 calls a walk of smallest cost a shortest path (@def:gra-shortest-weight). We do the same, and write $\delta(s, v)$ for its cost, the *distance* from $s$ to $v$. If there is no negative cycle, we can cut out the cycles of a walk, and the cost does not rise. So then some shortest path is a path in the strict sense.

::: definition def:spst-potential (Feasible potential)
Let $D = (V, A)$ be a digraph with real costs $c$. A **feasible potential** for $c$ is a function $\pi : V \to \mathbb{R}$ with
$$ \pi(w) - \pi(v) \le c(a) \quad \text{for each arc } a = (v, w) . $$ {#eq:spst-potential}
The *reduced cost* of the arc $a = (v, w)$ is $c_\pi(a) = c(a) + \pi(v) - \pi(w)$.
:::

So $\pi$ is feasible exactly when all reduced costs are nonnegative. An arc with the reduced cost 0 is *tight*. If each edge of a graph is replaced by two arcs with the same cost, one in each direction, then @eq:spst-potential is the condition @eq:spst-strings for the strings.

The reduced costs of a walk $P$ from $s$ to $t$ telescope: each inner vertex appears once with the sign $+$ and once with the sign $-$. Hence
$$ c_\pi(P) = c(P) + \pi(s) - \pi(t) . $$ {#eq:spst-telescope}
The correction depends on the two ends only. So $c$ and $c_\pi$ have the same shortest paths, and each cycle has the same cost for both. This is @prop:gra-johnson, where the function is called $h$. In C4 the reduced cost of a column subtracts multipliers of the rows (@def:lpsx-reduced-cost). It is the same number, if the column of the arc $(v, w)$ has the entry $1$ in the row $w$ and $-1$ in the row $v$.

::: pitfall pit:spst-sign (Two signs are in use)
Some books define a potential with the opposite sign, $\pi(v) - \pi(w) \le c(a)$. Then the numbers fall along a path, and $\pi(s) - \pi(t)$ is the bound. In this volume the potential *rises* along a path by at most the cost. Test the sign with one arc before you use a formula from another book.
:::

Which costs have a feasible potential? If $\pi$ is feasible, then each cycle $C$ has $c(C) = c_\pi(C) \ge 0$. So there is no [[negative-cycle|negative cycle]]. Conversely, let there be no negative cycle. Add a new vertex $q$ and an arc of cost 0 from $q$ to each vertex. By @prop:gra-johnson the distances $\pi(v) = \delta(q, v)$ satisfy @eq:spst-potential. The algorithm of Bellman and Ford computes them, or finds a negative cycle (@thm:gra-bellman-ford). *So a feasible potential exists if and only if there is no negative cycle.* If the costs are integers, these distances are integers.

## The largest difference

::: theorem thm:spst-duality (Shortest paths and potentials) {lean="none: exercise exr:spst-lean-potential proves the inequality for walks in a graph"}
Let $D$ be a digraph with real costs $c$ and without a negative cycle, and let $t$ be reachable from $s$. Then
$$ \delta(s, t) = \max \{ \pi(t) - \pi(s) : \pi \text{ is a feasible potential} \} . $$
If the costs are integers, the maximum is attained by a potential with integer values.
:::

::: proof
Let $\pi$ be a feasible potential and $P$ a walk from $s$ to $t$. By @eq:spst-telescope, $c(P) - (\pi(t) - \pi(s)) = c_\pi(P) \ge 0$. So $\pi(t) - \pi(s) \le \delta(s, t)$.

For the equality we need one good potential. Let $\rho$ be any feasible potential. It exists since there is no negative cycle, and for integer costs we take an integer one. Let $d(v)$ be the distance from $s$ to $v$ for the reduced costs $c_\rho \ge 0$. It can be $\infty$, but $d(t)$ is finite. Cut the distances off at the height $d(t)$, and add:
$$ \pi(v) = \rho(v) + \min(d(v), d(t)) . $$ {#eq:spst-cut-off}
To see that $\pi$ is feasible, let $a = (v, w)$ be an arc, and write $d'(v) = \min(d(v), d(t))$. We claim $d'(w) - d'(v) \le c_\rho(a)$. If $d(v) \ge d(t)$, the left side is at most 0. If $d(v) < d(t)$, then $d'(w) \le d(w) \le d(v) + c_\rho(a) = d'(v) + c_\rho(a)$. Now
$$ \pi(w) - \pi(v) = \rho(w) - \rho(v) + d'(w) - d'(v) \le \rho(w) - \rho(v) + c_\rho(a) = c(a) . $$
Since $d(s) = 0$, we have $\pi(t) - \pi(s) = \rho(t) - \rho(s) + d(t)$. By @eq:spst-telescope for a shortest path, this is $\delta(s, t)$.
:::

The proof cuts off the distances because some vertices may not be reachable from $s$. Where all distances $\delta(s, v)$ are finite, the function $\pi(v) = \delta(s, v)$ is itself a solution.

Complementary slackness has a simple form here. Let $\pi$ be a potential with the largest difference. By @eq:spst-telescope a walk $P$ from $s$ to $t$ costs $\delta(s, t) + c_\pi(P)$. *So $P$ is shortest exactly when each of its arcs is tight.* And $c_\pi(a)$ tells how much a walk loses at least if it uses the arc $a$.

::: example ex:spst-route (The route from A to G)
Take the map as a digraph with 24 arcs, and the potential $\pi(v) = 15 - \delta(v, G)$. Its values for A to H are $0, 3, 6, 11, 7, 9, 15, 3$. We know $\pi(G) - \pi(A) = 15$. Look at the reduced costs of three ways.

| way | reduced costs of its arcs | sum | length |
| --- | --- | --- | --- |
| A, C, D, G | 0, 0, 0 | 0 | 15 |
| A, B, E, D, G | 2, 0, 0, 0 | 2 | 17 |
| A, B, C, D, G | 2, 2, 0, 0 | 4 | 19 |

For the arc from A to B the number is $5 + 0 - 3 = 2$. Whoever goes from A to B has lost 2 kilometers at this moment, also if all other choices are perfect. @fig:spst-potential shows the three ways.
:::

::: figure fig:spst-potential {fig=c7-spst-potential width=0.8}
Three ways from A to G. The horizontal coordinate is the length so far, and the vertical one is the potential $\pi(v) = 15 - \delta(v, G)$. No step is steeper than the diagonal. The solid way A, C, D, G stays on it. The dashed way A, B, E, D, G ends 2 to the right of it, and the dotted way A, B, C, D, G ends 4 to the right. This horizontal gap is the sum of the reduced costs.
:::

## The linear program behind it

Let $\delta^-(v)$ be the set of the arcs that enter $v$, and $\delta^+(v)$ the set of the arcs that leave $v$. Loops belong to neither. For $s \ne t$ let one unit flow from $s$ to $t$:
$$ \min cx \quad \text{subject to} \quad x \ge 0, \quad x(\delta^-(v)) - x(\delta^+(v)) = \begin{cases} 1 & \text{if } v = t, \\ -1 & \text{if } v = s, \\ 0 & \text{otherwise}. \end{cases} $$ {#eq:spst-flow}
The incidence vector of a path from $s$ to $t$ is feasible, and its value is the cost of the path. The rules of @prop:pldy-duality give the dual. It has a free unknown $\pi(v)$ for each vertex, the constraint $\pi(w) - \pi(v) \le c(a)$ for each arc, and the objective function $\pi(t) - \pi(s)$ to maximize. So @thm:spst-duality says that the program @eq:spst-flow has an optimal solution that is a path. It also shows what happens without the hypotheses.

- *$t$ is not reachable, and there is no negative cycle.* Let $U$ be the set of the vertices that are not reachable from $s$. No arc enters $U$. So we can add any number $M \ge 0$ to $\pi$ on $U$, and $\pi$ stays feasible. The difference $\pi(t) - \pi(s)$ has no upper bound, and @eq:spst-flow is infeasible.
- *$t$ is reachable, and there is a negative cycle.* Then no potential is feasible. The program @eq:spst-flow is unbounded, because we can add the incidence vector of the cycle again and again.

If $t$ is not reachable and there is a negative cycle, both programs are infeasible.

::: pitfall pit:spst-negative-cycle (A negative cycle far away)
Let a digraph have the arc $s \to t$ of cost 5, and a negative cycle that cannot be reached from $s$. The distance $\delta(s, t) = 5$ is finite, but there is no feasible potential, and the program @eq:spst-flow is unbounded. The remedy is to delete each vertex that is not on a walk from $s$ to $t$. This does not change $\delta(s, t)$. If a negative cycle is still there, then $\delta(s, t) = -\infty$, and otherwise the theorem applies.
:::

## A search with a guess

The algorithm of Dijkstra looks at the vertices in the order of their distance from $s$. It goes in all directions, also away from $t$. Suppose that we have a guess $h(v)$ of the remaining distance from $v$ to $t$. Then it is natural to continue at the vertex where the distance so far plus the guess is smallest. When is this correct?

We ask two things of the guess:
$$ h(t) = 0 \quad \text{and} \quad h(v) \le c(a) + h(w) \ \text{ for each arc } a = (v, w) . $$ {#eq:spst-guess}
The second one says that a step cannot lower the guess by more than its cost. Adding the inequalities along a walk from $v$ to $t$ gives $h(v) \le \delta(v, t)$: the guess is never too large. In the words of this section, *$-h$ is a feasible potential*, and its reduced costs are
$$ c_{-h}(a) = c(a) - h(v) + h(w) \ge 0 . $$

::: algorithm alg:spst-astar (A* search) {lean="none: checked by the Go tests"}
Input: a digraph with real costs $c$, two vertices $s$ and $t$, and a guess $h$ with @eq:spst-guess.
1. Put $d[s] = 0$ and $d[v] = \infty$ for each other vertex. No vertex is finished.
2. Among the vertices that are not finished and have $d[v] < \infty$, choose a vertex $u$ with the smallest $d[u] + h(u)$. If there is none, stop and say that $t$ is not reachable.
3. Finish $u$. If $u = t$, stop, return $d[t]$, and go back along the last arcs to find a path.
4. For each arc $a = (u, w)$ with $d[u] + c(a) < d[w]$, where $w$ is not finished, put $d[w] = d[u] + c(a)$ and note $a$ as the last arc of $w$. Go to 2.
:::

This method is called **A* search**. With $h = 0$ and nonnegative costs it is the algorithm of Dijkstra that stops at $t$.

::: theorem thm:spst-astar (A guess makes the search smaller) {lean="none: Mathlib has no graph search algorithms; checked by the Go tests"}
Let $D$ have $n$ vertices and $m$ arcs, and let $h$ satisfy @eq:spst-guess.

1. @alg:spst-astar stops after at most $n$ rounds and $O(n^2 + m)$ steps. It returns $\delta(s, t)$ and a shortest path, or it says correctly that $t$ is not reachable from $s$.
2. Let $t$ be reachable and $K = \delta(s, t)$. Each finished vertex $v$ has $d[v] = \delta(s, v)$ and $\delta(s, v) + h(v) \le K$. Each vertex $v$ with $\delta(s, v) + h(v) < K$ is finished.
3. Let $h'$ be another guess with @eq:spst-guess, $h' \le h$, and let $t$ be reachable. If the search with $h$ finishes $v$ and the search with $h'$ does not, then $\delta(s, v) + h(v) = \delta(s, v) + h'(v) = K$.
:::

::: proof
Since $-h$ is a feasible potential, there is no negative cycle.

1. Put $d'[v] = d[v] - h(s) + h(v)$. Then a round chooses the unfinished vertex with the smallest $d'[u]$. The comparison in step 4 is the same as $d'[u] + c_{-h}(a) < d'[w]$. So the run is a run of the algorithm of Dijkstra with the costs $c_{-h} \ge 0$. By @thm:dijkstra-correct, which holds for digraphs too (@sec:gra-bellman-ford), $d'[u]$ is the distance from $s$ to $u$ for $c_{-h}$ when $u$ is finished. By @eq:spst-telescope the distance for $c$ is $d'[u] + h(s) - h(u) = d[u]$, with the same shortest paths. If no vertex can be chosen, then all reachable vertices are finished, and $t$ is not among them. Each round finishes one vertex, and it compares at most $n$ numbers. All executions of step 4 together look at each arc at most once.
2. The values $d'[u]$ of the chosen vertices never fall. For $u$ had the smallest value, and each new value is $d'[u] + c_{-h}(a) \ge d'[u]$. The last chosen vertex is $t$, with $d'[t] = K - h(s)$. So each finished $v$ has $\delta(s, v) - h(s) + h(v) \le K - h(s)$. Now let $\delta(s, v) + h(v) < K$, and suppose that $v$ is not finished at the end. Take a shortest path from $s$ to $v$, and let $w$ be its first vertex that is not finished. It is not $s$, which is chosen first. Its predecessor $u$ was finished with the right distance. The vertex $u$ is not $t$, since the distances for $c_{-h}$ do not fall along the path, and at $v$ the distance is smaller than $d'[t]$. So the search looked at the arc from $u$ to $w$, and $d'[w]$ is the distance from $s$ to $w$ for $c_{-h}$. Hence $d'[w] \le \delta(s, v) - h(s) + h(v) < d'[t]$, since the costs $c_{-h}$ are nonnegative. So the last round would have chosen $w$ and not $t$, a contradiction.
3. By part 2 for $h$ and for $h'$ we have $K \ge \delta(s, v) + h(v) \ge \delta(s, v) + h'(v) \ge K$.
:::

So a larger guess finishes the same vertices or fewer, up to vertices whose sum is exactly $K$. For these, the rule for ties decides. Let the costs be nonnegative and $h \ge 0$, and compare with Dijkstra, where $h' = 0$. The exceptions have $\delta(s, v) = K$ and $h(v) = 0$. So there are none if $h(v) > 0$ for each $v \ne t$. If $t$ is reachable from each vertex, the best guess is the true remaining distance $h(v) = \delta(v, t)$, and then all finished vertices lie on shortest paths from $s$ to $t$.

::: example ex:spst-guess-map (A guess for the map)
In the picture of @fig:gopt-opening the length of each road is the horizontal plus the vertical distance of its ends. Let $h(v)$ be the same distance from $v$ to G, along the two axes. By the triangle inequality for this distance, @eq:spst-guess holds.

| town | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| guess $h$ | 15 | 10 | 9 | 4 | 6 | 6 | 0 | 10 |
| distance to G | 15 | 12 | 9 | 4 | 8 | 6 | 0 | 12 |

Start in A. Then B, C and H are open, with the sums $5 + 10$, $6 + 9$ and $5 + 10$, all equal to 15. Our program breaks ties by the largest distance so far, so it takes C. Then D has the sum $11 + 4 = 15$ and F has $11 + 6 = 17$. It takes D and then G. Four towns are finished. The search of Dijkstra finishes all eight. With another rule for ties, B, H and E can be finished too, since their sums are exactly 15. F is never finished.
:::

The search also gives the dual solution. By @eq:spst-cut-off with $\rho = -h$, and up to the constant $h(s)$, the function
$$ \pi(v) = \min(d[v] + h(v), \ d[t]) - h(v) $$ {#eq:spst-search-potential}
is a feasible potential with $\pi(t) - \pi(s) = \delta(s, t)$. Here $d[v]$ is the value at the end of the search. This works for an unfinished vertex too: for it both $d[v] + h(v)$ and $\delta(s, v) + h(v)$ are at least $d[t]$, so the minimum is $d[t]$. In the example we get $\pi = (0, 5, 6, 11, 9, 9, 15, 5)$.

Here is the loop of the program. It takes the smallest sum by looking at all vertices.

```go file=examples/C7/paths/search.go region=search
for !done[t] {
    u := -1
    for v := range d.N { // the open vertex with the smallest sum of distance and guess
        if done[v] || r.Dist[v] == None {
            continue
        }
        if u < 0 || r.Dist[v]+guess[v] < r.Dist[u]+guess[u] ||
            r.Dist[v]+guess[v] == r.Dist[u]+guess[u] && r.Dist[v] > r.Dist[u] {
            u = v
        }
    }
    if u < 0 {
        return r // t is not reachable from s
    }
    done[u] = true
    r.Finished = append(r.Finished, u)
    for _, i := range out[u] {
        if a := d.Arcs[i]; !done[a.To] && r.Dist[u]+a.Cost < r.Dist[a.To] {
            r.Dist[a.To], r.Last[a.To] = r.Dist[u]+a.Cost, i
        }
    }
}
```

@fig:spst-astar compares two guesses on a grid with a wall.

::: figure fig:spst-astar {fig=c7-spst-astar width=0.95}
Two searches from $s$ to $t$ on a grid with $26 \cdot 13$ points and unit costs. The wall, drawn as a thick bracket, takes 13 points and is open to the left. The large dots are finished, the small ones are not. The line is a shortest path with 22 steps. Left: with the guess 0 the search finishes 284 of the 325 points. Right: the guess is the horizontal plus the vertical distance to $t$, and 74 points are finished.
:::

With the guess $\max(\lvert x_v - x_t \rvert, \lvert y_v - y_t \rvert)$, the larger one of the two distances, the search finishes 175 points. This guess is between the other two, and so is the number. The guess does not know the wall. The search runs into the bracket, fills it, and goes around it.

::: check chk:spst-potentials
1. In @ex:spst-route, compute the reduced costs of the way A, H, E, D, G and of the arc from D back to C.
2. A digraph has the vertices $v$ and $w$, an arc $v \to w$ of cost 3 and an arc $w \to v$ of cost $-2$. Which values can $\pi(w) - \pi(v)$ have? What changes if the second cost is $-4$?
3. Which towns does the search on the map finish with the guess $h(v) = \delta(v, G)$? Does the rule for ties matter?
:::
