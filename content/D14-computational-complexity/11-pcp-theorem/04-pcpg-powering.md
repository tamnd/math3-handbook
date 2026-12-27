---
title: Powering
---

If few edges are bad, a random edge almost never shows it. A walk with $t$ steps sees $t$ edges. So let the walks be the new edges.

## Walks as constraints

Let $G$ be a $d$-regular constraint graph. At each vertex number its $d$ edges, where a loop has one number. A *walk* $w$ with $t$ steps is a list $v_0, e_1, v_1, \dots, e_t, v_t$, where each edge $e_i$ joins $v_{i-1}$ and $v_i$. There are $n d^t$ walks. A *uniform walk* is one of them, chosen uniformly: its start $v_0$ is uniform, and each step takes a uniform edge at the present vertex.

::: definition def:pcpg-power (Powering of a constraint graph) {lean="none: Mathlib has no constraint graphs"}
Let $G = (V, E, \Sigma, C)$ be a $d$-regular constraint graph and $t \geq 1$. Let $B(v)$ be the set of the vertices at distance at most $t$ from $v$. It has at most $b = 1 + d + \dots + d^t$ elements. The [[graph-powering|**powering of a constraint graph**]] turns $G$ into its *power* $G^t$, the following constraint graph.

1. Its vertices are those of $G$. Its alphabet is $\Sigma^b$. A letter $a_v$ of the vertex $v$ is read as a function $a_v \colon B(v) \to \Sigma$, with one place of the word for each vertex of $B(v)$ in a fixed order. Other places are ignored. We call $a_v(u)$ the *opinion* of $v$ on $u$.
2. For each walk $w$ with $t$ steps there is one edge between $v_0$ and $v_t$. The letters $a$ at $v_0$ and $a'$ at $v_t$ satisfy it if for each $i = 1, \dots, t$ the pair $(a(v_{i-1}), a'(v_i))$ satisfies the constraint of $e_i$.
:::

All $v_i$ are at distance at most $t$ from both ends, so the opinions exist. Each vertex is the start of $d^t$ walks and, since walks can be reversed, the end of $d^t$ walks. A walk with $v_0 = v_t$ gives a loop. The number of edges is $n d^t \leq 2 d^{t-1} |E|$, because $dn \leq 2|E|$. For constant $d$ and $t$ this is a constant times $|E|$, and the alphabet is a constant too. It is a large one: its size is $|\Sigma|^b$. @fig:pcpg-walk shows one walk and the opinions that belong to one of its steps.

::: figure fig:pcpg-walk {fig=d14-pcpg-walk width=0.95}
A walk with $t = 7$ steps. For the step from $v_3$ to $v_4$, the constraint compares the opinion of $v_0$ on $v_3$ with the opinion of $v_7$ on $v_4$.
:::

If $\sigma$ violates no edge of $G$, then the opinions $a_v(u) = \sigma(u)$ violate no edge of $G^t$. So $\mathrm{UNSAT}(G) = 0$ implies $\mathrm{UNSAT}(G^t) = 0$.

In the program $b$ is the size of the largest ball. A letter of $G^t$ is a number below $K^b$ in base $K$, and its digit $i$ is the opinion on the vertex with the number $i$ in the ball. The value `from[v]` lists the steps that start at $v$. A `step` has the vertices `from` and `to` and the test `ok` of its edge in this direction. The value `ball[v]` is $B(v)$ in increasing order, and `Opinion(a, i, k)` is the digit $i$ of $a$ in base $k$.

```go file=examples/D14/pcp/power.go region=power
// Power returns the graph G^t. It has one edge for each walk with t steps, from its first vertex to its
// last one. A letter of G^t is a list of letters of G, one for each vertex of the ball with radius t.
func (g Graph) Power(t int) Graph {
    from, ball := g.steps(), g.balls(t)
    p := Graph{N: g.N, K: 1}
    for range slices.MaxFunc(ball, func(b, c []int) int { return len(b) - len(c) }) {
        p.K *= g.K
    }
    says := func(v, a, u int) int { return Opinion(a, slices.Index(ball[v], u), g.K) }
    var extend func(walk []step)
    extend = func(walk []step) {
        first, last := walk[0].from, walk[len(walk)-1].to
        if len(walk) == t {
            walk = slices.Clone(walk)
            p.Edges = append(p.Edges, Edge{first, last, func(a, b int) bool {
                for _, s := range walk {
                    if !s.ok(says(first, a, s.from), says(last, b, s.to)) {
                        return false
                    }
                }
                return true
            }})
            return
        }
        for _, s := range from[last] {
            extend(append(walk, s))
        }
    }
    for v := range g.N {
        for _, s := range from[v] {
            extend([]step{s})
        }
    }
    return p
}
```

