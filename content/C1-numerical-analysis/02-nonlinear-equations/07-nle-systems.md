---
title: Systems of equations
---

The circle $x^2 + y^2 = 4$ and the parabola $y = x^2 - 1$ meet at two points. To find the one near $(1, 1)$ we must solve two equations in two unknowns, $\mathbf{f}(\mathbf{x}) = \mathbf{0}$ with
$$ \mathbf{f}(x, y) = \begin{pmatrix} x^2 + y^2 - 4 \\ x^2 - y - 1 \end{pmatrix} . $$
Bisection has no analogue in the plane, but fixed point iteration and Newton's method carry over.

## Fixed points in $\mathbb{R}^n$

::: proposition prop:nle-contraction-rn (Contractions in a norm)
Let $\lVert \cdot \rVert$ be a norm on $\mathbb{R}^n$, let $D \subseteq \mathbb{R}^n$ be closed, and let $\mathbf{g} : D \to D$ satisfy $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ with $L < 1$. Then $\mathbf{g}$ has exactly one fixed point $\mathbf{p}$ in $D$, and from every $\mathbf{x}_0 \in D$ the points $\mathbf{x}_{n + 1} = \mathbf{g}(\mathbf{x}_n)$ satisfy $\lVert \mathbf{x}_n - \mathbf{p} \rVert \le L^n \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert / (1 - L)$.
:::

::: proof
By induction $\lVert \mathbf{x}_{k + 1} - \mathbf{x}_k \rVert \le L^k \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert$. Summing the geometric series gives $\lVert \mathbf{x}_m - \mathbf{x}_n \rVert \le L^n \lVert \mathbf{x}_1 - \mathbf{x}_0 \rVert / (1 - L)$ for $m > n$. So the sequence is Cauchy, and it has a limit $\mathbf{p}$, in $D$ since $D$ is closed. As $\mathbf{g}$ is continuous, $\mathbf{p} = \mathbf{g}(\mathbf{p})$. Let $m \to \infty$ for the bound. Two fixed points would satisfy $\lVert \mathbf{p} - \mathbf{q} \rVert \le L \lVert \mathbf{p} - \mathbf{q} \rVert$, so they are equal.
:::

::: lean prop:nle-contraction-rn
:::

This is @thm:cmap-banach for $\mathbb{R}^n$, and the choice of norm matters. The map $\mathbf{g}(\mathbf{x}) = A \mathbf{x}$ with rows $(0.5, 1)$ and $(0, 0.5)$ has $\lVert A \rVert_\infty = 1.5$. In the norm $\max(\lvert x_1 \rvert, 4 \lvert x_2 \rvert)$ it is a contraction with $L = 0.75$, since $\lvert 0.5 x_1 + x_2 \rvert \le 0.5 \lVert \mathbf{x} \rVert + \lVert \mathbf{x} \rVert/4$.

## Newton's method for systems

Near $\mathbf{x}_n$ we have $\mathbf{f}(\mathbf{x}_n + \mathbf{s}) \approx \mathbf{f}(\mathbf{x}_n) + J_{\mathbf{f}}(\mathbf{x}_n) \mathbf{s}$, with the [[jacobian-matrix|Jacobian matrix]] of @def:jacobian-matrix. Setting the right side to $\mathbf{0}$ gives the step.

