---
title: Rounding vectors
---

Half of the edges is easy for MAX-CUT. Goemans and Williamson found the ratio $0.878$ with a new idea: solve a problem with vectors in place of signs, and come back to signs with a random plane [@goemanswilliamson1995].

## From signs to vectors

Let $G$ be a graph with the vertices $1, \dots, n$ and rational weights $w_{ij} \geq 0$ on the edges. Give each vertex a sign $x_i \in \{1, -1\}$. The edge $ij$ is cut if $x_i x_j = -1$, so the weight of the cut is $\sum_{ij} w_{ij} \frac{1 - x_i x_j}{2}$. Now allow unit vectors $v_i \in \mathbb{R}^n$ in place of the signs:
$$
\text{maximize } \sum_{ij \in E} w_{ij} \frac{1 - \langle v_i, v_j \rangle}{2} \quad \text{subject to } \|v_i\| = 1 \text{ for all } i .
$$ {#eq:inap-vector-program}
Let $\mathrm{sdp}(G)$ be the largest value. The signs are the case in which all vectors are $v$ or $-v$. So $\mathrm{sdp}(G) \geq \mathrm{maxcut}(G)$. Such a larger problem is called a relaxation.

The matrix $X$ with the entries $X_{ij} = \langle v_i, v_j \rangle$ is [[positive-semidefinite|positive semidefinite]] and has the diagonal entries $1$. Each such matrix comes from $n$ unit vectors. The value is linear in $X$. A semidefinite program maximizes a linear function of a symmetric matrix that is positive semidefinite and satisfies finitely many linear equations. So @eq:inap-vector-program is such a program. We state the next fact on its solution without proof.

*Accuracy.* There is an algorithm with the following property. For a rational number $\eta \in (0, 1)$ it finds a symmetric rational matrix $X'$ with the diagonal entries $1$ for which $X' + \eta I$ is positive semidefinite, and
$$
\sum_{ij \in E} w_{ij} \frac{1 - X'_{ij}}{2} \geq \mathrm{sdp}(G) - \eta\, w(E), \qquad w(E) = \sum_{ij \in E} w_{ij} .
$$ {#eq:inap-accuracy}
Its time is polynomial in the length of the input and in $\log(1/\eta)$. This follows from the ellipsoid method [@grotschellovaszschrijver1981]. An exact solution is too much to ask, since its entries can be irrational.

## The random plane

::: theorem thm:inap-goemans-williamson (Goemans and Williamson) {lean="none: the solution of semidefinite programs is not in Mathlib"}
By the fact @eq:inap-accuracy on semidefinite programs the following holds. Let
$$
\alpha = \min_{0 < \theta \leq \pi} \frac{2}{\pi} \cdot \frac{\theta}{1 - \cos \theta} = 0.878567\dots
$$
For each rational $\varepsilon \in (0, \frac12)$ there is an algorithm with random bits and polynomial time that finds, for each graph $G$ with rational weights $w_{ij} \geq 0$, a cut with the mean weight at least $(\alpha - \varepsilon)\, \mathrm{maxcut}(G)$. Moreover $\mathrm{maxcut}(G) \geq \alpha\, \mathrm{sdp}(G)$.
:::

This is the [[goemans-williamson-algorithm|**Goemans-Williamson algorithm**]]. The idea of the proof: a random plane through the origin separates two vectors with a probability that is their angle divided by $\pi$ (@fig:inap-plane). Compare this with the contribution of the edge to the program, for each angle.

::: figure fig:inap-plane {fig=d14-inap-plane width=0.75}
Two unit vectors with the angle $\theta$, seen in their own plane. The random plane appears as a line. It separates the vectors if it lies in one of the two shaded sectors, each with the angle $\theta$.
:::

::: proof
*The vectors.* Let $w(E) > 0$, since otherwise each cut is best. Take $X'$ from @eq:inap-accuracy for $\eta = \varepsilon/4$, and put $X = (X' + 2\eta I)/(1 + 2\eta)$. The matrix $X' + \eta I$ is positive semidefinite, so $X$ is positive definite. Its diagonal entries are $1$. Its value is
$$
\sum_{ij \in E} \frac{w_{ij}}{2} \Bigl( 1 - \frac{X'_{ij}}{1 + 2\eta} \Bigr) \geq \frac{1}{1 + 2\eta} \sum_{ij \in E} w_{ij} \frac{1 - X'_{ij}}{2} \geq (1 - 2\eta) \bigl( \mathrm{sdp}(G) - \eta\, w(E) \bigr) .
$$
A random cut has half of the weight on average, as in @thm:drnd-max-cut, so $w(E) \leq 2\, \mathrm{maxcut}(G) \leq 2\, \mathrm{sdp}(G)$. Hence the value is at least $(1 - 2\eta)^2\, \mathrm{sdp}(G) \geq (1 - 4\eta)\, \mathrm{sdp}(G) = (1 - \varepsilon)\, \mathrm{sdp}(G)$. Write $X = V^{\mathsf{T}} V$ with the algorithm of Cholesky (@alg:cholesky). The columns of $V$ are unit vectors $v_1, \dots, v_n$ with $\langle v_i, v_j \rangle = X_{ij}$.

*The plane.* Choose a vector $r \in \mathbb{R}^n$ with independent standard normal entries. The vertex $i$ goes to the first side if $\langle v_i, r \rangle \geq 0$, and to the second side if not. The density of $r$ is $(2\pi)^{-n/2} e^{-\|r\|^2/2}$. It depends only on the length of $r$, so it is the same in each orthonormal basis.

*One edge.* Let $\theta \in [0, \pi]$ be the angle between $v_i$ and $v_j$. If $\theta = 0$, the edge is never cut. If $\theta = \pi$, it is cut unless $\langle v_i, r \rangle = 0$, and this has the probability $0$. In the other cases take an orthonormal basis whose first two vectors span the plane of $v_i$ and $v_j$. The first two entries of $r$ in this basis are a point of this plane, and its direction is uniform on the circle. The signs of the two inner products differ if and only if the line orthogonal to this direction separates $v_i$ from $v_j$ (@fig:inap-plane). These directions are two arcs of the length $\theta$, so
$$
\Pr[\text{the edge } ij \text{ is cut}] = \frac{2\theta}{2\pi} = \frac{\theta}{\pi} .
$$

*The comparison.* By the choice of $\alpha$ we have $\frac{\theta}{\pi} \geq \alpha \frac{1 - \cos\theta}{2}$ for $0 < \theta \leq \pi$. For $\theta = 0$ both sides are $0$. Multiply by $w_{ij} \geq 0$ and add. The mean weight of the cut is at least
$$
\alpha \sum_{ij \in E} w_{ij} \frac{1 - \langle v_i, v_j \rangle}{2} \geq \alpha (1 - \varepsilon)\, \mathrm{sdp}(G) \geq (\alpha - \varepsilon)\, \mathrm{maxcut}(G) .
$$
The largest cut is at least the mean, so $\mathrm{maxcut}(G) \geq \alpha(1 - \varepsilon)\, \mathrm{sdp}(G)$ for each $\varepsilon$, and hence $\mathrm{maxcut}(G) \geq \alpha\, \mathrm{sdp}(G)$.

*The constant.* The quotient $q(\theta) = \frac{2}{\pi} \frac{\theta}{1 - \cos\theta}$ tends to $\infty$ for $\theta \to 0$, and $q(\pi) = 1$. Its derivative is $0$ if $1 - \cos\theta = \theta \sin\theta$, and for $0 < \theta < \pi$ this means $\tan\frac{\theta}{2} = \theta$. The function $\tan\frac\theta2 - \theta$ is strictly convex on $[0, \pi)$. It is $0$ at $\theta = 0$, where its slope is $-\frac12$, and it tends to $\infty$. So it has exactly one zero $\theta_0 > 0$. This is $\theta_0 = 2.33112\dots$, or $133.56$ degrees. There $q(\theta_0) = \frac{2}{\pi \sin\theta_0} = 0.878567\dots < 1$, and this is the minimum (@fig:inap-constant).

*Finite numbers.* A program computes the vectors $v_i$ and $r$ only with finitely many digits. A sign can become wrong only if $|\langle v_i, r \rangle|$ is at most the error $\tau$ of the computed number. This number is a standard normal variable, so the probability is at most $\tau$. With $\tau = \varepsilon/n$ and similar bounds for the digits of $r$ all signs are right with a probability of at least $1 - 2\varepsilon$. Since $w(E) \leq 2\,\mathrm{maxcut}(G)$, the mean falls by at most $4\varepsilon\, \mathrm{maxcut}(G)$. Start with $\varepsilon/5$ in place of $\varepsilon$.
:::

::: figure fig:inap-constant {fig=d14-inap-constant width=0.9}
The chance that an edge is cut, divided by its contribution to the program, as a function of the angle. The least value $0.878567\dots$ is at $133.56$ degrees. The value at $144$ degrees belongs to the cycle with five vertices.
:::

The digits $0.878567$ are cut, not rounded: $\alpha = 0.8785672\dots$

*From the mean to one run.* Let $Z$ be the weight of the cut divided by $\mathrm{maxcut}(G)$. Then $Z \leq 1$ and $\mathbb{E}[Z] \geq \alpha - \varepsilon$. Let $p$ be the probability of $Z \geq \alpha - 2\varepsilon$. If $\alpha \leq 2\varepsilon$, then $p = 1$. Otherwise we get $\alpha - \varepsilon \leq p + \alpha - 2\varepsilon$, so $p \geq \varepsilon$. Let $s \geq 1$. Take the best cut of $\lceil s/\varepsilon \rceil$ independent runs. It has at least the part $\alpha - 2\varepsilon$ of the largest weight with a probability of at least $1 - (1 - \varepsilon)^{s/\varepsilon} \geq 1 - e^{-s}$.

## Five vertices

::: example ex:inap-five-cycle (The cycle with five vertices)
Take the cycle with five vertices and all weights $1$. The number of cut edges in a cycle is even, so the largest cut has $4$ edges. Put $v_1, \dots, v_5$ into a plane such that neighbours have the angle $\frac{4\pi}{5}$, which is $144$ degrees. The value is $5 \cdot \frac{1 - \cos(4\pi/5)}{2} = 4.5225$.

No choice is better. Let $L$ be the matrix with the quadratic form $\sum_{ij \in E} (x_i - x_j)^2$. Its largest eigenvalue is $2 - 2\cos\frac{4\pi}{5} = 3.6180$. Apply it to each coordinate of the vectors:
$$
\sum_{ij \in E} \frac{1 - \langle v_i, v_j \rangle}{2} = \frac14 \sum_{ij \in E} \|v_i - v_j\|^2 \leq \frac{3.6180\dots}{4} \sum_{i=1}^{5} \|v_i\|^2 = 4.5225\dots
$$
So $\mathrm{maxcut}/\mathrm{sdp} = 4/4.5225 = 0.88446$, near to $\alpha$. Each edge is cut with the probability $\frac45$. The mean is $4$, and no cut has more edges, so with these exact vectors each random plane gives a best cut, with probability one.
:::

For a maximization problem the [[integrality-gap|**integrality gap**]] of a relaxation is the greatest lower bound, over all instances with a positive optimum, of the optimum divided by the optimum of the relaxation. For a minimization problem it is the least upper bound of this quotient. For @eq:inap-vector-program the theorem shows that the integrality gap is at least $\alpha$. The cycle shows that it is at most $0.88446$. An algorithm that compares its cut only with $\mathrm{sdp}(G)$ cannot prove a ratio above this number.

If the weights can have both signs, the comparison for each edge fails. For sums $\sum_{i,j} a_{ij} \langle u_i, v_j \rangle$ with arbitrary real numbers $a_{ij}$, the inequality of Grothendieck compares the best value for unit vectors with the best value for signs, up to a constant. P8 proves this inequality.

A small program does not need the ellipsoid method. The function `Vectors` starts with random unit vectors. If all other vectors are fixed, then the best $v_i$ is the opposite direction of $\sum_j w_{ij} v_j$. The function takes the vertices in turn, `rounds` times. The value never falls, but this descent has no guarantee in this book. The type `Graph` has the number `N` of vertices and the list `Edges` of edges with the ends `U` and `V` and the weight `W`. The helper `Direction` returns a random unit vector, and `dot` is the inner product. `Round` cuts with the plane whose normal vector is `normal`.

```go file=examples/D14/approx/maxcut.go region=vectors
// Vectors starts with one random unit vector for each vertex and improves the value of the program
// for MAX-CUT. A step replaces the vector of one vertex by the best one for the other vectors.
func (g Graph) Vectors(dim, rounds int, rng *rand.Rand) [][]float64 {
    x := make([][]float64, g.N)
    for v := range x {
        x[v] = Direction(dim, rng)
    }
    for range rounds {
        for v := range x {
            pull := make([]float64, dim) // the weighted sum of the vectors of the neighbours
            for _, e := range g.Edges {
                if e.U != v && e.V != v {
                    continue
                }
                for i, c := range x[e.U+e.V-v] {
                    pull[i] += e.W * c
                }
            }
            if length := math.Sqrt(dot(pull, pull)); length > 1e-12 {
                for i, c := range pull {
                    x[v][i] = -c / length
                }
            }
        }
    }
    return x
}

// Round cuts the vectors with a plane. The vertices on its positive side get the value true.
func Round(x [][]float64, normal []float64) []bool {
    side := make([]bool, len(x))
    for v := range x {
        side[v] = dot(x[v], normal) >= 0
    }
    return side
}
```

::: check chk:inap-goemans-williamson
1. Which vectors solve @eq:inap-vector-program for a graph with two sides? What does the random plane do with them?
2. For a triangle the angle between each two vectors is $120$ degrees. Compute the value of the program, the largest cut and the mean of the algorithm.
3. Why does the proof need $w_{ij} \geq 0$? Name the step.
:::