::: example ex:pcpg-cycle-powers (Powers of a cycle)
Take the cycle with $5$ vertices, two colours and the constraint "different". It is $2$-regular, with $5 \cdot 2^t$ walks. Then give each vertex one loop that is always true. Now it is $3$-regular, with $5 \cdot 3^t$ walks. The balls have $3$ vertices for $t = 1$ and $5$ vertices for $t = 2, 3$, so the alphabets have $8$, $32$ and $32$ letters. A full search over all $8^5$ or $32^5$ assignments gives the numbers of violated walks:

| graph | $G$ | $G^1$ | $G^2$ | $G^3$ |
| --- | --- | --- | --- | --- |
| cycle | $1/5$ | $2/10$ | $0/20$ | $12/40$ |
| cycle with loops | $1/10$ | $2/15$ | $8/45$ | $30/135$ |

Without loops the unsat value falls to $0$ for $t = 2$. The first step of a walk asks $v_0$ about itself and $v_2$ about a neighbour of $v_2$. The second step asks $v_0$ about a neighbour and $v_2$ about itself. So each vertex can say the first colour for itself and the second colour for both neighbours, and all walks are satisfied. With loops, the unsat value grows from $0.1$ to $0.133$, $0.178$ and $0.222$. Loops mix the two kinds of steps, and a vertex must say the same thing after a walk with an even and with an odd number of steps that are not loops.
:::

## The amplification

