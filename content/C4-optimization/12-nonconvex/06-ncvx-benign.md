---
title: Benign nonconvex problems
---

The theorems of @sec:ncvx-escape find second-order stationary points. For some nonconvex problems that is enough, because every second-order stationary point is a global minimizer. This section names the property and proves it for the leading eigenvector, the oldest example.

## Benign functions

::: definition def:ncvx-benign (Benign function)
A function $f \colon \mathbb{R}^n \to \mathbb{R}$ of class $C^2$ is a **benign function** if every local minimizer of $f$ is a global minimizer and every other critical point of $f$ is a strict saddle point.
:::

::: lean def:ncvx-benign
:::

On a benign function with isolated critical points, @thm:ncvx-saddle-measure-zero says that gradient descent from a random start, if it converges, converges to a global minimizer with probability $1$. The function @eq:ncvx-saddle is benign. So is every convex function of class $C^2$ that has a minimizer, since all its critical points are global minimizers. The function $x^4 - x^2$ is benign, since $f''(0) = -2$ makes its local maximizer $0$ a strict saddle point in the sense of @def:ncvx-strict-saddle. The function $x^3$ is not, since its critical point $0$ is neither a minimizer nor a strict saddle.

## The leading eigenvector

Let $A$ be a symmetric $n \times n$ matrix. The [[rayleigh-quotient|Rayleigh quotient]] on the unit sphere $S^{n-1} = \{ x : \lVert x \rVert = 1 \}$ is $R(x) = x^{\mathsf T} A x$. By @thm:rayleigh, its maximum is the largest eigenvalue, reached at a unit eigenvector. The sphere is not convex, yet the problem is benign.

