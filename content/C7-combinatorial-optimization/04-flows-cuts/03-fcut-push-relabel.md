---
title: Push and relabel
---

The algorithms of D12 look for a whole path from $s$ to $t$ and then send flow along it. Here is a different picture. Pour as much water as possible into the network at $s$. Each vertex stands at a height, and water runs only downhill along the arcs. If a vertex holds water and has no way down, lift it a little. In the end the water has reached $t$ or has run back to $s$. No step looks further than from one vertex to its neighbors.

## Preflows and heights

::: definition def:fcut-preflow (Preflow and height function)
Let $s \ne t$ be vertices of a digraph $D$ with finite capacities $u \ge 0$. A *preflow* is a function $f$ on the arcs with $0 \le f \le u$ and $\operatorname{ex}_f(v) \ge 0$ for each $v \ne s$. A vertex $v \ne s, t$ with $\operatorname{ex}_f(v) > 0$ is *active*. A *height function* for $f$ is a function $h$ from $V$ to the nonnegative integers with $h(s) = n$, $h(t) = 0$ and
$$ h(v) \le h(w) + 1 \quad \text{for each arc } (v, w) \text{ of the residual network } D_f . $$ {#eq:fcut-valid}
:::

So a preflow can bring more into a vertex than it takes out. A preflow without an active vertex is a flow. The condition @eq:fcut-valid says that a residual arc goes down by at most one step. It can go up as far as it likes.

*If a height function exists, then $D_f$ has no path from $s$ to $t$.* Such a path has at most $n - 1$ arcs and must go down from $n$ to 0. That needs at least $n$ arcs. So the algorithm keeps the certificate from the beginning, and works to make the preflow a flow. The algorithm of Ford and Fulkerson does the opposite. It always has a flow, and gets the certificate at the end.

::: algorithm alg:fcut-push-relabel (Push and relabel) {lean="none: checked by the Go tests"}
Input: a digraph $D = (V, A)$ without loops, with finite capacities $u \ge 0$, and vertices $s \ne t$.

1. Put $f(a) = u(a)$ for each arc $a$ that leaves $s$, and $f(a) = 0$ for all other arcs. Put $h(s) = n$ and $h(v) = 0$ for $v \ne s$.
2. While there is an active vertex, choose one, call it $v$, and do one of these.
   - *Push.* If a residual arc $e = (v, w)$ has $h(v) = h(w) + 1$, send $\min(\operatorname{ex}_f(v), \text{room of } e)$ units along $e$.
   - *Relabel.* If there is no such arc, put $h(v) = 1 + \min h(w)$, over all residual arcs $(v, w)$.
3. Return $f$.
:::

This is the **push-relabel algorithm**. Loops never help, so we leave them out. A push is *saturating* if it uses the whole room of the arc.

::: example ex:fcut-push-run (Nine steps)
Take the network from the beginning of @sec:fcut-program, with $u(sa) = 4$, $u(sb) = 2$, $u(ab) = 2$, $u(at) = 1$ and $u(bt) = 3$. Here $n = 4$. The start fills $sa$ and $sb$. We always take the vertex that has been active for the longest time.

| step | what happens | excess of $a$, $b$, $t$ | heights of $a$, $b$ |
| --- | --- | --- | --- |
| start | $h(s) = 4$ | 4, 2, 0 | 0, 0 |
| 1 | relabel $a$ | 4, 2, 0 | 1, 0 |
| 2 | push 2 from $a$ to $b$ | 2, 4, 0 | 1, 0 |
| 3 | push 1 from $a$ to $t$ | 1, 4, 1 | 1, 0 |
| 4 | relabel $a$ | 1, 4, 1 | 5, 0 |
| 5 | push 1 from $a$ to $s$ | 0, 4, 1 | 5, 0 |
| 6 | relabel $b$ | 0, 4, 1 | 5, 1 |
| 7 | push 3 from $b$ to $t$ | 0, 1, 4 | 5, 1 |
| 8 | relabel $b$ | 0, 1, 4 | 5, 5 |
| 9 | push 1 from $b$ to $s$ | 0, 0, 4 | 5, 5 |

After step 3 the arcs $ab$ and $at$ are full. The only residual arc out of $a$ is the reverse arc to $s$, at the height 4. So $a$ jumps to 5, and the water runs back. @fig:fcut-preflow shows this moment. The flow at the end has the value 4. The vertices at the heights 4 and 5 form the set $\{s, a, b\}$, and this is the smallest cut.
:::

::: figure fig:fcut-preflow {fig=c7-fcut-preflow width=0.95}
The run of @ex:fcut-push-run before and after step 4. The vertical position of a vertex is its height, and the number in the circle at a vertex is its excess. The arrows are the residual arcs with their room. Left: no arrow goes down from $a$. Right: $a$ has the height 5, and one unit can run down to $s$. No arrow goes down by more than one step.
:::

## Why it stops, and how fast

::: theorem thm:fcut-push-relabel (Goldberg and Tarjan) {lean="none: Mathlib has no network flows; checked by the Go tests"}
Let $D$ have $n$ vertices and $m \ge 1$ arcs. For all finite real capacities and for each choice of the active vertices, @alg:fcut-push-relabel stops with a largest flow. It makes fewer than $2n^2$ relabels, at most $2nm$ saturating pushes, and at most $2n^2 + 4n^2m$ other pushes. With lists of the residual arcs it needs $O(n^2 m)$ steps, where a step is an arithmetic operation, a comparison, or a look at one entry of a list.
:::

::: proof
*The invariants.* At all times $f$ is a preflow and $h$ is a height function for $f$. At the start this holds: no residual arc leaves $s$, since the arcs out of $s$ are full and the arcs into $s$ are empty. All other vertices have the height 0. A push along $(v, w)$ sends at most the excess of $v$, so the excess stays nonnegative. It can create the residual arc $(w, v)$, and this arc goes up. A relabel happens only if $h(v) \le h(w)$ for all residual arcs $(v, w)$. So $h(v)$ grows by at least 1. The new height satisfies @eq:fcut-valid for the arcs out of $v$, and for the arcs into $v$ it only helps. The heights of $s$ and $t$ never change.

*Water can always go back.* Let $\operatorname{ex}_f(v) > 0$ with $v \ne s$, and let $R$ be the set of the vertices that $v$ reaches in $D_f$. We claim $s \in R$. Suppose not. No residual arc leaves $R$, so $f(a) = 0$ for each arc $a$ that enters $R$. Add up the excesses over $R$. The arcs inside of $R$ cancel, and
$$ \sum_{w \in R} \operatorname{ex}_f(w) = f(\delta^-(R)) - f(\delta^+(R)) \le 0 . $$
But all vertices of $R$ have a nonnegative excess, and $v$ has a positive one. This is a contradiction. So a path in $D_f$ leads from $v$ to $s$. In particular an active vertex has a residual arc out of it, and the minimum in the relabel step exists.

*Relabels.* When $v$ is relabeled, it is active. The path from $v$ to $s$ has at most $n - 1$ arcs, and each one goes down by at most 1. So $h(v) \le h(s) + n - 1 = 2n - 1$. Heights only grow. The $n - 2$ inner vertices have at most $2n - 1$ relabels each, and this is fewer than $2n^2$ in total.

*Saturating pushes.* Let $e = (v, w)$ be a forward or a reverse arc. After a saturating push along $e$ it has no room, until a push goes in the other direction. That needs $h(w) = h(v) + 1$. For the next push along $e$ we need $h(v) = h(w) + 1$ again. So between two saturating pushes along $e$ the height of $v$ grows by at least 2. It is between 1 and $2n - 1$ at each push from $v$, so there are at most $n$ saturating pushes along $e$. There are $2m$ forward and reverse arcs, so there are at most $2nm$ in total.

*Other pushes.* Let $\Phi$ be the sum of the heights of all active vertices. At the start $\Phi = 0$, and always $\Phi \ge 0$. A push from $v$ to $w$ that is not saturating takes the whole excess of $v$. So $v$ stops being active, and perhaps $w$ with the height $h(v) - 1$ becomes active. Hence $\Phi$ falls by at least 1. A saturating push raises $\Phi$ by at most $2n - 1$, because at most one new vertex becomes active. All relabels together raise $\Phi$ by at most $(n - 2)(2n - 1) \le 2n^2$. What falls must have risen before. So there are at most $2n^2 + (2n - 1) \cdot 2nm \le 2n^2 + 4n^2m$ other pushes.

*The result.* All three counts are finite, so the algorithm stops. Then no vertex is active, and $f$ is a flow. Since a height function exists, $D_f$ has no path from $s$ to $t$, and $f$ is a largest flow by @thm:flw-max-flow-min-cut.

*Steps.* For each vertex $v$ keep a list of the forward and reverse arcs that start in $v$, with a mark at one of them. To handle $v$, look at the marked arc. If it allows a push, push. If not, move the mark to the next arc. At the end of the list relabel $v$ and put the mark back to the first arc. An arc that the mark has passed is of no use until the next relabel of $v$. Such an arc had no room, or it did not go down. Room comes back only by a push from $w$ to $v$, and then $w$ is above $v$. And as long as $v$ stays, an arc that does not go down cannot start to go down, because heights only grow. So the mark finds every possible push. The mark runs through each list at most $2n$ times, and a relabel reads the list once more. All lists together have $2m$ entries. This is $O(nm)$, and each push costs $O(1)$. The pushes that are not saturating dominate: $O(n^2 m)$.
:::

This is the loop for one active vertex $v$ in Go. The number `next[v]` is the mark.

```go file=examples/C7/flows/pushrelabel.go region=discharge
for excess[v] > 0 {
    if next[v] == len(r.Out[v]) { // no residual arc of v leads down: relabel
        old := height[v]
        height[v] = 2 * d.N
        for _, e := range r.Out[v] {
            if _, w := r.Ends(e); r.Room[e] > 0 {
                height[v] = min(height[v], height[w]+1)
            }
        }
        next[v] = 0
        r.relabeled(v, old, rule)
        continue
    }
    e := r.Out[v][next[v]]
    r.Seen++
    if _, w := r.Ends(e); r.Room[e] > 0 && height[v] == height[w]+1 {
        x := min(excess[v], r.Room[e])
        r.pushed(v, w, x, x == r.Room[e])
        push(e, x)
    } else {
        next[v]++ // this arc is of no use before the next relabel of v
    }
}
```

## Better rules

The theorem allows each order of the active vertices. The bound improves if we choose well.

- *First in, first out.* Keep the active vertices in a queue, and always empty the first one as far as possible. Then there are $O(n^3)$ steps. This is @exr:fcut-fifo.
- *Highest vertex.* Always take an active vertex with the largest height. Then there are $O(n^2 \sqrt m)$ steps, and this bound cannot be improved. We state this result of Cheriyan and Maheshwari [@cheriyan1989] and do not prove it.

For dense networks, with $m$ close to $n^2$, both bounds are $O(n^3)$. The algorithm of Dinitz has the bound $O(n^2 m)$ (@alg:flw-dinitz), which is $O(n^4)$ there.

In practice a third idea matters more. A run has two parts. First the water goes down to $t$. When $t$ can take no more, the rest must climb above the height $n$ to run back to $s$. The heights can climb one by one, and this is slow. But suppose that at some moment no vertex has the height $k$, with $0 < k < n$. This is a *gap*. A residual arc goes down by at most 1, so no water from above the gap can reach $t$ any more. Lift all vertices with $k < h(v) < n$ at once to the height $n + 1$. Condition @eq:fcut-valid survives: a residual arc from a lifted vertex ends above the gap too, so its end now has at least the height $n$. In @sec:fcut-computing this rule saves more than nine tenths of the steps on some networks.

::: pitfall pit:fcut-preflow-value (The value in the middle of a run)
During the run the excess of $t$ grows, but it is not the value of a flow. The preflow must first give its excess back to $s$. If you need only the smallest cut, you can stop earlier. As soon as no active vertex can reach $t$ in $D_f$, the vertices that cannot reach $t$ form a smallest cut (@exr:fcut-preflow-not-flow has a small case).
:::

::: check chk:fcut-push-relabel
1. In @ex:fcut-push-run raise the capacity of $at$ from 1 to 2. Which steps change, and what is the value of the flow?
2. Why does the algorithm put $h(s) = n$ and not $h(s) = n - 1$?
3. Where does the proof use that the active vertex has positive excess, when it bounds the heights?
:::
