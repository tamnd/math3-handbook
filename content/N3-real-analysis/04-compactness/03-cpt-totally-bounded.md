---
title: Totally bounded sets
---

A bounded set lies in one ball. In $\mathbb{R}^m$ a bounded set also lies in finitely many balls of radius $\varepsilon$, for each $\varepsilon > 0$, since a cube can be cut into small cubes. In the unit ball of $\ell^2$ this fails. The stronger property that holds in $\mathbb{R}^m$ is the subject of this section.

::: definition def:cpt-epsilon-net (ε-net)
Let $A$ be a subset of a metric space $X$ and let $\varepsilon > 0$. A set $S \subseteq X$ is an **ε-net** of $A$ when each point of $A$ lies at distance less than $\varepsilon$ from some point of $S$. In other words, $A \subseteq \bigcup_{s \in S} B(s, \varepsilon)$.
:::

::: lean def:cpt-epsilon-net
:::

::: definition def:cpt-totally-bounded (Totally bounded set)
A subset $A$ of a metric space is **totally bounded** when for each $\varepsilon > 0$ it has a finite $\varepsilon$-net.
:::

::: lean def:cpt-totally-bounded
:::

The points of an $\varepsilon$-net may lie outside $A$. This makes it plain that a subset of a totally bounded set is totally bounded, since an $\varepsilon$-net of the larger set is one of the smaller set. In the proofs below we often want the points inside $A$, and the next proposition shows that we lose only a factor of 2.

::: proposition prop:cpt-net-inside (Nets with points of the set)
If $A$ has a finite $\varepsilon$-net with $n$ points, then $A$ has a $2\varepsilon$-net with at most $n$ points, all of them points of $A$. So a set $A$ is totally bounded exactly when for each $\varepsilon > 0$ it has a finite $\varepsilon$-net that consists of points of $A$.
:::

::: proof
Let $S$ be an $\varepsilon$-net of $A$ with $n$ points. For each $s \in S$ whose ball $B(s, \varepsilon)$ meets $A$, choose a point $a_s \in A \cap B(s, \varepsilon)$. Each $x \in A$ lies in some $B(s, \varepsilon)$, and then $d(x, a_s) \le d(x, s) + d(s, a_s) < 2\varepsilon$. So the points $a_s$ form a $2\varepsilon$-net of $A$.
:::

::: lean prop:cpt-net-inside
:::

For a set $A$ and $\varepsilon > 0$, the least number of points of an $\varepsilon$-net of $A$ that consists of points of $A$ is the [covering number]{.idx} $N(A, \varepsilon)$. It is finite for each $\varepsilon$ exactly when $A$ is totally bounded, and it grows as $\varepsilon$ shrinks. For the interval $[0, 1]$, the open intervals of length $2\varepsilon$ about $n$ points cover $[0, 1]$ exactly when $2\varepsilon n > 1$ for a good choice of the points, so $N([0, 1], \varepsilon) = \lfloor 1/(2\varepsilon) \rfloor + 1$. The net in @fig:cpt-epsilon-net consists of points of the set itself, as @prop:cpt-net-inside allows.

::: figure fig:cpt-epsilon-net {fig=n3-cpt-epsilon-net width=0.7}
A crescent $K$ in the plane and an $\varepsilon$-net of it, with the radius $\varepsilon$ marked on the left. The points of the net lie in $K$, and the open discs of radius $\varepsilon$ about them cover $K$. Any two points of the net are at distance at least $\varepsilon$, since the greedy method of @alg:cpt-greedy-net chose them.
:::

## Bounded and totally bounded

A totally bounded set $A$ is bounded. Take a finite $1$-net $\{ s_1, \dots, s_n \}$ of $A$. Each point of $A$ lies within distance $1$ of some $s_i$, so $A$ lies in the ball about $s_1$ of radius $1 + \max_i d(s_1, s_i)$. In $\mathbb{R}^m$ the converse holds.

::: proposition prop:cpt-rm-totally-bounded (Bounded sets of $\mathbb{R}^m$)
Each bounded subset of $\mathbb{R}^m$, with any of the metrics $d_1$, $d_2$ and $d_\infty$, is totally bounded.
:::

::: proof
Let $A$ be bounded, so that $A$ lies in a cube $[-R, R]^m$. Let $\varepsilon > 0$, put $h = \varepsilon / m$, and let $G$ be the set of the points whose coordinates are integer multiples of $h$ in $[-R - h, R + h]$. It is finite. Each $x \in A$ has a point $g \in G$ with $|x_j - g_j| \le h/2$ for each $j$, by rounding each coordinate to a nearest multiple of $h$. Then $d_\infty(x, g) \le d_2(x, g) \le d_1(x, g) \le mh/2 < \varepsilon$. So $G$ is a finite $\varepsilon$-net of $A$ for each of the three metrics.
:::

::: lean prop:cpt-rm-totally-bounded
:::

In infinite dimension, bounded sets need not be totally bounded.

