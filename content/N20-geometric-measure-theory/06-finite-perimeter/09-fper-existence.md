---
title: A set of least perimeter
---

A wire is a closed curve, and a soap film that spans it tries to have a small area. We ask a question of this kind for sets. Fix a set outside an open set $A$. How can we fill in $A$ such that the perimeter is as small as possible? With compactness and lower semicontinuity the existence proof is short.

## Existence

Let $A \subset \mathbb{R}^n$ be open and bounded, and let $E_0$ have locally finite perimeter in $\mathbb{R}^n$. The set $E_0$ is the *data*. Let $\mathcal{A}$ be the class of all measurable sets $E$ that agree with $E_0$ outside $A$, so $|(E \Delta E_0) \setminus A| = 0$. Which part of the boundary do we count? The perimeter $P(E; A)$ is a bad choice. The set $E_0 \setminus A$ has $P(E_0 \setminus A; A) = 0$, and its boundary on $\partial A$ is not counted. A jump on $\partial A$ must cost something. So we count the perimeter in a larger open set $U$.

::: theorem thm:fper-plateau (Sets of least perimeter)
Let $U$ be a bounded open set with $\overline{A} \subset U$.

1. There is a set $E \in \mathcal{A}$ with $P(E; U) \le P(F; U)$ for all $F \in \mathcal{A}$.
2. The sets with this property are the same for every bounded open set $U$ that contains $\overline{A}$.
:::

