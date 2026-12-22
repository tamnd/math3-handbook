---
title: Algorithms
---

The proof of @thm:dsc-spencer looks at all $2^n$ colorings, as @alg:dsc-partial-search does for $n \le 20$. So it gives no fast algorithm. For 25 years the known efficient algorithms reached only the order $\sqrt{n \ln n}$ of a random coloring.

## The algorithms of Bansal and of Lovett and Meka

Bansal gave a randomized algorithm that runs in polynomial time and finds a coloring with discrepancy $O(\sqrt{n})$ for $n$ sets on $n$ points [@bansal2010]. His algorithm moves a vector in $[-1, 1]^n$ in small random steps. It chooses the law of each step by solving a semidefinite program, and the partial coloring lemma shows that the program has a solution. Lovett and Meka found a simpler walk, which needs no semidefinite program and no theorem on the existence of colorings [@lovettmeka2015]. Their main step is a partial coloring with real entries.

::: proposition prop:dsc-lovett-meka (Lovett and Meka) {lean="none: a randomized algorithm with Gaussian walks; algorithms are not modeled"}
Let $v_1, \dots, v_m$ be vectors in $\mathbb{R}^n$, let $x_0 \in [-1, 1]^n$, and let $c_1, \dots, c_m \ge 0$ be numbers with
$$ \sum_{i=1}^{m} \exp(-c_i^2/16) \le \frac{n}{16} . $$
Let $\delta > 0$. A randomized algorithm finds, with probability at least $1/10$, a point $x \in [-1, 1]^n$ with $\lvert (x - x_0) \cdot v_i \rvert \le c_i \lVert v_i \rVert$ for each $i$ and $\lvert x_j \rvert \ge 1 - \delta$ for at least $n/2$ indices $j$. Its running time is polynomial in $m$, $n$ and $1/\delta$.
:::

We state this result without proof [@lovettmeka2015, Theorem 4]. For a set system, let $v_i$ be the vector of zeros and ones of $S_i$, so that $\lVert v_i \rVert = \sqrt{\lvert S_i \rvert} \le \sqrt{n}$. For $m = n$ the condition holds with all $c_i$ equal to $4 \sqrt{\ln 16} = 6.66$. Then the first step moves every sum by at most $6.66 \sqrt{n}$, and it brings at least half of the coordinates close to $\pm 1$. As in the proof of @thm:dsc-spencer, we repeat the step on the coordinates that remain, and at the end we round. The numbers $c_i$ grow slowly from step to step, as $\lambda$ does in the proof of @thm:dsc-spencer, and the bounds of the steps still have a sum $O(\sqrt{n})$.

## The walk

The walk of Lovett and Meka lives in the polytope of the points $x \in [-1, 1]^n$ with $\lvert (x - x_0) \cdot v_i \rvert \le c_i \lVert v_i \rVert$ for each $i$. It starts at $x_0$ and takes small Gaussian steps. When a coordinate reaches $\pm 1$, it freezes. When a constraint of a set reaches its bound, the set is tight. Each later step is orthogonal to the frozen coordinates and to the tight sets, so the walk stays on the faces it has reached. Since the walk moves along the faces of the polytope, it is called an edge walk. The condition on the $c_i$ makes sure that few sets become tight, so many coordinates freeze.

The program runs a simple form of the walk on set systems, with $x_0 = 0$ and one bound $b$ for all sets. A full coloring needs every coordinate frozen. So when the walk reaches a vertex of the polytope before that, the program raises the bound.

::: algorithm alg:dsc-walk (A simple edge walk)
1. let $x = 0$ and $b = \delta$, with no point frozen and no set tight
2. if every point is frozen, return the coloring $x$ and the bound $b$
3. if the frozen coordinates and the tight sets span $\mathbb{R}^n$, let $b \leftarrow b + \delta$, and let no set be tight
4. draw a vector $u$ of independent standard normal entries, project it onto the space orthogonal to the frozen coordinates and the tight sets, and multiply it by $\gamma$
5. let $x \leftarrow x + \tau u$, with the largest $\tau \le 1$ that keeps $x$ in $[-1, 1]^n$ and every $\lvert x(S_i) \rvert \le b$
6. freeze each point with $x_j = \pm 1$, make each set with $\lvert x(S_i) \rvert = b$ tight, and go to step 2
:::

The bound $b$ only grows, and every step keeps $\lvert x(S_i) \rvert \le b$ for every set. So the coloring that the walk returns has discrepancy at most the last bound. @fig:dsc-walk shows a path in the square.

::: figure fig:dsc-walk {fig=d4-dsc-walk width=1}
The walk of @alg:dsc-walk for $n = 2$ points and the one set $S = \{1, 2\}$, with $\delta = 1/2$ and steps of size $\gamma = 0.1$ (seed 4). The walk starts at 0 in the strip $\lvert x_1 + x_2 \rvert \le 1/2$, wanders to its edge, and then moves along the edge to the side $x_1 = 1$. There it stands at a vertex, so the bound rises to 1, the lighter strip. Then it moves down the side to the corner $(1, -1)$. The path has 92 steps and one rise of the bound.
:::

The function `Walk` in `examples/D4/discrepancy` keeps an orthonormal basis of the span of the frozen coordinates and the tight sets. It adds each new constraint by the Gram-Schmidt step, done twice for accuracy, and it treats a value within $10^{-9}$ of a bound as on it. One step reads as follows.

```go file=examples/D4/discrepancy/discrepancy.go region=walk
u := make([]float64, n)
for k := range u {
    u[k] = rng.NormFloat64()
}
for _, q := range basis {
    d := dot(q, u)
    for k := range u {
        u[k] -= d * q[k]
    }
}
tau := 1.0
for j := range u {
    u[j] *= gamma
    if !frozen[j] && u[j] != 0 {
        tau = min(tau, (math.Copysign(1, u[j])-x[j])/u[j])
    }
}
for i, set := range s.Sets {
    if d := sumF(set, u); !tight[i] && d != 0 {
        tau = min(tau, (math.Copysign(bound, d)-sumF(set, x))/d)
    }
}
for j := range x {
    x[j] += tau * u[j]
}
```

The test runs the walk on ten random systems of 50 sets on 50 points, with $\delta = \sqrt{50}$ and $\gamma = 0.1$. It checks that the walk ends at a full coloring, that every set sum is at most the last bound, and that this bound is at least $\delta$. We prove no bound on the number of rises of $b$. @exr:dsc-compute-walk compares the walk with other colorings.

## What the chapter did not cover

Geometric discrepancy asks how evenly $n$ points can lie in the unit square with respect to all rectangles, disks or other shapes; the book of Matoušek treats it [@matousek1999]. The Komlós conjecture asks for signs $x_j$ such that $\sum_j x_j v_j$ has all entries bounded by an absolute constant, for all vectors $v_j$ of length at most 1. It implies the conjecture of Beck and Fiala, and it is open. Banaszczyk's theorem gives the bound $O(\sqrt{\log n})$ for it [@banaszczyk1998].

::: check chk:dsc-algorithms
1. Check that $n \exp(-c^2/16) \le n/16$ holds for $c = 4 \sqrt{\ln 16}$, and compute $c$.
2. In @fig:dsc-walk, why does the walk stand at a vertex when it reaches the side $x_1 = 1$ on the edge of the strip?
3. Why does every step of @alg:dsc-walk keep the sums of the tight sets fixed?
:::
