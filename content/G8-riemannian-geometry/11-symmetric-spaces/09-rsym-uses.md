---
title: Uses and computing
---

The space $\mathcal{P}_n^1$ is a Hadamard manifold on which $\mathrm{SL}(n, \mathbb{R})$ acts. So facts on Hadamard manifolds give facts on matrices.

## Maximal compact subgroups

::: corollary cor:rsym-maximal-compact (Compact groups of matrices)
Let $n \ge 2$, and let $C \subseteq \mathrm{SL}(n, \mathbb{R})$ be a compact subgroup. There is an $h \in \mathrm{SL}(n, \mathbb{R})$ with $h^{-1}Ch \subseteq \mathrm{SO}(n)$. No compact subgroup of $\mathrm{SL}(n, \mathbb{R})$ contains $\mathrm{SO}(n)$ properly.
:::

::: proof
The group $C$ acts on $\mathcal{P}_n^1$ by the isometries $A \mapsto gAg^{\mathsf{T}}$. By @thm:chad-cartan-fixed-point there is a $P \in \mathcal{P}_n^1$ with $gPg^{\mathsf{T}} = P$ for all $g \in C$. Let $h = P^{1/2}$, so $\det h = 1$. For $k = h^{-1}gh$ we get $kk^{\mathsf{T}} = h^{-1}gPg^{\mathsf{T}}h^{-1} = 1$.

Now let $\mathrm{SO}(n) \subseteq C$. Then $kPk^{-1} = P$ for all $k \in \mathrm{SO}(n)$. So each eigenspace of $P$ is kept by all rotations, and $P$ is a multiple of $1$. As $\det P = 1$, $P = 1$. So $gg^{\mathsf{T}} = 1$ for all $g \in C$.
:::

The first part also follows from the mean of an inner product over $C$. The geometric proof works in each symmetric space of noncompact type.

## The centre of mass

The mean of numbers is the least point of the sum of the squared distances. This makes sense in each metric space.

::: definition def:rsym-mean (Centre of mass)
Let $H$ be a Hadamard manifold, $a_1, \dots, a_m \in H$, and let $w_i > 0$ with $\sum w_i = 1$. The **Riemannian centre of mass** of the points $a_i$ with the weights $w_i$ is the least point of $f(x) = \frac{1}{2} \sum_i w_i \, d(x, a_i)^2$.
:::

::: proposition prop:rsym-mean (Existence and error)
1. The function $f$ has exactly one least point $c$. It is the only zero of $\operatorname{grad} f(x) = -\sum_i w_i \exp_x^{-1}(a_i)$.
2. $d(x, c) \le |\operatorname{grad} f(x)|$ for all $x \in H$.
3. For each isometry $\varphi$ of $H$ the centre of mass of the points $\varphi(a_i)$ is $\varphi(c)$.
:::

::: proof
By @prop:chad-convex $f$ is smooth and $\operatorname{Hess} f \ge g$. The formula of the gradient is the first variation @thm:rgeo-first-variation. Since $f(x) \to \infty$ for $d(x, a_1) \to \infty$ and closed balls are compact, a least point $c$ exists, and $\operatorname{grad} f(c) = 0$. Let $c$ be any zero of the gradient, and $x \ne c$. Let $\gamma \colon [0, 1] \to H$ be the geodesic from $c$ to $x$, of length $L$. Then $h = f \circ \gamma$ has $h'' \ge L^2$ and $h'(0) = 0$, so
$$ L^2 \le h'(1) = \langle \operatorname{grad} f(x), \gamma'(1) \rangle \le |\operatorname{grad} f(x)| \, L . $$
This is 2, and it shows that there is no second zero. Part 3 holds because $\varphi$ keeps $d$.
:::

This point is in general not the centre of the smallest ball of Section 8.5: for $0, \frac{1}{4}, 1$ in $\mathbb{R}$ the points are $\frac{5}{12}$ and $\frac{1}{2}$.