::: theorem thm:pcpg-powering (Gap amplification) {lean="none: Mathlib has no constraint graphs; the proof needs the spectral bound for walks"}
Let $d$, $1 \leq \ell < d$ and $s \geq 2$ be integers and $\lambda < d$ a real number. There is a $\beta > 0$ that depends only on these four numbers with the following property. Let $G$ be a $d$-regular constraint graph with an alphabet of $s$ letters and $\lambda(G) \leq \lambda$. Let each vertex have at least $\ell$ loops, and let each letter satisfy the constraint of each loop. Then for each $t \geq 1$
$$ \mathrm{UNSAT}(G^t) \geq \beta \sqrt t \cdot \min \Bigl( \mathrm{UNSAT}(G), \frac1t \Bigr) , $$ {#eq:pcpg-powering}
and $\mathrm{UNSAT}(G) = 0$ implies $\mathrm{UNSAT}(G^t) = 0$. With $p = \frac{\ell}{d}$ one can take
$$ \beta = \frac{\kappa^4}{4} \Bigl( 1 + \frac{d}{d - \lambda} \Bigr)^{-1} , \qquad \kappa = \frac{1}{2s} \exp \Bigl( - \frac{4 + \sqrt{2s}}{p} \Bigr) . $$ {#eq:pcpg-beta}
:::

This is the [[gap-amplification|**gap amplification**]]. The plan of the proof has four steps.

1. From an assignment of $G^t$ we take the most popular opinion on each vertex. This is an assignment $\sigma$ of $G$, so it violates a set $F$ of at least $\mathrm{UNSAT}(G) |E|$ edges.
2. We look only at the steps in a window of about $\sqrt t$ steps in the middle of the walk. In the window, both ends agree with $\sigma$ with probability at least $\kappa$. This needs the loops.
3. So the expected number $N$ of steps in the window that show an error is at least $\kappa^2$ times the part of $F$ times the length of the window.
4. In an expander these errors do not come in heaps. This bounds $\mathbb{E}(N^2)$, and then $N > 0$ has a probability close to its expectation.

We begin with step 4. In a $d$-regular graph with $n$ vertices, let $F$ be a set of edges without loops. A uniform walk uses in a given step an edge of $F$ with probability $p_F = \frac{2|F|}{dn}$, since the vertex before the step is uniform and each edge of $F$ can be taken in two directions. We have
$$ \frac{|F|}{|E|} \leq p_F \leq \frac{2 |F|}{|E|} , $$ {#eq:pcpg-part}
because $|E| \leq dn \leq 2|E|$.

::: lemma lem:pcpg-edge-walk (Walks do not return too often) {lean="none: the spectral bound for a walk is not in Mathlib"}
Let $G$ be a $d$-regular graph with $n$ vertices and $\lambda = \lambda(G)$, and let $F$ be a nonempty set of edges that are not loops. Choose a uniform edge of $F$ and one of its two ends uniformly, and start a walk there. For each $i \geq 1$, the step $i$ of the walk uses an edge of $F$ with probability at most
$$ \frac{2 |F|}{dn} + \Bigl( \frac{\lambda}{d} \Bigr)^{i - 1} \leq \frac{2 |F|}{|E|} + \Bigl( \frac{\lambda}{d} \Bigr)^{i - 1} . $$
:::

::: proof
Let $f(v) \leq d$ be the number of the edges of $F$ at $v$. The start has the distribution $x$ with $x(v) = \frac{f(v)}{2|F|}$. Let $W = \frac1d A$, where $A$ is the adjacency matrix. Before step $i$ the walk has the distribution $W^{i-1} x$, and from $v$ the next step is in $F$ with probability $\frac{f(v)}{d}$. So the probability in question is
$$ \sum_v \frac{f(v)}{d} (W^{i-1} x)(v) = \frac{2|F|}{d} \, \langle x, W^{i-1} x \rangle . $$
Write $x = \frac1n \mathbf{1} + z$. The entries of $z$ have the sum $0$, so $z$ is orthogonal to $\mathbf{1}$. In an orthonormal basis of eigenvectors, $W^{i-1}$ multiplies each part of $z$ by a factor of absolute value at most $(\lambda/d)^{i-1}$. By @prop:orth-parseval
$$ \langle x, W^{i-1} x \rangle = \frac1n + \langle z, W^{i-1} z \rangle \leq \frac1n + \Bigl( \frac{\lambda}{d} \Bigr)^{i-1} \|x\|^2 . $$
Finally $\|x\|^2 \leq \max_v x(v) \cdot \sum_v x(v) \leq \frac{d}{2|F|}$. Multiply by $\frac{2|F|}{d}$. The second form follows from $|E| \leq dn$.
:::

## The window

For $t \geq 1$ let $J \geq 0$ be the largest integer with $J^2 \leq t - 1$ for which $t - 1 - J$ is even. Put $k_0 = \frac{t - 1 - J}{2} \geq 0$. A step of the walk is in the *window* if exactly $k_0 + j$ steps come before it, with $0 \leq j \leq J$. Then $t - 1 - k_0 - j = k_0 + (J - j)$ steps come after it. So on both sides there are at least $k_0$ and at most $k_0 + J$ steps.

The window has $J + 1$ steps, and $J + 1 \geq \frac12 \sqrt t$: since $J + 2$ was too large, $(J + 2)^2 \geq t$, and $J + 1 \geq \frac12 (J + 2)$. Moreover,
$$ J^2 \leq 4 k_0 \quad \text{unless } t = 2 . $$ {#eq:pcpg-window}
For $J = 0$ the left side is $0$. For $J = 1$ it holds if $k_0 \geq 1$, and $k_0 = 0$ means $t = 2$. For $J \geq 2$ we have $J^2 \leq t - 1 = 2 k_0 + J \leq 2 k_0 + \frac12 J^2$.

Fix an assignment $a$ of $G^t$. For a vertex $u$ let $\sigma(u)$ be its *popular letter*: the most probable value of $a_y(u)$, where $y$ is the end of a uniform walk with $k_0$ steps from $u$. If there is a tie, take the first such letter. The vertex $y$ is at distance at most $k_0 < t$ from $u$, so $a_y(u)$ is an opinion.

::: lemma lem:pcpg-loops (The window agrees with the popular letter) {lean="none: a step in a proof about constraint graphs, which Mathlib does not have"}
Let $G$, $t$, $p$ and $\kappa$ be as in @thm:pcpg-powering. Let $0 \leq j \leq J$, let $u$ be a vertex, and let $y$ be the end of a uniform walk with $k_0 + j$ steps from $u$. Then $a_y(u) = \sigma(u)$ with probability at least $\kappa$.
:::

The idea: a walk with $k_0 + j$ steps is hard to tell from a walk with $k_0$ steps, because we do not know how many of the steps were loops.

::: proof
At each vertex mark $\ell$ of its loops. A step is *idle* if it uses a marked loop. This has probability $p$ at each vertex. So in a walk with $k$ steps the number $M$ of the steps that are not idle has the binomial distribution with $k$ trials and the probability $1 - p$, and
$$ P_k(m) = \Pr[M = m] = \binom{k}{m} (1 - p)^m p^{k - m} . $$
If $M = m$ is given, the end $y$ is the end of a walk with $m$ steps that uses no marked loop. So the probability $g(m)$ of $a_y(u) = \sigma(u)$ under the condition $M = m$ does not depend on $k$. The probability for $k$ steps is $\sum_m P_k(m) g(m)$. For $k = k_0$ it is at least $\frac1s$, since $\sigma(u)$ is the most probable of $s$ letters.

*Small cases.* If $j = 0$, we are done, since $\kappa < \frac1s$. If $t = 2$ and $j = 1$, then $k_0 = 0$ and $\sigma(u) = a_u(u)$. The one step is idle with probability $p$, and then $y = u$. From $e^x > x$ we get $\kappa \leq e^{-4/p} < \frac p4 < p$.

*The other cases.* Now $j \geq 1$, $t \neq 2$ and $k_0 \geq 1$. We compare $P_{k_0 + j}$ with $P_{k_0}$. For $m \leq k_0$ and $m = (1 - p) k_0 + \delta$,
$$ \frac{P_{k_0 + j}(m)}{P_{k_0}(m)} = \prod_{i=1}^{j} \frac{(k_0 + i) p}{k_0 + i - m} = \prod_{i=1}^{j} \Bigl( 1 + \frac{(1 - p) i - \delta}{(k_0 + i) p} \Bigr)^{-1} , $$
since $k_0 + i - m = (k_0 + i) p + (1 - p) i - \delta$, and this number is positive. The numerator $(1 - p) i - \delta$ is at most $j + |\delta|$. From $1 + x \leq e^x$ we get
$$ \frac{P_{k_0 + j}(m)}{P_{k_0}(m)} \geq \exp \Bigl( - \frac{j (j + |\delta|)}{k_0 \, p} \Bigr) . $$ {#eq:pcpg-ratio}
For the numbers $m$ with $|\delta| \leq \sqrt{s k_0 / 2}$, use $j \leq J \leq 2 \sqrt{k_0}$ from @eq:pcpg-window. The exponent is at least
$$ - \frac{2 \sqrt{k_0} \, \bigl( 2 \sqrt{k_0} + \sqrt{s k_0 / 2} \, \bigr)}{k_0 \, p} = - \frac{4 + \sqrt{2s}}{p} . $$
The variance of $M$ for $k_0$ steps is $k_0 p (1 - p) \leq \frac{k_0}{4}$. By Chebyshev's inequality (@thm:chebyshev-inequality), $|\delta| > \sqrt{s k_0/2}$ has probability at most $\frac{k_0 / 4}{s k_0 / 2} = \frac{1}{2s}$. So the numbers $m$ with $|\delta| \leq \sqrt{s k_0 / 2}$ give to the sum $\sum_m P_{k_0}(m) g(m) \geq \frac1s$ at least $\frac{1}{2s}$. By @eq:pcpg-ratio they give to $\sum_m P_{k_0 + j}(m) g(m)$ at least $\frac{1}{2s} \exp \bigl( - \frac{4 + \sqrt{2s}}{p} \bigr) = \kappa$.
:::

## The second moment

::: proof (of @thm:pcpg-powering)
We saw above that $\mathrm{UNSAT}(G) = 0$ implies $\mathrm{UNSAT}(G^t) = 0$. Let $\mathrm{UNSAT}(G) > 0$. Take any assignment $a$ of $G^t$, its popular letters $\sigma$, and the set $F$ of the edges of $G$ that $\sigma$ violates. Then $|F| \geq \mathrm{UNSAT}(G) |E| > 0$, and $F$ has no loops. Choose a uniform walk with $t$ steps.

*Expectation.* For a step $i$ in the window let $A_i$ be the event that
$$ e_i \in F , \qquad a_{v_0}(v_{i-1}) = \sigma(v_{i-1}) , \qquad a_{v_t}(v_i) = \sigma(v_i) . $$
If $A_i$ happens, then $(a_{v_0}(v_{i-1}), a_{v_t}(v_i))$ does not satisfy the constraint of $e_i$, and $a$ violates the edge of $G^t$ that belongs to the walk. The pair $(v_{i-1}, e_i)$ is uniform among the $dn$ pairs of a vertex and an edge at it, so $e_i \in F$ has probability $p_F$. If this pair is given, the part of the walk before the step, read backwards, is a uniform walk from $v_{i-1}$, and the part after it is a uniform walk from $v_i$. The two parts are independent, and both have between $k_0$ and $k_0 + J$ steps. By @lem:pcpg-loops, $\Pr(A_i) \geq \kappa^2 p_F$. Let $N$ be the number of the steps in the window for which $A_i$ happens. Then
$$ \mathbb{E}(N) \geq (J + 1) \, \kappa^2 \, p_F . $$

*Second moment.* Let $N' \geq N$ be the number of the steps in the window with $e_i \in F$. For $i < i'$ consider the condition $e_i \in F$. Then $v_i$ is a uniform end of a uniform edge of $F$, and step $i'$ is the step $i' - i$ of a walk from $v_i$. By @lem:pcpg-edge-walk
$$ \Pr[e_i \in F, \, e_{i'} \in F] \leq p_F \Bigl( p_F + \Bigl( \frac{\lambda}{d} \Bigr)^{i' - i - 1} \Bigr) . $$
The sum over $i'$ of the powers is at most $\frac{d}{d - \lambda}$. Put $D = 1 + \frac{2d}{d - \lambda}$. Then
$$ \mathbb{E}(N^2) \leq \mathbb{E}(N'^2) \leq (J + 1) p_F + 2 (J + 1) p_F \Bigl( (J + 1) p_F + \frac{d}{d - \lambda} \Bigr) = (J + 1) p_F \bigl( D + 2 (J + 1) p_F \bigr) . $$

*Conclusion.* Let $X = 1$ if $N > 0$ and $X = 0$ otherwise. Then $N = N X$, and the inequality of Cauchy and Schwarz gives $\mathbb{E}(N)^2 \leq \mathbb{E}(N^2) \Pr(N > 0)$. So
$$ \Pr(N > 0) \geq \frac{\kappa^4 (J + 1) p_F}{D + 2 (J + 1) p_F} . $$
The right side grows with $(J + 1) p_F$. Put $\mu = \min(\mathrm{UNSAT}(G), \frac1t)$. By @eq:pcpg-part, $(J + 1) p_F \geq \frac12 \sqrt t \, \mu$, and $\sqrt t \, \mu \leq 1$. Hence $a$ violates at least the part
$$ \frac{\kappa^4 \, \frac12 \sqrt t \, \mu}{D + \sqrt t \, \mu} \geq \frac{\kappa^4}{2 (D + 1)} \sqrt t \, \mu $$
of the edges of $G^t$. And $2 (D + 1) = 4 \bigl( 1 + \frac{d}{d - \lambda} \bigr)$. This holds for each assignment $a$.
:::

The window is the reason for $\sqrt t$. With $t$ steps the number of idle steps varies by about $\sqrt t$, so only walks whose lengths differ by $O(\sqrt t)$ look alike. @exr:pcpg-square-root makes this precise.

In the theorem the gap grows by any factor that we like, if we take $t$ large. The degree of $G$ and the constants stay fixed. But the alphabet of $G^t$ depends on $t$, so the theorem cannot be applied a second time to the result with the same $\beta$. The next four sections bring the alphabet back to a fixed size.

::: check chk:pcpg-powering
1. How many edges has $G^3$ for a $4$-regular graph $G$ with $10$ vertices?
2. Compute $J$ and $k_0$ for $t = 1, 2, 3, 10$.
3. Where does the proof use that $\lambda < d$?
:::
