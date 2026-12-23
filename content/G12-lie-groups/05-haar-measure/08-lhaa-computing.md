---
title: Computing
---

## A random rotation

::: algorithm alg:lhaa-random-rotation (Random rotation)
Output: a random element of $SO(3)$ with the law $\mu_{SO(3)}$.

1. Take four independent standard normal numbers $x = (x_0, x_1, x_2, x_3)$. If $x = 0$, repeat this step.
2. Put $q = x/|x|$, a unit quaternion.
3. Return the matrix of $\rho(q)$, the map $v \mapsto qv\bar q$.
:::

The point $q$ is uniform on $S^3$ (@ex:lhaa-moments). So its law is $\mu_{SU(2)}$, and the law of $\rho(q)$ is invariant because $\rho$ is a homomorphism onto $SO(3)$. By the uniqueness it is $\mu_{SO(3)}$.

```go file=examples/G12/haar/rotation.go region=rotation
func RandomRotation(r *rand.Rand) Rotation {
    a, b, c, d := r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()
    n := a*a + b*b + c*c + d*d
    if n == 0 {
        return RandomRotation(r)
    }
    s := 2 / n // the matrix of v -> qv/q for q = a + bi + cj + dk
    return Rotation{
        {1 - s*(c*c+d*d), s * (b*c - a*d), s * (b*d + a*c)},
        {s * (b*c + a*d), 1 - s*(b*b+d*d), s * (c*d - a*b)},
        {s * (b*d - a*c), s * (c*d + a*b), 1 - s*(b*b+c*c)},
    }
}
```

## A chain of subgroups

For $O(n)$ we can build the matrix from small to large, with one random vector for each size. Let $H \cong O(n - 1)$ be the group of the matrices $\begin{pmatrix} 1 & 0 \\ 0 & h \end{pmatrix}$ in $O(n)$. For $v \in S^{n-1}$ let $A(v)$ be the [[householder-reflection|reflection]] $I - \frac{2}{|w|^2} \, ww^{\mathsf{T}}$ with $w = \mathbf{e}_1 - v$. It exchanges $\mathbf{e}_1$ and $v$. Let $A(\mathbf{e}_1) = I$.

::: algorithm alg:lhaa-subgroup (Random orthogonal matrix)
Input: $n \ge 1$. Output: a random element of $O(n)$ with the law $\mu_{O(n)}$.

1. Let $Q$ be the $1 \times 1$ matrix $(\varepsilon)$, where $\varepsilon$ is $1$ or $-1$ with probability $\frac12$ each.
2. For $k = 2, \dots, n$ take $x \in \mathbb{R}^k$ with independent standard normal entries. If $x = 0$, take a new $x$. Let $v = x/|x|$, and replace $Q$ by $A(v)\begin{pmatrix} 1 & 0 \\ 0 & Q \end{pmatrix}$.
3. Return $Q$.
:::

*Why it works.* For $n = 1$ the sign has the law $\mu_{O(1)}$. Let $n \ge 2$, and by induction let $Q$ have the law $\mu_H$ and be independent of the uniform point $v$. The coset in $O(n)/H = S^{n-1}$ of the point $v$ is $A(v)H$, because $A(v)\mathbf{e}_1 = v$. The map $A$ is continuous except at $\mathbf{e}_1$. So by @eq:lhaa-weil the mean of $f(A(v)Q)$ is $\int_{S^{n-1}}\int_H f(A(v)h) \, d\mu_H(h) \, d\lambda(v) = \int_{O(n)} f \, d\mu_{O(n)}$ for each Borel function $f \ge 0$ on $O(n)$. Here $\lambda$ is $\sigma$ divided by its total mass.

The random sign is necessary. With probability $1$ each $A(v)$ is a reflection, so the result has the determinant $\varepsilon(-1)^{n-1}$. With $\varepsilon = 1$ we would get only one component of $O(n)$. With $\varepsilon = (-1)^{n-1}$ in place of a random sign we get the law of $Q$ under the condition $\det Q = 1$. It is invariant under $SO(n)$, so it is $\mu_{SO(n)}$.

```go file=examples/G12/haar/orthogonal.go region=orthogonal
func RandomOrthogonal(r *rand.Rand, n int) [][]float64 {
    q := identity(n)
    if r.Intn(2) == 0 {
        q[n-1][n-1] = -1
    }
    for s := n - 2; s >= 0; s-- { // the size is k = n - s
        w, l := make([]float64, n), 0.0
        for l == 0 { // a zero vector has no direction
            for i := s; i < n; i++ {
                w[i] = r.NormFloat64()
            }
            l = norm(w)
        }
        for i := range w {
            w[i] = -w[i] / l
        }
        w[s]++ // now w = e - v
        reflect(q, w, s)
    }
    return q
}
```

::: example ex:lhaa-tests (Three tests)
A test with random numbers must allow for chance. The mean of $N$ independent results has the standard error $s/\sqrt N$, where $s^2$ is the variance of one result. The tests of the package use fixed seeds. For 100,000 random rotations the mean angle was $126.57^\circ$, with the standard error $0.12^\circ$. The exact mean is $126.48^\circ$. For the moments @eq:lhaa-moments we take 20,000 matrices for each $n$:

| $n$ | mean of $g_{11}^2$ | exact | mean of $g_{11}^4$ | exact |
| --- | --- | --- | --- | --- |
| $3$ | $0.3356$ | $0.3333$ | $0.2020$ | $0.2000$ |
| $4$ | $0.2493$ | $0.2500$ | $0.1240$ | $0.1250$ |
| $5$ | $0.2010$ | $0.2000$ | $0.0858$ | $0.0857$ |

All six differ from the exact numbers by less than $2$ standard errors. The entries of $Q^{\mathsf{T}}Q - I$ are at most $10^{-12}$ in absolute value, and about half of the determinants are $1$.
:::

::: check chk:lhaa-computing
1. For which $n$ does @alg:lhaa-subgroup with $\varepsilon = 1$ give a matrix of determinant $1$ with probability $1$?
2. How many normal numbers does @alg:lhaa-subgroup use, and how many does @prop:lhaa-qr use?
3. Change step 1 of @alg:lhaa-random-rotation: choose $x$ uniformly in the cube $[-1, 1]^4$. Which points can we reject to get the correct law?
:::