A point $x$ of the sphere is a critical point of $R$ on the sphere if the derivative of $R$ along every curve on the sphere through $x$ is $0$ at $x$. The tangent vectors at $x$ are the $d$ with $\langle d, x \rangle = 0$, and the derivative along $d$ is $\langle 2Ax, d \rangle$. So $x$ is critical exactly when $2Ax$ is a multiple of $x$, that is, when $x$ is an [[eigenvector|eigenvector]]. The part of $2Ax$ tangent to the sphere,
$$ \nabla_S R(x) = 2 \big( Ax - R(x) x \big) , $$ {#eq:ncvx-sphere-gradient}
is the gradient of $R$ on the sphere. We test the second order along great circles: a critical point $x$ is a strict saddle of the maximization if some great circle through $x$ has $R$ with a positive second derivative at $x$.

::: theorem thm:ncvx-rayleigh-landscape (The Rayleigh quotient is benign) {lean="none: the critical points on the sphere need Lagrange multipliers and the spectral theorem in a form that is long to use"}
Let $A$ be symmetric with the distinct eigenvalues $\lambda_1 > \lambda_2 > \dots > \lambda_n$ and the unit eigenvectors $v_1, \dots, v_n$. On the unit sphere:

1. the critical points of $R(x) = x^{\mathsf T} A x$ are the $2n$ points $\pm v_i$;
2. the points $\pm v_1$ are the global maximizers, and $\pm v_n$ the global minimizers;
3. for $i > 1$, along the great circle $\cos \theta \, v_i + \sin \theta \, v_1$ the second derivative of $R$ at $\theta = 0$ is $2(\lambda_1 - \lambda_i) > 0$, so $\pm v_i$ is a strict saddle of the maximization and not a local maximizer.

So each local maximizer of $R$ on the sphere is global.
:::

The plan of the proof follows, and @exr:ncvx-rayleigh-landscape-proof asks for the details.

1. The critical points are the unit eigenvectors, by @eq:ncvx-sphere-gradient. The eigenvalues are distinct, so each eigenspace is a line, which meets the sphere at two points.
2. Part 2 is @thm:rayleigh.
3. Let $u$ be a unit vector with $u \perp v_i$, and put $\gamma(\theta) = \cos \theta \, v_i + \sin \theta \, u$. Since $v_i^{\mathsf T} A u = \lambda_i v_i^{\mathsf T} u = 0$,
$$ R(\gamma(\theta)) = \lambda_i \cos^2 \theta + (u^{\mathsf T} A u) \sin^2 \theta = \lambda_i + (u^{\mathsf T} A u - \lambda_i) \sin^2 \theta . $$
The second derivative at $0$ is $2(u^{\mathsf T} A u - \lambda_i)$. With $u = v_1$ it is $2(\lambda_1 - \lambda_i)$.

The same computation with $u = v_n$ shows that $\pm v_i$ for $i < n$ is not a local minimizer. For the minimization of $R$, the roles of $v_1$ and $v_n$ swap, and that problem is benign too. @fig:ncvx-rayleigh shows the case $n = 3$.

::: figure fig:ncvx-rayleigh {fig=c4-ncvx-rayleigh width=1}
The Rayleigh quotient of the matrix $A$ with the rows $(2, 1, 0)$, $(1, 3, 1)$ and $(0, 1, 4)$ on the unit sphere, seen from two opposite sides. The eigenvalues are $3 + \sqrt3$, $3$ and $3 - \sqrt3$. The level curves are closed curves around the maximizers $\pm v_1$ and the minimizers $\pm v_3$. The level $R = 3$ consists of two great circles that cross at the saddles $\pm v_2$.
:::

## The power method as gradient ascent

Projected gradient ascent on the sphere takes the step $t$ along @eq:ncvx-sphere-gradient and returns to the sphere: $x \leftarrow y/\lVert y \rVert$ with $y = x + 2t(Ax - R(x)x)$. Let $R(x) > 0$, and take the step $t = 1/(2R(x))$. Then $y = Ax/R(x)$, and the step is $x \leftarrow Ax/\lVert Ax \rVert$, the power method.

::: algorithm alg:ncvx-power (The power method) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: a symmetric matrix $A$, a start $x_0 \ne 0$ and a tolerance $\varepsilon > 0$.
1. set $x = x_0/\lVert x_0 \rVert$
2. repeat:
3. | set $y = Ax$ and $R = x^{\mathsf T} y$
4. | if $\lVert y - R x \rVert \le \varepsilon$, return $R$ and $x$
5. | set $x = y/\lVert y \rVert$
:::

The test of line 4 is half the norm of the gradient @eq:ncvx-sphere-gradient. The function `Power` carries out lines 3 to 5:

```go file=examples/C4/nonconvex/nonconvex.go region=power
y := mul(A, x)
r := proximal.Dot(x, y)
res := 0.0
for i := range y {
    res += (y[i] - r*x[i]) * (y[i] - r*x[i])
}
if math.Sqrt(res) <= tol {
    return r, x, k
}
x = unit(y)
```

For the matrix of @fig:ncvx-rayleigh, the leading eigenvector is the direction of $(1, 1 + \sqrt3, 2 + \sqrt3)$. From $x_0 = (1, 0, 0)$ with $\varepsilon = 10^{-12}$, the power method stops after $65$ steps with $R = 4.732050807569$, and gradient ascent with the fixed step $t = 0.1$ stops after $71$ steps (`TestPower`). Both agree with the eigenvector to $10^{-10}$. The power method shrinks the part along $v_i$ by the factor $\lambda_i/\lambda_1$ at each step, here at worst $3/(3 + \sqrt3) \approx 0.634$.

The saddles have stable manifolds. A start with $\langle x_0, v_1 \rangle = 0$ keeps $\langle x, v_1 \rangle = 0$, and if also $\langle x_0, v_2 \rangle \ne 0$, the power method converges to $\pm v_2$. This set has measure zero on the sphere, so a random start avoids it.

## Principal component analysis

Let $y_1, \dots, y_m \in \mathbb{R}^n$ be data with the mean $\bar y$, and let $S$ be their [[sample-covariance|sample covariance matrix]]. The first [[principal-direction|principal direction]] is a unit $u$ that maximizes the variance $u^{\mathsf T} S u$ of the projected data. This is the problem of @thm:ncvx-rayleigh-landscape with $A = S$. So principal component analysis is a nonconvex problem that is benign when the eigenvalues of $S$ are distinct, and the power method solves it from almost every start.

## Low-rank factorization

Let $M$ be an $m \times n$ matrix and $r \ge 1$. Write a matrix of rank at most $r$ as $UV^{\mathsf T}$, with $U$ of size $m \times r$ and $V$ of size $n \times r$, and minimize
$$ f(U, V) = \lVert U V^{\mathsf T} - M \rVert_F^2 . $$ {#eq:ncvx-factorization}
The Eckart-Young-Mirsky theorem gives the minimum: the truncated singular value decomposition $M_r = \sum_{i \le r} \sigma_i u_i v_i^{\mathsf T}$. The function $f$ is not convex, and its minimizers are not isolated: $(UG, VG^{-\mathsf T})$ has the same value for every invertible $r \times r$ matrix $G$.

::: proposition prop:ncvx-baldi-hornik (Baldi and Hornik) {lean="none: Mathlib has no results on the landscape of matrix factorization, and the proof needs the singular value decomposition"}
Let the nonzero singular values of $M$ be distinct, and let $r$ be at most the rank of $M$. Every local minimizer $(U, V)$ of @eq:ncvx-factorization is a global minimizer, with $UV^{\mathsf T} = M_r$. At every other critical point, $UV^{\mathsf T} = \sum_{i \in I} \sigma_i u_i v_i^{\mathsf T}$ for a set $I$ of at most $r$ indices other than $\{1, \dots, r\}$, and the point is a saddle point.
:::

P. Baldi and K. Hornik proved this in 1989, under nondegeneracy conditions, for a neural network with one hidden layer of $r$ linear units, trained by least squares [@baldi1989]. The network maps an input $z$ to $UV^{\mathsf T} z$. With inputs whose sample covariance is the identity, its error is @eq:ncvx-factorization up to a constant, with $M$ the cross covariance of the outputs and the inputs. The case $m = n = r = 1$ shows the structure. The function $f(u, v) = (uv - 1)^2$ has the gradient $2(uv - 1)(v, u)$, so its critical points are the hyperbola $uv = 1$, all global minimizers, and the origin. The Hessian at the origin has the rows $(0, -2)$ and $(-2, 0)$, with the eigenvalues $2$ and $-2$, so the origin is a strict saddle. On the line $u = -v$ the gradient points along the line, toward the origin for small steps: this line is the stable manifold. @fig:ncvx-factorization shows the paths.

::: figure fig:ncvx-factorization {fig=c4-ncvx-factorization width=0.8}
The function $f(u, v) = (uv - 1)^2$ in the square $[-2.2, 2.2]^2$. The thick hyperbola $uv = 1$ is the set of global minimizers. The thin curves are the level curves $uv = k$ for $k = -2$, $-0.75$, $0.25$, $2$ and $3.5$, and the axes are part of the level $f = 1$ through the strict saddle at the origin. The paths of gradient descent with the step $0.05$ from twelve random starts in $[-2, 2]^2$, with the seed $7$, all end on the hyperbola. Only the starts on the line $u = -v$ go to the saddle.
:::

## Other benign problems

Several problems from signal processing and statistics are benign with high probability when the data are random and plentiful. In phase retrieval, a vector $x \in \mathbb{C}^n$ is to be recovered from the squared magnitudes $\lvert a_j^* x \rvert^2$ of $m$ measurements. J. Sun, Q. Qu and J. Wright proved in 2018 that for complex Gaussian $a_j$ and $m$ of the order $n \log^3 n$, the least squares function is benign with high probability, with the global minimizers $x e^{i\phi}$ [@sun2018]. R. Ge, J. D. Lee and T. Ma proved in 2016 that matrix completion in factored form has no bad local minimizer, under conditions on the matrix and the sample [@ge2016]. The loss of a neural network with nonlinear units does have bad local minimizers in general, and why gradient methods train large networks well is an open question.

::: check chk:ncvx-benign
Let $A = \operatorname{diag}(3, 2, 1)$. Find the critical points of $R$ on the unit sphere and the second derivatives of $R$ at $v_2 = (0, 1, 0)$ along the great circles toward $v_1$ and toward $v_3$. Run one step of the power method from $x_0 = (1, 1, 1)/\sqrt3$. By which factor does the part along $v_2$, relative to the part along $v_1$, shrink?
:::
