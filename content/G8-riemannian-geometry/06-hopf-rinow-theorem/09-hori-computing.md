---
title: Computing shortest geodesics
---

The proof of @thm:hori-closed-geodesic takes a limit and does not say how to find it. A program can make a loop shorter step by step. The package is `examples/G8/completeness`.

## Shortening a loop

Let $M$ be the quotient of a domain of $\mathbb{R}^n$ by a group of isometries, for example a torus or the cylinder $C_\lambda$. Let $T$ be an element of the group. The program keeps points $x_0, \dots, x_{n-1}$ of the domain, with $x_n = T(x_0)$. Shortest geodesics between neighbours make them a loop in $M$.

::: algorithm alg:hori-shorten (Shortening a loop)
Input: a metric $g$, an isometry $T$, points $x_0, \dots, x_{n-1}$ with close neighbours, and a number $\varepsilon > 0$.

1. For $i = 0, 1, \dots, n - 1$ in turn, replace $x_i$ by the middle of the shortest geodesic from $x_{i-1}$ to $x_{i+1}$. Here $x_{-1} = T^{-1}(x_{n-1})$ and $x_n = T(x_0)$. This is one sweep.
2. After ten sweeps compute the length $\sum_i d(x_i, x_{i+1})$.
3. Stop when ten sweeps make the loop shorter by less than $\varepsilon$.
:::

::: proposition prop:hori-shorten (What a sweep does)
Let $M$ be compact and connected, take $\delta$ from @lem:hori-near-loops, and let all neighbours of a loop be closer than $\frac{\delta}{2}$.

1. No step makes the loop longer, or the largest distance of neighbours larger. The loop stays in its class.
2. If a loop is the limit of a subsequence of the sweeps, it is a closed geodesic or constant.
:::

::: proof
Let $x$ have the neighbours $p$ and $q$, and let $m$ be the middle. Then $d(p, m) + d(m, q) = d(p, q) \le d(p, x) + d(x, q)$, and $d(p, m) = d(m, q) = \frac{1}{2} d(p, q)$ is at most the larger of $d(p, x)$ and $d(x, q)$. The piece from $p$ to $x$ and the piece from $p$ to $m$ both stay closer than $\frac{\delta}{2}$ to $p$, and the other two pieces stay as close to $q$. So the old and the new loop are closer than $\delta$ to each other, and they are in one class.

For 2 let $z$ be the limit loop. A sweep $S$ depends continuously on the points. The lengths of the loops decrease to a limit $\ell$, so $L(z) = \ell$ and $L(S(z)) = \ell$. So no step of the sweep of $z$ changes the length. Hence at each step $d(p, x) + d(x, q) = d(p, q)$. The two pieces at $x$ then form the shortest geodesic from $p$ to $q$. So the loop has no corner at $x$, and the step only moves $x$ along the loop. This holds for each point in turn, so $z$ has no corners.
:::

```go file=examples/G8/completeness/completeness.go region=shorten
// neighbours returns the points before and after loop[i]. The point after the last one is T(loop[0]).
func neighbours(T Deck, loop [][]float64, i int) (p, q []float64) {
    if n := len(loop); i > 0 {
        p = loop[i-1]
    } else {
        p = T.Undo(loop[n-1])
    }
    if i < len(loop)-1 {
        return p, loop[i+1]
    }
    return p, T.Do(loop[0])
}

// Sweep moves each point of the loop in turn to the middle of the geodesic between its two neighbours.
func Sweep(g Metric, T Deck, loop [][]float64, steps int) {
    for i := range loop {
        p, q := neighbours(T, loop, i)
        loop[i], _ = geodesics.Flow(g, p, between(g, p, q, steps, 1e-7), 0.5, steps)
    }
}

// Length returns the sum of the lengths of the geodesics from each point of the loop to the next one.
func Length(g Metric, T Deck, loop [][]float64, steps int) float64 {
    s := 0.0
    for i, p := range loop {
        _, q := neighbours(T, loop, i)
        s += geodesics.Speed(g, p, between(g, p, q, steps, 1e-10))
    }
    return s
}

// Shorten sweeps in rounds of ten until one round makes the loop shorter by less than tol. It returns the length and
// the number of sweeps, at most most.
func Shorten(g Metric, T Deck, loop [][]float64, steps, most int, tol float64) (float64, int) {
    last, k := Length(g, T, loop, steps), 0
    for k < most {
        for range 10 {
            Sweep(g, T, loop, steps)
        }
        k += 10
        next := Length(g, T, loop, steps)
        if last-next < tol {
            return next, k
        }
        last = next
    }
    return last, k
}
```