::: example ex:cpt-l2-ball-not-tb (The unit ball of $\ell^2$)
The closed unit ball of $\ell^2$ contains the unit vectors $e^{(n)}$, and $d_2(e^{(m)}, e^{(n)}) = \sqrt 2$ for $m \ne n$ (@fig:cpt-l2-unit-vectors). A ball $B(s, \sqrt 2 / 2)$ contains at most one of them, since two points of the ball are at distance less than $\sqrt 2$. So finitely many such balls contain only finitely many of the vectors $e^{(n)}$, and they do not cover the unit ball. The closed unit ball of $\ell^2$ is bounded but not totally bounded. A discrete infinite space is another example: it is bounded, and balls of radius $\tfrac12$ are single points.
:::

::: figure fig:cpt-l2-unit-vectors {fig=n3-cpt-l2-unit-vectors width=0.6}
The first three unit vectors $e^{(1)}$, $e^{(2)}$ and $e^{(3)}$ of $\ell^2$, drawn in three dimensions. Each has length $1$, and any two are at distance $\sqrt 2$. The same holds for all the infinitely many unit vectors, so no finite family of balls of radius $\sqrt 2/2$ covers them.
:::

## A greedy net

A finite set of points always has an $\varepsilon$-net, namely itself. To find a small one, a computer can go through the points once and keep a point only when it is far from the points kept so far.

::: algorithm alg:cpt-greedy-net (A greedy ε-net)
1. given points $p_1, \dots, p_n$ of a metric space and a number $\varepsilon > 0$
2. set $S = \emptyset$
3. for $i = 1, 2, \dots, n$
4. | if $d(p_i, s) \ge \varepsilon$ for each $s \in S$, add $p_i$ to $S$
5. return $S$
:::

::: proposition prop:cpt-greedy-net (The greedy net is nearly the smallest)
Let $A = \{ p_1, \dots, p_n \}$ and let $S$ be the output of @alg:cpt-greedy-net. Then $S$ is an $\varepsilon$-net of $A$ that consists of points of $A$, any two points of $S$ are at distance at least $\varepsilon$, and
$$ N(A, \varepsilon) \le |S| \le N(A, \varepsilon/2) . $$ {#eq:cpt-greedy-bound}
:::

::: proof
Each point $p_i$ is either added to $S$, or it is not added because $d(p_i, s) < \varepsilon$ for some $s$ already in $S$. In both cases it lies within distance less than $\varepsilon$ of a point of $S$. When a point is added, it is at distance at least $\varepsilon$ from each earlier point of $S$. This proves the first two claims, and the left inequality of @eq:cpt-greedy-bound follows from the definition of $N(A, \varepsilon)$.

For the right inequality, let $T \subseteq A$ be an $(\varepsilon/2)$-net of $A$ with $N(A, \varepsilon/2)$ points. Each $s \in S$ lies in a ball $B(t, \varepsilon/2)$ with $t \in T$. Two different points of $S$ cannot lie in the same ball, since they would be at distance less than $\varepsilon$. So assigning to each $s$ one such $t$ gives an injective map from $S$ to $T$, and $|S| \le |T|$.
:::

The Go package of this chapter works for points of any type with any distance function. The loop body that decides whether to keep a point is:

```go file=examples/N3/cover/cover.go region=greedy
far := true
for _, j := range net {
    if d(x, pts[j]) < eps {
        far = false // x is covered by the ball about pts[j]
        break
    }
}
if far {
    net = append(net, i) // x starts a new ball
}
```

The tests run the method on 1001 equally spaced points of $[0, 1]$. For $\varepsilon = \tfrac12$ it keeps the three points $0$, $\tfrac12$ and $1$, while the two points $\tfrac14$ and $\tfrac34$ already form a $\tfrac12$-net, so $N([0, 1], \tfrac12) = 2$. For $\varepsilon = 0.1$ it keeps ten points about $0.1$ apart, while $N([0, 1], 0.1) = 6$. So the greedy net can be close to twice the smallest one, and the factor in @eq:cpt-greedy-bound does occur. On the 50 unit vectors of $\mathbb{R}^{50}$ with $\varepsilon = 1.4$ the method keeps all 50, as @ex:cpt-l2-ball-not-tb predicts, and with $\varepsilon = 1.5$ it keeps one.

The same greedy choice works for an infinite set $A$ without a finite $\varepsilon$-net. Choose any $x_1 \in A$. Given $x_1, \dots, x_n$, these points are not an $\varepsilon$-net of $A$, so some $x_{n+1} \in A$ has $d(x_{n+1}, x_i) \ge \varepsilon$ for each $i \le n$. The result is a sequence in $A$ whose terms have pairwise distances at least $\varepsilon$. @sec:cpt-equivalence uses this sequence.

::: check chk:cpt-totally-bounded
1. Find $N([0, 1]^2, \varepsilon)$ for $d_\infty$ and $\varepsilon = \tfrac14$.
2. Show that the closure of a totally bounded set is totally bounded.
3. Is $\mathbb{Z}$ totally bounded with the metric $d(m, n) = |2^{-m} - 2^{-n}|$? Is it bounded?
:::
