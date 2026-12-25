---
title: Two problems solved through the dual
---

In this section the dual is easier to solve than the primal problem, and it says more about the answer. The first problem is the support vector machine of C. Cortes and V. Vapnik [@cortes1995], a method that sorts points into two classes. The second is the distribution of maximum entropy of E. T. Jaynes [@jaynes1957].

## The support vector machine

Points $a_1, \dots, a_N \in \mathbb{R}^n$ have the labels $y_k \in \{ -1, +1 \}$. We look for a hyperplane $\langle w, a \rangle + \beta = 0$ with the points of label $+1$ on one side and those of label $-1$ on the other. When one such hyperplane exists, many do. The best one keeps the largest distance from the points. Scale $(w, \beta)$ so that $y_k (\langle w, a_k \rangle + \beta) \ge 1$ for all $k$. Then the two hyperplanes $\langle w, a \rangle + \beta = \pm 1$ bound a strip with no point inside, of the width $2 / \lVert w \rVert$.

::: definition def:ldual-svm (Support vector machine)
The **support vector machine** (SVM) with the hard margin for the labelled points $(a_k, y_k)$ is the problem
$$ \text{minimize } \tfrac12 \lVert w \rVert^2 \quad \text{subject to} \quad y_k (\langle w, a_k \rangle + \beta) \ge 1 , \quad k = 1, \dots, N , $$ {#eq:ldual-svm}
in the variables $w \in \mathbb{R}^n$ and $\beta \in \mathbb{R}$. A new point $a$ gets the label $\operatorname{sign}(\langle w, a \rangle + \beta)$.
:::

::: lean def:ldual-svm
:::

The problem is a convex quadratic program in $n + 1$ variables with $N$ constraints. The number $N$ of points is often much larger than $n$, and the points enter the dual only through their inner products.

::: proposition prop:ldual-svm-dual (The dual of the SVM) {lean="none: the computation of the dual and the existence of optimal points need strong duality, which Mathlib does not have"}
The dual of @eq:ldual-svm is
$$ \text{maximize } \sum_k \lambda_k - \frac12 \Big\lVert \sum_k \lambda_k y_k a_k \Big\rVert^2 \quad \text{subject to} \quad \lambda \ge 0 , \quad \sum_k \lambda_k y_k = 0 . $$ {#eq:ldual-svm-dual}
If both classes are nonempty and some hyperplane separates them strictly, both problems have optimal points, the values agree, and $w^* = \sum_k \lambda^*_k y_k a_k$.
:::

::: proof
The Lagrange function is
$$ \tfrac12 \lVert w \rVert^2 + \sum_k \lambda_k \big( 1 - y_k (\langle w, a_k \rangle + \beta) \big) = \tfrac12 \lVert w \rVert^2 - \Big\langle w, \sum_k \lambda_k y_k a_k \Big\rangle - \beta \sum_k \lambda_k y_k + \sum_k \lambda_k . $$
The term in $\beta$ is bounded below only when $\sum_k \lambda_k y_k = 0$. The part in $w$ has its minimum at $w = \sum_k \lambda_k y_k a_k$, where it is $-\frac12 \lVert w \rVert^2$. This gives @eq:ldual-svm-dual. A strict separator, scaled, satisfies the constraints with some $(w, \beta)$, and then $(2w, 2\beta)$ satisfies them strictly, a Slater point. The objective is bounded below by $0$, so @thm:ldual-strong-duality gives the equal values and a dual optimal $\lambda^*$. The primal problem has a minimizer. A point of label $+1$ bounds $\beta$ below by $1 - \langle w, a_k \rangle$, and a point of label $-1$ bounds it above by $-1 - \langle w, a_k \rangle$. So the feasible points with $\lVert w \rVert \le \lVert w_0 \rVert$, for one feasible $(w_0, \beta_0)$, form a compact set, and the objective has a minimum on it. By @prop:ldual-kkt-gap the gradient of the Lagrange function in $w$ is zero at $(w^*, \lambda^*)$, which is the formula for $w^*$.
:::

::: proposition prop:ldual-support-vectors (Support vectors) {lean="none: the proof needs strong duality for this problem, which Mathlib does not have"}
Let $(w^*, \beta^*)$ solve @eq:ldual-svm and $\lambda^*$ solve @eq:ldual-svm-dual. If $\lambda^*_k > 0$, then $y_k (\langle w^*, a_k \rangle + \beta^*) = 1$, so $a_k$ lies on the edge of the strip, and $\beta^* = y_k - \langle w^*, a_k \rangle$.
:::

::: proof
The KKT conditions hold by @prop:ldual-kkt-gap, and complementary slackness gives the equation. Multiply it by $y_k$ and use $y_k^2 = 1$.
:::

The points $a_k$ with $\lambda^*_k > 0$ are the **support vectors**. They lie on the edge of the strip, and the answer depends on them only. The other points can move, as long as they stay out of the strip, and $(w^*, \beta^*)$ does not change. @fig:ldual-svm shows a set of $18$ points with three support vectors.

::: figure fig:ldual-svm {fig=c4-ldual-svm width=0.75}
Nine points with the label $-1$ (hollow) and nine with the label $+1$ (filled). The solid line is the hyperplane of the SVM, $120 a_1 + 50 a_2 = 449$, and the dashed lines bound the strip of the width $1.4$. The three circled points $(1.9, 2.6)$, $(3.0, 3.6)$ and $(4.0, 1.2)$ are the support vectors, with $\lambda^* \approx 1.020$, $0.824$ and $0.196$.
:::

The dual @eq:ldual-svm-dual uses the points only through the numbers $\langle a_k, a_l \rangle$. A map $\psi$ into a space of higher dimension can replace $a_k$ by $\psi(a_k)$, and the inner products by a *kernel* $K(a_k, a_l) = \langle \psi(a_k), \psi(a_l) \rangle$. The kernel is often cheap even when $\psi$ is long: $(1 + \langle a, b \rangle)^2$ is the inner product of the vectors of all monomials of degree at most $2$, with suitable weights. Then the classes need only be separable after the map, and the label of a new point is the sign of $\sum_k \lambda^*_k y_k K(a_k, a) + \beta^*$. @exr:ldual-cortes-vapnik separates the four points of the XOR pattern in this way.

## The soft margin

When no hyperplane separates the classes, @eq:ldual-svm has no feasible point. The soft margin allows a point to violate its constraint at the cost $C \xi_k$:
$$ \text{minimize } \tfrac12 \lVert w \rVert^2 + C \sum_k \xi_k \quad \text{subject to} \quad y_k (\langle w, a_k \rangle + \beta) \ge 1 - \xi_k , \quad \xi \ge 0 . $$ {#eq:ldual-soft-margin}
The new variables change the dual in one place. The infimum over $\xi_k$ of $(C - \lambda_k - \eta_k) \xi_k$, where $\eta_k \ge 0$ is the multiplier of $\xi_k \ge 0$, is finite only when $\lambda_k + \eta_k = C$. So the dual is @eq:ldual-svm-dual with the box $0 \le \lambda_k \le C$ in place of $\lambda \ge 0$. A point inside the strip or on the wrong side has $\xi^*_k > 0$, so $\eta^*_k = 0$ and $\lambda^*_k = C$ by complementary slackness. A small $C$ gives a wide strip with many support vectors, and a large $C$ a narrow one, as in @fig:ldual-soft-margin.

::: figure fig:ldual-soft-margin {fig=c4-ldual-soft-margin width=0.95}
The points of @fig:ldual-svm with two more points in each class, on the wrong side. Each panel shows the soft margin for one value of $C$. (a) $C = 0.05$: the strip has the width $3.70$, with $18$ support vectors. (b) $C = 0.2$: the width $2.62$, with $12$ support vectors. (c) $C = 10$: the width $2.15$, with $10$ support vectors. Support vectors are circled. In each panel the four added points are on the wrong side.
:::

The dual has one equation and a box, which suggests changing two multipliers at a time. Move $\lambda_i$ by $y_i t$ and $\lambda_j$ by $-y_j t$. This keeps $\sum_k \lambda_k y_k$ fixed, and $w$ moves by $t (a_i - a_j)$. Along this line the dual objective is a concave quadratic function of $t$ with the second derivative $-\lVert a_i - a_j \rVert^2$, so the best $t$ is a formula, cut to the box. This is the method of J. Platt, called *sequential minimal optimization*, here with all pairs taken in turn [@platt1998].

::: algorithm alg:ldual-svm-coordinate (Pairwise coordinate ascent for the SVM dual) {lean="none: the routine is an iterative method on floating point numbers with a tolerance, and Mathlib has no specification for its output"}
Input: points $a_k$, labels $y_k$, the bound $C$ (or $+\infty$), a tolerance.
1. $\lambda \leftarrow 0$, $w \leftarrow 0$
2. for each pair $i \ne j$ with $a_i \ne a_j$:
3.     $G_k \leftarrow 1 - y_k \langle w, a_k \rangle$ for $k = i, j$
4.     $t \leftarrow (y_i G_i - y_j G_j) / \lVert a_i - a_j \rVert^2$, cut so that $\lambda_i + y_i t$ and $\lambda_j - y_j t$ stay in $[0, C]$
5.     $\lambda_i \leftarrow \lambda_i + y_i t$, $\lambda_j \leftarrow \lambda_j - y_j t$, $w \leftarrow w + t (a_i - a_j)$
6. repeat step 2 until no $\lvert t \rvert$ exceeds the tolerance
7. $\beta \leftarrow$ the mean of $y_k - \langle w, a_k \rangle$ over the $k$ with $0 < \lambda_k < C$
:::

The number $G_k$ is the partial derivative of the dual objective in $\lambda_k$, so step 4 is Newton's step on the line, which is exact for a quadratic function. Step 7 uses @prop:ldual-support-vectors. If every $\lambda_k$ is $0$ or $C$, step 7 has no terms. Then the KKT conditions give only bounds on $\beta$: the margin is at least $1$ where $\lambda_k = 0$ and at most $1$ where $\lambda_k = C$. Any $\beta$ between the bounds serves, and the program takes the midpoint. Each step costs $O(n)$ operations, and the program in `examples/C4/dual/` reaches the answer of @fig:ldual-svm to $10^{-9}$.

```go file=examples/C4/dual/dual.go region=svm-pair
for k := range d {
    d[k] = a[i][k] - a[j][k]
}
eta := dot(d, d) // the curvature of the dual along the pair
if eta == 0 {
    continue
}
gi, gj := 1-y[i]*dot(w, a[i]), 1-y[j]*dot(w, a[j]) // partial derivatives of the dual
t := (y[i]*gi - y[j]*gj) / eta
lo1, hi1 := box(lam[i], y[i], C)  // keep λ_i + y_i t in [0, C]
lo2, hi2 := box(lam[j], -y[j], C) // keep λ_j − y_j t in [0, C]
t = math.Min(math.Max(t, math.Max(lo1, lo2)), math.Min(hi1, hi2))
lam[i] += y[i] * t
lam[j] -= y[j] * t
addScaled(w, t, d) // w = Σ λ_k y_k a_k moves by t (a_i − a_j)
```

## Maximum entropy

A die shows the faces $1, \dots, 6$, and all we know is that the mean of many throws is $4.5$. Which distribution $p$ on the faces should we assume? Jaynes proposed the one of largest *entropy* $H(p) = -\sum_k p_k \log p_k$, with $0 \log 0 = 0$. The entropy is largest, $\log 6$, for the uniform distribution, and it is $0$ for a die that always shows one face. So the choice adds as little information as the data allow.

In general there are $N$ outcomes, each outcome $k$ has a feature vector $f_k \in \mathbb{R}^d$, and the means $m = \sum_k p_k f_k$ are given. The problem is
$$ \text{maximize } H(p) \quad \text{subject to} \quad p \in \Delta_N , \quad \sum_k p_k f_k = m . $$ {#eq:ldual-max-entropy}
The function $-H$ is convex, as a sum of the convex functions $p_k \log p_k$. Put
$$ Z(\theta) = \sum_k e^{\langle \theta, f_k \rangle} , \qquad p_\theta(k) = \frac{e^{\langle \theta, f_k \rangle}}{Z(\theta)} , \qquad \theta \in \mathbb{R}^d . $$

::: proposition prop:ldual-max-entropy (Maximum entropy through the dual) {lean="none: Mathlib has no maximum entropy result for exponential families, and the proof needs long gradient computations"}
For every distribution $p$ with the means $m$ and every $\theta$,
$$ H(p) \le \log Z(\theta) - \langle \theta, m \rangle . $$ {#eq:ldual-entropy-bound}
If $\theta^*$ minimizes the convex function $\phi(\theta) = \log Z(\theta) - \langle \theta, m \rangle$, then $p_{\theta^*}$ has the means $m$, and it is the only solution of @eq:ldual-max-entropy.
:::

::: proof
Use $\log t \le t - 1$, with equality only at $t = 1$. Summing over the $k$ with $p_k > 0$,
$$ \sum_k p_k \log \frac{p_\theta(k)}{p_k} \le \sum_k p_k \Big( \frac{p_\theta(k)}{p_k} - 1 \Big) \le 1 - 1 = 0 . $$
So $H(p) \le -\sum_k p_k \log p_\theta(k) = \sum_k p_k \big( \log Z(\theta) - \langle \theta, f_k \rangle \big) = \log Z(\theta) - \langle \theta, m \rangle$. Equality forces $p_\theta(k) = p_k$ where $p_k > 0$, and $\sum_{p_k > 0} p_\theta(k) = 1$. Since every $p_\theta(k)$ is positive, this means $p = p_\theta$.

The function $\log Z$ is a log-sum-exp of linear functions of $\theta$, so $\phi$ is convex by @prop:cvxf-log-sum-exp. Its gradient is $\nabla \phi(\theta) = \sum_k p_\theta(k) f_k - m$. At a minimizer the gradient is zero, so $p_{\theta^*}$ has the means $m$. For it the bound holds with equality, so $p_{\theta^*}$ has the largest entropy among the distributions with the means $m$, and it is the only one.
:::

The bound @eq:ldual-entropy-bound is weak duality, and $\phi$ is the negative of the dual function. Take the multiplier $-\theta$ for the means and the best multiplier for $\sum_k p_k = 1$. Then the infimum of the Lagrange function is $\langle \theta, m \rangle - \log Z(\theta)$ (@exr:ldual-die). The primal problem has $N$ unknowns, and the dual has only $d$. The answer has the form of a Gibbs distribution, the exponential of a linear function of the features, which @exr:kkt-entropy found from the KKT conditions. The dual is smooth and convex, and its Hessian is the covariance matrix of the features under $p_\theta$, so Newton's method suits it.

::: algorithm alg:ldual-max-entropy (Maximum entropy by Newton's method on the dual) {lean="none: the routine is an iterative Newton method on floating point numbers, and Mathlib has no specification for its output"}
Input: features $f_1, \dots, f_N \in \mathbb{R}^d$, means $m$, a tolerance.
1. $\theta \leftarrow 0$
2. compute $p_\theta$, the gradient $g = \sum_k p_\theta(k) f_k - m$ and the covariance $H = \sum_k p_\theta(k) (f_k - \bar f)(f_k - \bar f)^{\mathsf T}$, where $\bar f = g + m$
3. stop if $\lVert g \rVert$ is below the tolerance
4. solve $H s = g$
5. halve $t$, starting from $t = 1$, until $\phi(\theta - ts) \le \phi(\theta) - \frac14 t \langle g, s \rangle$
6. $\theta \leftarrow \theta - ts$ and go to step 2
:::

```go file=examples/C4/dual/dual.go region=max-entropy
phi, g, H := entropyDual(f, m, theta) // φ(θ), its gradient E_θ f − m and its Hessian Cov_θ f
if math.Sqrt(dot(g, g)) <= tol {
    break
}
lu, err := linsys.Factor(H, true)
if err != nil {
    return nil, nil, steps, err
}
dir := lu.Solve(g) // the Newton step is −H⁻¹g
t := 1.0
for {
    next := append([]float64(nil), theta...)
    addScaled(next, -t, dir)
    if v, _, _ := entropyDual(f, m, next); v <= phi-0.25*t*dot(g, dir) || t < 1e-12 {
        theta = next
        break
    }
    t /= 2
}
```

For the die, $f_k = k$ and $d = 1$. The answer is $p_k = r^k / \sum_l r^l$ with $r = e^{\theta^*}$, a geometric distribution cut to the six faces. The equation $\sum_k (k - 4.5) r^k = 0$ has the root $r \approx 1.4493$, reached in four Newton steps from $\theta = 0$ with the tolerance $10^{-12}$ on $\lvert g \rvert$. The entropy is $1.6136$, less than $\log 6 \approx 1.7918$, and it equals $\phi(\theta^*)$ to $10^{-12}$. @fig:ldual-max-entropy shows the distribution. A dual minimizer exists for each mean strictly between $1$ and $6$, since the mean of $p_\theta$ tends to $6$ as $\theta \to \infty$ and to $1$ as $\theta \to -\infty$.

::: figure fig:ldual-max-entropy {fig=c4-ldual-max-entropy width=0.7}
The distribution of largest entropy on the faces of a die with the mean $4.5$. The probabilities are about $0.054$, $0.079$, $0.114$, $0.165$, $0.240$ and $0.347$. Each is $1.449$ times the one before. The dashed line is the uniform distribution $\frac16$, the answer for the mean $3.5$.
:::

Optimal transport, which moves one distribution onto another at the least cost, is a third problem with a useful dual. Its dual has a price for each place, and it is a linear program of Chapter 5.

::: check chk:ldual-applications
Two points $a_1 = 0$ and $a_2 = 2$ on the real line have the labels $-1$ and $+1$. Solve the dual @eq:ldual-svm-dual, and find $w^*$, $\beta^*$ and the width of the strip.
:::