The function `between` finds the vector $v$ with $\exp_p(v) = q$, by steps like those of @alg:rgeo-shooting.

## Which loop is the shortest?

The proposition does not say that the limit is a shortest loop. The limit can depend on the start. So the program tries several starts.

::: algorithm alg:hori-classes (Shortest loops on a torus)
Input: a metric $g$ on $\mathbb{R}^2/\mathbb{Z}^2$, a class $(a, b) \ne (0, 0)$, and numbers $m$ and $n$.

1. Take $m$ parallel segments from $x$ to $x + (a, b)$, with $n$ points on each.
2. Apply ten sweeps to each loop, and keep the shortest result.
3. Apply @alg:hori-shorten to this loop.
:::

```go file=examples/G8/completeness/completeness.go region=classes
// Shortest looks for a shortest loop of the class (a, b) on the torus R^2/Z^2 with the metric g. It shortens m straight
// loops with n points for ten sweeps, keeps the shortest result, and shortens this one until it does not change.
func Shortest(g Metric, a, b float64, m, n int) ([][]float64, float64) {
    T := Shift(a, b)
    var best [][]float64
    length := math.Inf(1)
    for i := range m {
        s := float64(i) / float64(m) / (a*a + b*b)
        loop := Line(T, []float64{-b * s, a * s}, n)
        if l, _ := Shorten(g, T, loop, 3, 10, 1e-4); l < length {
            best, length = loop, l
        }
    }
    length, _ = Shorten(g, T, best, 4, 100, 1e-8)
    return best, length
}
```

The tests compare the results with known lengths.

- *The flat torus, class $(1, 2)$.* Eight points of a segment are moved at random by up to $0.2$ in each coordinate. After 40 sweeps the length is $2.236067977$, which is $\sqrt5$.
- *The cylinder $C_2$.* Four points on the line $x = y$ give a loop of the length $0.97890$. After 320 sweeps the length is $0.693147$, which is $\log 2$ (@ex:hori-cylinder-geodesic).
- *The horn of @ex:hori-horn.* Twelve points start on the circle $r = 0$. After 5 sweeps the first point is at $r = 0.585$, and after 15 sweeps at $r = 1.066$. The lengths are $3.416$ and $2.143$. The loop slides away, since $M$ is not compact.

::: example ex:hori-bump (A torus with a bump)
Let $\mathbb{R}^2/\mathbb{Z}^2$ have the metric of the graph of $h = \frac{1}{2} \sin^2(\pi x) \sin^2(\pi y)$, which is $g = dx^2 + dy^2 + dh^2$. The bump has the height $\frac{1}{2}$. We have $g \ge dx^2 + dy^2$, so each loop of the class $(a, b)$ has at least the length $\sqrt{a^2 + b^2}$. The line $y = 0$ has the length $1$, since $h = 0$ there. So the classes $(1, 0)$ and $(0, 1)$ have the shortest length $1$, and the program finds these lines.

For the class $(1, 1)$ the program finds a loop of the length $1.4679$ that goes around the bump (@fig:hori-shorten). The diagonal $x = y$ goes over the top. It is a closed geodesic by @prop:rgeo-fixed-set, since the reflection $(x, y) \mapsto (y, x)$ keeps $g$. Its length is $1.8394$. Sweeps that start on the diagonal stay on it, and sweeps that start close to it move away from it.

What is proved? Up to the errors of the computation, the loop of the program is a loop of the class. So the shortest length is between $\sqrt2 = 1.4142$ and $1.4679$. The numbers do not prove that no other loop is shorter.
:::

::: figure fig:hori-shorten {fig=g8-hori-shorten width=1.0}
Loops of the class $(1, 1)$ on the torus with a bump, with level lines of the height. (a) A loop with 8 points (dots) and the loops after one, two, three and four sweeps. (b) The loop of the program, of the length $1.4679$, and the closed geodesic over the top, of the length $1.8394$ (dashed).
:::

::: check chk:hori-computing
1. The points lie on a closed geodesic, but their distances are not equal. What does a sweep do?
2. Start with points on a parallel of $S^2$ north of the equator, with close neighbours. What happens to the lengths of the loops?
3. Give an upper and a lower bound for the length of a shortest loop of the class $(1, 2)$ on the torus with a bump. Use the length of one loop as an integral.
:::
