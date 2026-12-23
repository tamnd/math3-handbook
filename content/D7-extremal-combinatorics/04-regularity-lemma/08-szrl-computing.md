---
title: Computing
---

## A test for a pair

To decide from the definition whether a pair $(A, B)$ is $\varepsilon$-regular, we would have to try all subsets of $A$ and $B$. For two sets with 100 vertices this is impossible. The last section shows a way out. Common neighbors are easy to count, and they control the densities of all large sets.

Let $A$ and $B$ be nonempty sets of vertices with $a = \lvert A \rvert$, $b = \lvert B \rvert$ and $d = d(A, B)$. For $u, v \in A$ let $c(u, v) = \lvert N(u) \cap N(v) \cap B \rvert$. In a random pair we expect $c(u, v) \approx d^2 b$ for $u \ne v$. The sum of the deviations is
$$ \sigma(A, B) = \sum_{u, v \in A} \big\lvert c(u, v) - d^2 b \big\rvert . $$ {#eq:szrl-sigma}

::: proposition prop:szrl-codegree-test (The test of common neighbors)
Let $A$ and $B$ be nonempty sets of vertices of a graph, with $a$, $b$, $d$ and $\sigma(A, B)$ as above.

1. Let $0 < \varepsilon \le 1$. If $\sigma(A, B) \le \frac{\varepsilon^5}{4} a^2 b$, then $(A, B)$ is $\varepsilon$-regular.
2. Let $0 < \eta \le 1$. If $\sigma(A, B) > \eta a^2 b$, then there are $X \subseteq A$ and $Y \subseteq B$ with $\lvert X \rvert \ge \frac{\eta}{8} a$, $\lvert Y \rvert \ge \frac{\eta}{8} b$ and $\lvert d(X, Y) - d \rvert > \frac{\eta}{8}$. Here $Y$ is $B$ or a set $N(v) \cap B$ with $v \in A$.
:::

::: proof
Plan: in the first part we write the deviation of a density as a sum over $B$ and square it, so that common neighbors appear. In the second part one vertex $v$ with many bad partners $u$ gives the witness.

*Part 1.* Let $X \subseteq A$ and $Y \subseteq B$ with $\lvert X \rvert \ge \varepsilon a$ and $\lvert Y \rvert \ge \varepsilon b$. We go from $d(X, Y)$ to $d(A, Y)$ and then to $d$. For $u \in A$ let $w(u) = \frac{1}{\lvert X \rvert} - \frac{1}{a}$ if $u \in X$, and $w(u) = -\frac{1}{a}$ if not. These numbers have the sum 0, and $\lvert w(u) \rvert \le \frac{1}{\lvert X \rvert} \le \frac{1}{\varepsilon a}$. For $y \in B$ let $f(y)$ be the sum of $w(u)$ over all $u \in N(y) \cap A$. Then $d(X, Y) - d(A, Y)$ is the mean of $f$ over $Y$. As the sum of all $w(u) w(v)$ is 0,
$$ \sum_{y \in B} f(y)^2 = \sum_{u, v \in A} w(u) w(v) \, c(u, v) = \sum_{u, v \in A} w(u) w(v) \big( c(u, v) - d^2 b \big) \le \frac{\sigma(A, B)}{\varepsilon^2 a^2} \le \frac{\varepsilon^3 b}{4} . $$
With the inequality of Cauchy and Schwarz
$$ \lvert d(X, Y) - d(A, Y) \rvert \le \Big( \frac{1}{\lvert Y \rvert} \sum_{y \in B} f(y)^2 \Big)^{1/2} \le \Big( \frac{\varepsilon^3 b}{4 \varepsilon b} \Big)^{1/2} = \frac{\varepsilon}{2} . $$
Now let $g(y) = \frac{1}{a} \lvert N(y) \cap A \rvert - d$ for $y \in B$. The mean of $g$ over $B$ is 0, and
$$ \sum_{y \in B} g(y)^2 = \frac{1}{a^2} \sum_{u, v \in A} c(u, v) - d^2 b = \frac{1}{a^2} \sum_{u, v \in A} \big( c(u, v) - d^2 b \big) \le \frac{\sigma(A, B)}{a^2} \le \frac{\varepsilon^5 b}{4} . $$
As before, the mean of $g$ over $Y$ is at most $\big( \frac{\varepsilon^5 b}{4 \varepsilon b} \big)^{1/2} = \frac{\varepsilon^2}{2} \le \frac{\varepsilon}{2}$ in absolute value, and this mean is $d(A, Y) - d$. Both steps together give $\lvert d(X, Y) - d \rvert \le \varepsilon$.

*Part 2.* For $v \in A$ let $d_B(v) = \lvert N(v) \cap B \rvert$. Let $D^+$ be the set of the $v \in A$ with $d_B(v) > (d + \frac{\eta}{8}) b$, and $D^-$ the set of those with $d_B(v) < (d - \frac{\eta}{8}) b$. If one of these sets has at least $\frac{\eta}{8} a$ elements, then it is $X$, and $Y = B$.

Otherwise $D^+ \cup D^-$ has fewer than $\frac{\eta}{4} a$ elements. Each term of @eq:szrl-sigma is at most $b$, so the terms with $v \in D^+ \cup D^-$ have a sum of at most $\frac{\eta}{4} a^2 b$. The other terms have a sum of more than $\frac{3\eta}{4} a^2 b$. So there is a vertex $v \in A$ outside $D^+ \cup D^-$ with
$$ \sum_{u \in A} \big\lvert c(u, v) - d^2 b \big\rvert > \frac{3 \eta}{4} ab . $$
Let $X^+$ be the set of the $u \in A$ with $c(u, v) - d^2 b > \frac{\eta}{4} b$, and $X^-$ the set of those with $c(u, v) - d^2 b < -\frac{\eta}{4} b$. The vertices outside $X^+ \cup X^-$ contribute at most $\frac{\eta}{4} ab$ to the last sum, so $\lvert X^+ \rvert + \lvert X^- \rvert > \frac{\eta}{2} a$, and one of the two sets has more than $\frac{\eta}{4} a$ elements. This set is $X$, and $Y = N(v) \cap B$.

Since $v \notin D^+ \cup D^-$, the number $d \lvert Y \rvert = d \cdot d_B(v)$ differs from $d^2 b$ by at most $\frac{\eta}{8} b$. For $u \in X^+$ this gives $\lvert N(u) \cap Y \rvert = c(u, v) > d \lvert Y \rvert + \frac{\eta}{8} b$. In particular $\lvert Y \rvert > \frac{\eta}{8} b$, and the mean over $u \in X^+$ gives $d(X^+, Y) - d > \frac{\eta b}{8 \lvert Y \rvert} \ge \frac{\eta}{8}$. For $u \in X^-$ in the same way $c(u, v) < d \lvert Y \rvert - \frac{\eta}{8} b$. As $c(u, v) \ge 0$, again $\lvert Y \rvert > \frac{\eta}{8} b$, and $d - d(X^-, Y) > \frac{\eta}{8}$.
:::

There is a gap between the two parts. A pair that passes the test is $\varepsilon$-regular. A pair that fails it is not $\frac{\eta}{8}$-regular, with $\eta = \frac{\varepsilon^5}{4}$, but it can still be $\varepsilon$-regular. This is good enough for the regularity lemma, because a failure gives sets that increase the energy. We cannot hope for an exact test: to decide whether a given pair is $\varepsilon$-regular is a hard problem in the sense of the theory of NP-completeness [@alonduke1994].

The core of the function `Witness` follows the second part of the proof. It tries all vertices $v$, not only one that is guaranteed, and keeps the sets with the largest growth of the energy.

```go file=examples/D7/regularity/regularity.go region=test
var more, less []int // vertices with a degree that is too large or too small
for _, a := range as {
    if t := g.Density([]int{a}, bs) - d; t > eta/8 {
        more = append(more, a)
    } else if t < -eta/8 {
        less = append(less, a)
    }
}
try(more, bs)
try(less, bs)
for i, row := range g.Common(as, bs) {
    var near, up, down []int // the neighbors of as[i], and the vertices with too many or too few of them
    for _, y := range bs {
        if g[as[i]][y] {
            near = append(near, y)
        }
    }
    for j, c := range row {
        if t := float64(c) - d*d*b; t > eta*b/4 {
            up = append(up, as[j])
        } else if t < -eta*b/4 {
            down = append(down, as[j])
        }
    }
    try(up, near)
    try(down, near)
}
```

Here `d` and `b` are $d$ and $\lvert B \rvert$, `Common` returns the matrix of all $c(u, v)$, and `try` compares $\lvert X \rvert \lvert Y \rvert (d(X, Y) - d)^2$ with the best value up to now.

## The algorithm

::: algorithm alg:szrl-partition (A regular partition)
Input: a graph with the vertex set $V$, and a number $0 < \varepsilon \le 1$. Put $\eta = \frac{\varepsilon^5}{4}$.

1. Start with the partition $\mathcal{P} = \{V\}$.
2. For each pair of parts $V_i, V_j$ with $j \le i$ compute $\sigma(V_i, V_j)$. The pair *fails* if $\sigma(V_i, V_j) > \eta \, \lvert V_i \rvert^2 \, \lvert V_j \rvert$. For each pair that fails find $X \subseteq V_i$ and $Y \subseteq V_j$ as in @prop:szrl-codegree-test.
3. If the weight of all pairs that fail, in both orders, is at most $\varepsilon$, stop. The result is $\mathcal{P}$.
4. Otherwise cut each part by all sets of step 2 that lie in it. This gives the new partition $\mathcal{P}$. Go to step 2.
:::

::: proposition prop:szrl-algorithm (The algorithm is correct)
@alg:szrl-partition stops after fewer than $2^{20} \, \varepsilon^{-21}$ rounds of cuts, and its result is an $\varepsilon$-regular partition.
:::

::: proof
When it stops, all pairs that do not fail are $\varepsilon$-regular by part 1 of @prop:szrl-codegree-test, and the others have a weight of at most $\varepsilon$. In a round of cuts the pairs that fail have a weight of more than $\varepsilon$. For each of them part 2 gives $\lvert X \rvert \lvert Y \rvert (d(X, Y) - d)^2 > \left( \frac{\eta}{8} \right)^4 \lvert V_i \rvert \lvert V_j \rvert$. The proof of @lem:szrl-energy-boost, with these sets in place of the witnesses, shows that the energy grows by more than $\varepsilon \left( \frac{\eta}{8} \right)^4 = \varepsilon \left( \frac{\varepsilon^5}{32} \right)^4 = 2^{-20} \varepsilon^{21}$. The energy is at most 1.
:::

So for fixed $\varepsilon$ the time is polynomial in $n$. To find all numbers $c(u, v)$ for one pair takes about $a^2 b$ steps, and the sum over all pairs of parts is at most $n^3$ per round. The number of parts is again bounded by a tower. This does not disturb the running time, since there are never more than $n$ parts.

One round in Go:

```go file=examples/D7/regularity/regularity.go region=step
cells := make([][][]int, len(parts))
for i := range parts {
    cells[i] = [][]int{parts[i]}
}
weight, n := 0, len(g)
for i, a := range parts {
    for j, b := range parts[:i+1] {
        x, y, ok := g.Witness(a, b, eta)
        if ok {
            continue
        }
        weight += len(a) * len(b)
        if i != j {
            weight += len(a) * len(b) // the pair (b, a) counts too
        }
        cutPart(cells, i, x)
        cutPart(cells, j, y)
    }
}
if float64(weight) <= eps*float64(n*n) {
    return parts, true
}
return flatten(cells), false
```

## What happens in practice

The number $\eta = \frac{\varepsilon^5}{4}$ is tiny: for $\varepsilon = 0.25$ it is about $0.00024$. The terms of @eq:szrl-sigma with $u = v$ alone have the sum $a (d - d^2) b$. This is more than $\eta a^2 b$ if $a < \frac{d - d^2}{\eta}$, so for $d = \frac{1}{2}$ each pair with fewer than 1000 vertices in $A$ fails. In a graph with a few hundred vertices the algorithm with this $\eta$ would end at single vertices. We run the program with a larger number $\eta$ and look at the energy.

Take the random graph with 240 vertices and three hidden groups of 80 vertices, with the probabilities of the graph in @fig:szrl-opening. Its density is $0.470$, and the partition into the hidden groups has the energy $0.3107$. The table shows `Partition` with $\varepsilon = 0.1$ and $\eta = 0.02$.

| round | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| parts | 1 | 4 | 29 | 240 |
| energy | 0.2209 | 0.2625 | 0.3159 | 0.4700 |

After two rounds the energy is above the energy of the hidden groups. The program has found the structure. The third round destroys the result: the parts are so small that random differences look like structure, and each vertex becomes its own part. The energy $0.4700$ is then the density of the graph, since each block is one cell.

The function `Greedy` is more careful. In each round it cuts only one pair, the one with the largest growth. @fig:szrl-iteration shows six of its steps on the same graph. After three steps there are 8 parts with the energy $0.3098$, close to the hidden groups. All later steps together gain less than $0.004$. A curve that becomes flat like this is the practical sign that the structure is found.

::: pitfall pit:szrl-practice (Regularity lemma and data)
Do not use the constants of the lemma to plan a computation. For a graph from practice the bound of the theorem says nothing, and the test with the constants of the proof fails for every pair. The idea is useful all the same: compute densities, cut where the common neighbors deviate most, and stop when the energy stops growing.
:::

::: check chk:szrl-computing
1. Let $A$ and $B$ have $k$ vertices each, and let the edges between them form a perfect matching. Find $\sigma(A, B)$.
2. The test accepts a pair with $\eta = 0.02$. For which $\varepsilon$ does @prop:szrl-codegree-test then say that it is $\varepsilon$-regular?
3. Why does the function `Step` add the weight of a pair twice if `i != j`?
:::