::: definition def:nle-newton-system (Newton's method for systems)
Let $\mathbf{f} : D \to \mathbb{R}^n$ be differentiable on an open set $D \subseteq \mathbb{R}^n$. **Newton's method for systems** solves the linear system
$$ J_{\mathbf{f}}(\mathbf{x}_n) \, \mathbf{s}_n = -\mathbf{f}(\mathbf{x}_n) $$ {#eq:nle-newton-system}
and takes $\mathbf{x}_{n + 1} = \mathbf{x}_n + \mathbf{s}_n$, as long as $J_{\mathbf{f}}(\mathbf{x}_n)$ is invertible.
:::

::: lean def:nle-newton-system
:::

A step costs one value of $\mathbf{f}$, one Jacobian with $n^2$ entries, and the solution of a linear system by Gaussian elimination, about $\tfrac23 n^3$ operations (Chapter 7). In Go, with the max norm of the step as the test:

```go file=examples/C1/roots/system.go region=newton-system
x := xs[n]
fx := F(x)
for i := range fx {
    fx[i] = -fx[i]
}
s := Solve(J(x), fx) // J(x) s = -F(x)
xn := make([]float64, len(x))
size := 0.0
for i := range x {
    xn[i] = x[i] + s[i]
    size = math.Max(size, math.Abs(s[i]))
}
xs = append(xs, xn)
if size <= tol {
    break
}
```

A non-example: solving the first equation for $x$ with $y$ fixed, then the second for $y$ with $x$ fixed, is not Newton's method. It ignores the coupling of the unknowns, and in general it converges only linearly.

::: theorem thm:nle-newton-system (Local convergence of Newton's method for systems) {lean="none: the proof needs the mean value inequality for the Jacobian matrix and the Banach lemma on inverses at each step, and it is long"}
Let $\mathbf{f}$ be continuously differentiable on an open convex set $D$ with $\mathbf{f}(\mathbf{p}) = \mathbf{0}$. Use the Euclidean norm and its matrix norm. Let $J = J_{\mathbf{f}}$ satisfy $\lVert J(\mathbf{p})^{-1} \rVert \le \beta$ and $\lVert J(\mathbf{x}) - J(\mathbf{y}) \rVert \le \gamma \lVert \mathbf{x} - \mathbf{y} \rVert$ on $D$. Let the ball $B$ of radius $r < 1/(2 \beta \gamma)$ about $\mathbf{p}$ lie in $D$. Then from every $\mathbf{x}_0 \in B$ Newton's method stays in $B$, converges to $\mathbf{p}$, and $\mathbf{e}_n = \mathbf{x}_n - \mathbf{p}$ satisfies
$$ \lVert \mathbf{e}_{n + 1} \rVert \le 2 \beta \gamma \lVert \mathbf{e}_n \rVert^2 . $$ {#eq:nle-newton-system-bound}
:::

::: proof
For $\mathbf{x} \in B$ put $E = J(\mathbf{p})^{-1} (J(\mathbf{p}) - J(\mathbf{x}))$. Then $\lVert E \rVert \le \beta \gamma r < \tfrac12$ and $J(\mathbf{x}) = J(\mathbf{p})(I - E)$. By @prop:man-neumann $J(\mathbf{x})$ is invertible with $\lVert J(\mathbf{x})^{-1} \rVert \le \beta/(1 - \tfrac12) = 2\beta$.

Let $\mathbf{x}_n \in B$. From @eq:nle-newton-system and $\mathbf{f}(\mathbf{p}) = \mathbf{0}$,
$$ \mathbf{e}_{n + 1} = J(\mathbf{x}_n)^{-1} \bigl( \boldsymbol{\varphi}(\mathbf{p}) - \boldsymbol{\varphi}(\mathbf{x}_n) \bigr) , \qquad \boldsymbol{\varphi}(\mathbf{y}) = \mathbf{f}(\mathbf{y}) - J(\mathbf{x}_n) \mathbf{y} . $$
On the segment from $\mathbf{x}_n$ to $\mathbf{p}$ the derivative $J(\mathbf{y}) - J(\mathbf{x}_n)$ of $\boldsymbol{\varphi}$ has a norm at most $\gamma \lVert \mathbf{e}_n \rVert$. The [[mean-value-inequality|mean value inequality]] (@thm:mean-value-inequality) gives $\lVert \boldsymbol{\varphi}(\mathbf{p}) - \boldsymbol{\varphi}(\mathbf{x}_n) \rVert \le \gamma \lVert \mathbf{e}_n \rVert^2$, and so @eq:nle-newton-system-bound. Then $\lVert \mathbf{e}_{n + 1} \rVert \le 2 \beta \gamma r \lVert \mathbf{e}_n \rVert$ with $2 \beta \gamma r < 1$, so $\mathbf{x}_{n + 1} \in B$, and $\mathbf{e}_n \to \mathbf{0}$.
:::

For the circle and the parabola $J_{\mathbf{f}}(x, y)$ has the rows $(2x, 2y)$ and $(2x, -1)$. From $(1, 1)$ the first step solves $2 s_1 + 2 s_2 = 2$, $2 s_1 - s_2 = 1$, so $\mathbf{x}_1 = (5/3, 4/3)$. The intersection has $y = (\sqrt{13} - 1)/2$ and $x = \sqrt{y + 1}$. The Go example prints $n$, $\mathbf{x}_n$ and the error in the max norm:

```text
0 1 1 5.2e-01
1 1.6666666666666667 1.3333333333333333 1.5e-01
2 1.5242424242424242 1.3030303030303032 6.8e-03
3 1.5175048765213659 1.3027756557168322 1.5e-05
4 1.5174899136257489 1.3027756377319948 7.4e-11
5 1.5174899135519797 1.3027756377319946 0.0e+00
6 1.5174899135519797 1.3027756377319946 0.0e+00
```

The quotients $\lVert \mathbf{e}_{n + 1} \rVert / \lVert \mathbf{e}_n \rVert^2$ settle near $0.33$. @fig:nle-system shows the points.

::: figure fig:nle-system {fig=c1-nle-system width=0.9}
Newton's method for the circle $x^2 + y^2 = 4$ and the parabola $y = x^2 - 1$. Left: the two curves meet at about $(\pm 1.517, 1.303)$. Right: the box enlarged, with the steps from $(1, 1)$ to $(5/3, 4/3)$, then to $(1.524, 1.303)$ and onto the intersection.
:::

## Conditions at the start, and cheaper steps

@thm:nle-newton-system assumes facts at the unknown root. L. Kantorovich proved a theorem with assumptions at the start only [@kantorovich1948; @ortega2000]. Let $\lVert J(\mathbf{x}_0)^{-1} \rVert \le \beta$, let the first step have the length $\eta$, and let $J$ have the Lipschitz constant $\gamma$. If $h = \beta \gamma \eta \le \tfrac12$, and the ball about $\mathbf{x}_0$ of radius $(1 - \sqrt{1 - 2h})/(\beta \gamma)$ lies in $D$, then it holds a root, and Newton's method from $\mathbf{x}_0$ converges to it.

When the Jacobian is expensive, the chord method keeps $J(\mathbf{x}_0)$ for all steps, so one LU factorization serves them all, and converges linearly. Finite differences can replace the derivatives. C. Broyden's method changes the matrix by a matrix of rank one at each step and converges superlinearly [@broyden1965; @kelley2003].

::: pitfall pit:nle-inverse
Do not compute $J_{\mathbf{f}}(\mathbf{x}_n)^{-1}$. Solve @eq:nle-newton-system, which costs less and is more accurate. If the convergence is linear when it should be quadratic, check the Jacobian against finite differences first.
:::

::: check chk:nle-systems
1. Write $J_{\mathbf{f}}$ for $\mathbf{f}(x, y) = (x y - 1, x - y)$ and do one step from $(2, 1)$.
2. Why does @thm:nle-newton-system need $r < 1/(2 \beta \gamma)$ and not only $J_{\mathbf{f}}(\mathbf{p})$ invertible?
3. What does the chord method gain and what does it lose?
:::