In $\mathcal{P}_n$ write a tangent vector $V$ at $X$ as $S = X^{-1/2}VX^{-1/2}$. Then $|V|_X^2 = \operatorname{tr} S^2$, and by @thm:rsym-spd $\exp_X^{-1}(A)$ becomes $\log(X^{-1/2}AX^{-1/2})$. So the centre of mass $X$ of $A_1, \dots, A_m$ is the solution of
$$ \sum_{i=1}^m w_i \log \big( X^{-1/2} A_i X^{-1/2} \big) = 0 . $$ {#eq:rsym-karcher}
The trace gives $\log\det X = \sum w_i \log\det A_i$. For the arithmetic mean the determinant can be much larger.

::: example ex:rsym-means (Means that have a formula)
For two matrices with equal weights the centre of mass is the middle $\gamma(\frac{1}{2})$ of the geodesic. For $1$ and $\operatorname{diag}(4, 9)$ it is $\operatorname{diag}(2, 3)$, while the arithmetic mean is $\operatorname{diag}(2.5, 5)$. If all $A_i$ commute, $X = \exp(\sum w_i \log A_i)$ solves @eq:rsym-karcher. It is the geometric mean of the eigenvalues in a common eigenbasis.
:::

## Computing

::: algorithm alg:rsym-spd (Distance and geodesic)
Input: $A, B \in \mathcal{P}_n$ and $t \in \mathbb{R}$.

1. Compute $A^{\pm 1/2}$ from the eigenvalues and an orthogonal eigenbasis of $A$.
2. In the same way compute $S = \log(A^{-1/2}BA^{-1/2})$.
3. Return $d(A, B) = (\operatorname{tr} S^2)^{1/2}$ and $\gamma(t) = A^{1/2}e^{tS}A^{1/2}$.
:::

```go file=examples/G8/symmetric/symmetric.go region=spd
// Fn returns f(A) for a symmetric matrix A: it applies f to the eigenvalues.
func Fn(A Mat, f func(float64) float64) Mat {
    x, U := Eigen(A)
    for i := range x {
        x[i] = f(x[i])
    }
    return Mul(U, Diag(x...), U.T())
}

func invRoot(x float64) float64 { return 1 / math.Sqrt(x) }

// Log returns S = log(A^(-1/2) B A^(-1/2)), the velocity at A of the geodesic [0, 1] from A to B.
func Log(A, B Mat) Mat {
    r := Fn(A, invRoot)
    return Fn(Mul(r, B, r), math.Log)
}

// Exp returns the end A^(1/2) exp(S) A^(1/2) of the geodesic [0, 1] from A with the velocity S.
func Exp(A, S Mat) Mat {
    r := Fn(A, math.Sqrt)
    return Mul(r, Fn(S, math.Exp), r)
}

// Dist returns the distance from A to B.
func Dist(A, B Mat) float64 { return Norm(Log(A, B)) }

// Geodesic returns the point at the time t of the geodesic from A at the time 0 to B at the time 1.
func Geodesic(A, B Mat, t float64) Mat {
    return Exp(A, Fn(Log(A, B), func(x float64) float64 { return t * x }))
}
```

::: algorithm alg:rsym-mean (Centre of mass)
Input: $A_1, \dots, A_m \in \mathcal{P}_n$, weights $w_i$, a start $X$, an error $\varepsilon > 0$, and a largest number of steps.

1. Compute $S = \sum w_i \log(X^{-1/2}A_iX^{-1/2})$ and $r = (\operatorname{tr} S^2)^{1/2}$.
2. If $r \le \varepsilon$ or the number of steps is reached, return $X$ and $r$.
3. Replace $X$ by $X^{1/2}e^SX^{1/2}$, and go to 1.
:::

```go file=examples/G8/symmetric/symmetric.go region=mean
// Pull returns the sum of w_i Log(X, A_i). This is minus the gradient at X of the function whose least point is the mean.
func Pull(X Mat, A []Mat, w []float64) Mat {
    S := Zero(len(X))
    for i := range A {
        S = Add(S, w[i], Log(X, A[i]))
    }
    return S
}

// Mean goes from X in the direction Pull, until this vector has length at most eps, or for at most limit steps. It returns
// the last point, the length there, which bounds the distance to the mean, and the number of steps.
func Mean(X Mat, A []Mat, w []float64, eps float64, limit int) (Mat, float64, int) {
    for n := 0; ; n++ {
        S := Pull(X, A, w)
        if r := Norm(S); r <= eps || n == limit {
            return X, r, n
        }
        X = Exp(X, S)
    }
}
```

By @prop:rsym-mean the returned $r$ is a proved bound for the distance to the centre of mass, whatever the steps did. We do not prove that $r$ tends to $0$. For the matrices of @fig:rsym-mean the program takes $13$ steps for $\varepsilon = 10^{-10}$, from $A_1$. @exr:rsym-newton uses the Hessian of $f$ and needs fewer steps.

::: figure fig:rsym-mean {fig=g8-rsym-mean width=0.95}
Five positive definite matrices as ellipses (light), on one centre, and their means with equal weights. (a) The centre of mass. Its ellipse has the area $0.884\pi$, the geometric mean of the five areas. (b) The arithmetic mean, with the area $1.327\pi$.
:::

::: check chk:rsym-uses
1. Is $\mathrm{O}(n)$ a maximal compact subgroup of $\mathrm{GL}(n, \mathbb{R})$?
2. Does part 1 of @prop:rsym-mean hold on $S^1$ for two opposite points?
3. Find the centre of mass of $1$, $1$ and $\operatorname{diag}(8, 27)$ with equal weights.
:::