::: proof
*Part 1.* Let $m$ be the infimum of $P(F; U)$ over $F \in \mathcal{A}$. It is finite, because $E_0 \in \mathcal{A}$ and $U$ is bounded. Take $E_h \in \mathcal{A}$ with $P(E_h; U) \to m$. By part 2 of @thm:fper-compactness a subsequence converges in $L^1_{\mathrm{loc}}(U)$ to a set $E \subset U$. For a compact set $K \subset U$ we have
$$ |(E \Delta E_0) \cap K \setminus A| = \lim_{h \to \infty} |(E_h \Delta E_0) \cap K \setminus A| = 0 . $$ {#eq:fper-keeps-data}
So $E$ agrees with $E_0$ on $U \setminus A$. Outside $U$ we define $E$ as $E_0$. Then $E \in \mathcal{A}$, and @prop:fper-semicontinuous gives $P(E; U) \le m$.

*Part 2.* Let $U \subset U'$ be two such sets, and let $F \in \mathcal{A}$ with $P(F; U) < \infty$. In the open set $W = \mathbb{R}^n \setminus \overline{A}$ the set $F$ is equal to $E_0$ up to a null set. The sets $U$ and $W$ cover $\mathbb{R}^n$, so with a partition of unity $F$ has locally finite perimeter in $\mathbb{R}^n$. The measures $D1_F$ and $D1_{E_0}$ agree on $W$, and $U' \setminus U \subset W$. Hence
$$ P(F; U') = P(F; U) + P(E_0; U' \setminus U) . $$ {#eq:fper-other-window}
The last number does not depend on $F$, and it is finite. If $P(F; U) = \infty$, then also $P(F; U') = \infty$. So $U$ and $U'$ have the same sets of least perimeter. For two arbitrary sets $U_1$ and $U_2$ compare both with $U_1 \cap U_2$.
:::

As in @eq:fper-other-window we have $P(F; U) = P(F; \overline{A}) + P(E_0; U \setminus \overline{A})$. So we minimize $P(F; \overline{A})$, the perimeter in the closed set.

The theorem says nothing about uniqueness, and the boundary of $E$ can touch $\partial A$. Let $A = \{ 1 < |x| < 2 \}$ and $E_0 = B(0, 1)$. Each $F \in \mathcal{A}$ contains the ball $B(0, 1)$, up to a null set, and lies in $\overline{B}(0, 2)$. So $P(F) \ge P(B(0, 1))$ by @exr:fper-convex. So $E_0$ is a set of least perimeter, and its whole boundary lies on $\partial A$.

::: example ex:fper-two-arcs (Two arcs on a circle)
Let $A$ be the open unit disc and $0 < \alpha < 90°$. The data are the double cone $E_0 = \{ |y| < |x| \tan \alpha \}$. On the circle $E_0$ has two arcs, with the end points $(\pm c, \pm s)$ for $c = \cos \alpha$ and $s = \sin \alpha$. Two sets in $\mathcal{A}$ use straight chords:

- $E_1$ is $\{ |x| > c \}$ in $A$. Its boundary in $\overline{A}$ is two vertical chords, with the total length $4s$.
- $E_2$ is $\{ |y| < s \}$ in $A$. Its boundary in $\overline{A}$ is two horizontal chords, with the total length $4c$.

The data themselves have the length $4$ in $\overline{A}$. We show that every $E \in \mathcal{A}$ has $P(E; \overline{A}) \ge 4 \min(s, c)$. So $E_1$ is a set of least perimeter for $\alpha \le 45°$, and $E_2$ for $\alpha \ge 45°$. For $\alpha = 45°$ both are sets of least perimeter.

*A field that proves it.* Let $\alpha \le 45°$, so $s \le c$. Give the points $(c, s)$ and $(-c, -s)$ the value $s$, and the points $(c, -s)$ and $(-c, s)$ the value $-s$. Two of the points with different values have at least the distance $2s$. So this function on four points has the Lipschitz constant $1$, and it extends to a function $\psi \colon \mathbb{R}^2 \to \mathbb{R}$ with the Lipschitz constant $1$ by McShane's formula $\psi(z) = \min_p \big( \psi(p) + |z - p| \big)$. Let $\psi_\varepsilon = \psi * \rho_\varepsilon$ and
$$ X = (-\partial_y \psi_\varepsilon, \ \partial_x \psi_\varepsilon) , \qquad \operatorname{div} X = 0 , \qquad |X| \le 1 . $$
Let $\zeta \in C_c^\infty(\mathbb{R}^2)$ be $1$ near $\overline{A}$. Let $E \in \mathcal{A}$ with finite $P(E; \overline{A})$. The integrals of $\operatorname{div}(\zeta X)$ over $E$ and over $E_1$ are equal. The sets differ only in $A$, up to a null set, and the divergence is $0$ there. Outside $\overline{A}$ the measures of $E$ and of $E_1$ agree. So @eq:fper-normal gives
$$ P(E; \overline{A}) \ge \int_{\overline{A}} X \cdot \nu_E \, d|D1_E| = \int_{\overline{A}} X \cdot \nu_{E_1} \, d|D1_{E_1}| . $$ {#eq:fper-calibration}
On the right chord $E_1$ has the outer normal $(-1, 0)$, and $X \cdot \nu_{E_1} = \partial_y \psi_\varepsilon$. On the left chord it is $-\partial_y \psi_\varepsilon$. The two integrals are differences of values at end points. Because $|\psi_\varepsilon - \psi| \le \varepsilon$, they are at least $2s - 2\varepsilon$ each. Let $\varepsilon \to 0$.

For $\alpha > 45°$ turn the plane by $90°$ and take complements. This changes $\alpha$ to $90° - \alpha$, and it changes $E_2$ to $E_1$.
:::

The method of the example is general. Let $X$ be a field of class $C^1$ near $\overline{A}$ with $|X| \le 1$ and $\operatorname{div} X = 0$. If it is the outer normal of one set in $\mathcal{A}$ on the boundary of this set in $\overline{A}$, then this set has the least perimeter. @fig:fper-cut (a) shows $E_1$ for $\alpha = 35°$.

::: figure fig:fper-cut {fig=n20-fper-cut width=0.95}
(a) The set $E_1$ of @ex:fper-two-arcs for $\alpha = 35°$. The dashed lines are the data in $A$. (b) The same problem for pixels with the side $\frac18$. The pixels with the center in $A$ are free, and the minimum cut for eight neighbors chooses them.
:::

## A minimum cut

A computer can solve this problem for sets of pixels. The perimeter becomes a sum over pairs of neighbors: a pair costs something if one pixel is in the set and the other one is not. Then the problem is one about a network.

Let $N$ be a finite set of *nodes*, here the pixels. For pairs $p, q$ of nodes there is a *cost* $c(p, q) = c(q, p) \ge 0$. Some nodes are fixed as black and some as white. An *admissible* set $S \subset N$ contains all black nodes and no white node. Its cost is
$$ c(S) = \sum_{p \in S, \ q \notin S} c(p, q) . $$ {#eq:fper-cut-cost}
A *minimum cut* is an admissible set of least cost. The algorithm sends a flow from the black nodes to the white nodes until no more fits.

::: algorithm alg:fper-min-cut (Minimum cut)
Input: nodes, integer costs $c(p, q) = c(q, p) \ge 0$, and the black and the white nodes. Output: the least cost and the smallest minimum cut.

1. Set $a(p, q) = c(p, q)$ for all ordered pairs. This is the amount that still fits from $p$ to $q$. Set the flow to $0$.
2. Find the set $S$ of all nodes that can be reached from a black node by steps from $p$ to $q$ with $a(p, q) > 0$. Search in the order of the number of steps.
3. If $S$ contains no white node, stop. The flow is the least cost, and $S$ is the smallest minimum cut.
4. Otherwise take the path that was found to a white node. Let $\delta$ be the smallest $a(p, q)$ on it. On each step from $p$ to $q$ subtract $\delta$ from $a(p, q)$ and add $\delta$ to $a(q, p)$. Add $\delta$ to the flow, and go to 2.
:::

```go file=examples/N20/perimeter/perimeter.go region=mincut
// Pair joins the nodes A and B. A cut between them costs Cap.
type Pair struct{ A, B, Cap int }

// MinCut returns the least cost of a set of nodes that contains all nodes in
// black and none in white, and the smallest set with this cost.
func MinCut(nodes int, pairs []Pair, black, white []bool) (int, []bool) {
    at := make([][]int, nodes) // the pairs at a node: 2k from A to B, 2k+1 back
    free := make([]int, 2*len(pairs))
    for k, p := range pairs {
        at[p.A], at[p.B] = append(at[p.A], 2*k), append(at[p.B], 2*k+1)
        free[2*k], free[2*k+1] = p.Cap, p.Cap
    }
    end := func(e int) int { // the node to which e goes
        if e%2 == 0 {
            return pairs[e/2].B
        }
        return pairs[e/2].A
    }
    for flow := 0; ; {
        seen, from, queue := make([]bool, nodes), make([]int, nodes), []int{}
        for v := range nodes {
            if black[v] {
                seen[v], from[v], queue = true, -1, append(queue, v)
            }
        }
        last := -1
        for i := 0; i < len(queue) && last < 0; i++ {
            for _, e := range at[queue[i]] {
                if w := end(e); free[e] > 0 && !seen[w] {
                    seen[w], from[w], queue = true, e, append(queue, w)
                    if white[w] {
                        last = w
                        break
                    }
                }
            }
        }
        if last < 0 {
            return flow, seen
        }
        push := math.MaxInt
        for v := last; from[v] >= 0; v = end(from[v] ^ 1) {
            push = min(push, free[from[v]])
        }
        for v := last; from[v] >= 0; v = end(from[v] ^ 1) {
            free[from[v]] -= push
            free[from[v]^1] += push
        }
        flow += push
    }
}
```

::: proposition prop:fper-min-cut (The algorithm is right)
The algorithm stops. The flow at the end is the least cost of an admissible set, and $S$ is contained in every minimum cut.
:::

::: proof
Let $f(p, q) = c(p, q) - a(p, q)$. At each time $f(q, p) = -f(p, q)$ and $f(p, q) \le c(p, q)$. The sum of $f(p, q)$ over $q$ is $0$ for each node $p$ that is neither black nor white, because a path that enters $p$ also leaves it. Let $T$ be an admissible set. Add these sums over all $p \in T$. The pairs inside $T$ cancel, and only the black nodes in $T$ have a sum that is not $0$. So
$$ \text{flow} = \sum_{p \in T, \ q \notin T} f(p, q) \le c(T) . $$ {#eq:fper-flow-bound}
The flow grows by at least $1$ in each round and has this bound, so the algorithm stops. At the end no step with $a(p, q) > 0$ leaves $S$. So $f(p, q) = c(p, q)$ for all $p \in S$ and $q \notin S$, and the flow is $c(S)$. By @eq:fper-flow-bound $S$ has the least cost. If $T$ is another minimum cut, then @eq:fper-flow-bound is an equality for $T$. So no step with $a(p, q) > 0$ leaves $T$. All black nodes are in $T$, and hence $S \subset T$.
:::

If we exchange black and white, the algorithm finds the smallest complement. So it finds the largest minimum cut too. The cut is unique if and only if both sets are the same.

## Which length does the grid measure?

Let the pixels have the side $h$. With *four neighbors* each pair of pixels with a common side costs $h$. Then $c(S)$ is the length of the boundary, the length of @sec:fper-opening. With *eight neighbors* we give the cost $ah$ to a pair with a common side and $bh$ to a pair with only a corner in common, where
$$ a = \sqrt2 - 1 = 0.4142 , \qquad b = 1 - \tfrac{1}{\sqrt2} = 0.2929 . $$ {#eq:fper-eight-weights}
A long straight edge of length $\ell$ with the unit normal $\nu$ cuts about $\frac{\ell |\nu_1|}{h}$ pairs of neighbors in a row and $\frac{\ell |\nu_2|}{h}$ pairs in a column. In the two diagonal directions it cuts about $\frac{\ell |\nu_1 + \nu_2|}{h}$ and $\frac{\ell |\nu_1 - \nu_2|}{h}$ pairs. So its cost is about $\ell \varphi(\nu)$, with
$$ \varphi_4(\nu) = |\nu_1| + |\nu_2| , \qquad \varphi_8(\nu) = a \big( |\nu_1| + |\nu_2| \big) + b \big( |\nu_1 + \nu_2| + |\nu_1 - \nu_2| \big) . $$ {#eq:fper-grid-norms}
Neither of them is the Euclidean length, and a finer grid does not change this. For $\nu = (\cos \theta, \sin \theta)$ with $0 \le \theta \le 45°$ we have $\varphi_4 = \cos \theta + \sin \theta$. It is $1$ at $0°$ and $\sqrt2$ at $45°$, so the largest error is $41.4$ percent. For eight neighbors $a + 2b = 1$ gives $\varphi_8 = \cos \theta + (\sqrt2 - 1) \sin \theta$. This is $1$ at $0°$ and at $45°$. Its maximum is at $22.5°$, with the value $\frac{1}{\cos 22.5°} = 1.0824$. The largest error is $8.2$ percent. More neighbors with the right costs make the error smaller [@boykovkolmogorov2003].

::: example ex:fper-grid (Minimum cuts for a double cone and for a half-plane)
Let $A$ be the unit disc. The program takes the pixels with the center in $A$ as free, and the data fix the others. The costs are integers: $ah$ and $bh$ are rounded to five decimals of $h$. For the double cone with $\alpha = 35°$, for $\alpha = 55°$ and for eight neighbors the least costs are in the table. The last row has the lengths from @ex:fper-two-arcs. The chords are parallel to the axes, where $\varphi_8 = 1$.

| $h$ | $\alpha = 35°$ | $\alpha = 55°$ |
| --- | --- | --- |
| $1/8$ | $2.3535$ | $2.3535$ |
| $1/16$ | $2.2500$ | $2.2500$ |
| $1/32$ | $2.3384$ | $2.3384$ |
| true length | $2.2943$ | $2.2943$ |

The two columns agree. The complement of the cone with $55°$ is the closed cone with $35°$, turned by $90°$. The edges of the cut lie on grid lines and the true chords do not, so the numbers go up and down.

For a half-plane as data, whose edge goes through the center and makes the angle $\theta$ with the $x$-axis, the set of least perimeter has the chord of length $2$. The grid gives the following costs for $h = \frac{1}{32}$. The numbers $2 \varphi$ are the values for a straight edge.

| $\theta$ | four neighbors | $2 \varphi_4$ | eight neighbors | $2 \varphi_8$ |
| --- | --- | --- | --- | --- |
| $0°$ | $2.0000$ | $2.0000$ | $2.0183$ | $2.0000$ |
| $22.5°$ | $2.6250$ | $2.6131$ | $2.1673$ | $2.1648$ |
| $45°$ | $2.8750$ | $2.8284$ | $2.0238$ | $2.0000$ |

For $\theta = 0$ the program finds that the minimum cut is unique and is the half-plane of the data. It is unique for $\theta = 45°$ with eight neighbors too. In the other three cases the smallest and the largest minimum cut are different. So on the grid the data need not determine one set of least cost.
:::

::: check chk:fper-existence
1. Why is $P(E; A)$ the wrong quantity to minimize in @thm:fper-plateau?
2. Let $E_0$ be a half-plane whose edge meets the open unit disc $A$. Find a set of least perimeter and a field that proves it.
3. Turn the picture by $45°$ in the grid with four neighbors. By which factor does the cost of a long horizontal edge change?
:::
