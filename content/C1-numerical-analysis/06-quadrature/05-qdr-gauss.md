---
title: Gaussian quadrature
---

An interpolatory rule with $n$ nodes has degree at least $n - 1$, whatever the nodes. Newton-Cotes rules fix the nodes and choose only the weights. If the nodes are free too, there are $2n$ numbers to choose, and one can hope for exactness on the $2n$ monomials $1, x, \dots, x^{2n - 1}$. For $n = 1$ on $[-1, 1]$ the midpoint rule $2 f(0)$ is exact for $1$ and $x$. For $n = 2$ the equations $w_1 + w_2 = 2$, $w_1 x_1 + w_2 x_2 = 0$, $w_1 x_1^{2} + w_2 x_2^{2} = \frac{2}{3}$, $w_1 x_1^{3} + w_2 x_2^{3} = 0$ have the solution $w_1 = w_2 = 1$, $x_{1,2} = \mp 1/\sqrt{3}$. Gauss saw in 1814 that the nodes are always the zeros of an orthogonal polynomial.

## The rule

Let $\omega \ge 0$ be a weight function on $[a, b]$ with $\int_a^b \omega > 0$, and let $I(f) = \int_a^b \omega f$; the $w_j$ are the weights of the rule. The inner product $\langle f, g \rangle = \int_a^b \omega f g$ has the monic orthogonal polynomials $p_0, p_1, \dots$ of @def:bap-orthogonal-polynomials. By @prop:bap-zeros-real the zeros of $p_n$ are real, simple and lie in $(a, b)$.

::: definition def:qdr-gauss (Gauss rule)
The Gauss rule with $n$ nodes for the weight $\omega$ is the interpolatory rule (@prop:qdr-interpolatory) whose nodes $x_1, \dots, x_n$ are the zeros of $p_n$. **Gaussian quadrature** is integration with Gauss rules. For $\omega = 1$ on $[-1, 1]$, where $p_n$ is a multiple of the Legendre polynomial $P_n$, it is called Gauss-Legendre quadrature.
:::

::: lean def:qdr-gauss
:::

::: theorem thm:qdr-gauss-exact (Exactness of Gauss rules)
The Gauss rule with $n$ nodes is exact for every polynomial of degree at most $2n - 1$.
:::

::: proof
Let $\deg q \le 2n - 1$. Divide by $p_n$: $q = s \, p_n + r$ with $\deg s \le n - 1$ and $\deg r \le n - 1$. Then $\int \omega s p_n = \langle s, p_n \rangle = 0$, since $p_n$ is orthogonal to all polynomials of lower degree, and so $I(q) = I(r)$. At the nodes $p_n(x_j) = 0$, so $Q_n(q) = Q_n(r)$. The rule is interpolatory with $n$ nodes, so it is exact for $r$, and $Q_n(q) = Q_n(r) = I(r) = I(q)$.
:::

::: lean thm:qdr-gauss-exact
:::

No rule with $n$ nodes is exact for all polynomials of degree $2n$: apply it to $\prod_j (x - x_j)^{2}$, which @exr:qdr-no-degree-2n does. So Gauss rules have the highest possible degree.

::: proposition prop:qdr-gauss-weights-positive (Positive weights)
The weights of a Gauss rule are positive, and $\sum_j w_j = \int_a^b \omega$.
:::

::: proof
The polynomial $\ell_j^{2}$ has degree $2n - 2$, so the rule is exact for it: $\int \omega \ell_j^{2} = \sum_i w_i \ell_j(x_i)^{2} = w_j$. The left side is positive, since $\ell_j^{2} \ge 0$ and it is not zero on any interval. The sum is the rule applied to $f = 1$.
:::

::: lean prop:qdr-gauss-weights-positive
:::

So $\sum_j \lvert w_j \rvert = \int \omega$, and the rule never amplifies errors in the values of $f$, unlike the Newton-Cotes rules of @sec:qdr-interpolatory. For Gauss-Legendre with $n = 3$ the nodes are $0, \pm \sqrt{3/5}$ with the weights $\frac{8}{9}, \frac{5}{9}, \frac{5}{9}$. For $\int_{-1}^{1} e^{x}$ the rules with $n = 2$ and $3$ have the errors $7.7 \cdot 10^{-3}$ and $6.5 \cdot 10^{-5}$, compared with $1.2 \cdot 10^{-2}$ for Simpson's rule with three values.

A second example: for $\omega(x) = (1 - x^{2})^{-1/2}$ on $[-1, 1]$ the orthogonal polynomials are the Chebyshev polynomials $T_n$ of @def:bap-chebyshev-t. The nodes are $\cos((2j - 1)\pi/(2n))$, and all the weights equal $\pi/n$. This Gauss-Chebyshev rule is the midpoint rule for $\int_0^\pi F(\theta) \, d\theta$ after the substitution $x = \cos \theta$.

## Error and convergence

::: theorem thm:qdr-gauss-error (Error of Gauss rules) {lean="none: the proof needs Hermite interpolation and its error, which Mathlib does not have"}
Let $f \in C^{2n}[a, b]$ and let $\ell(x) = \prod_{j = 1}^{n} (x - x_j)$. There is a $\xi \in [a, b]$ with
$$ I(f) - Q_n(f) = \frac{f^{(2n)}(\xi)}{(2n)!} \int_a^b \omega(x) \, \ell(x)^{2} \, dx . $$ {#eq:qdr-gauss-error}
:::

::: proof
Let $H$ be the Hermite interpolant of degree at most $2n - 1$ with $H(x_j) = f(x_j)$ and $H'(x_j) = f'(x_j)$, from @thm:itp-hermite. The rule uses only the values at the nodes, so $Q_n(f) = Q_n(H)$, and by @thm:qdr-gauss-exact $Q_n(H) = I(H)$. So $I(f) - Q_n(f) = \int \omega (f - H)$. By @eq:itp-hermite-error, with $n$ nodes in place of $n + 1$, $f(x) - H(x) = g(x) \ell(x)^{2}$ with $g(x) = f^{(2n)}(\xi_x)/(2n)!$. So $g$ lies between $m = \min f^{(2n)}/(2n)!$ and $M = \max f^{(2n)}/(2n)!$. Since $\omega \ell^{2} \ge 0$, the error lies between $m \int \omega \ell^{2}$ and $M \int \omega \ell^{2}$. By the intermediate value theorem for the continuous $f^{(2n)}$, it equals $f^{(2n)}(\xi)/(2n)! \cdot \int \omega \ell^{2}$ for some $\xi$.
:::

For Gauss-Legendre, $\int_{-1}^{1} \ell^{2} = \frac{2^{2n + 1} (n!)^{4}}{(2n + 1) ((2n)!)^{2}}$ [@davis1984], which is $\frac{2}{3}$ for $n = 1$ and $\frac{8}{45}$ for $n = 2$. So the two-point rule has the error $f^{(4)}(\xi)/135$, smaller than the $f^{(4)}(\xi)/90$ of Simpson's rule, with one value less.

The error formula needs $2n$ derivatives. Positivity gives convergence with none.

::: theorem thm:qdr-gauss-convergence (Convergence of Gauss rules) {lean="none: the proof needs the best uniform approximation by polynomials, which Mathlib does not have"}
Let $[a, b]$ be bounded and $f$ continuous on it. Then
$$ \lvert I(f) - Q_n(f) \rvert \le 2 \Bigl( \int_a^b \omega \Bigr) E_{2n - 1}(f) , $$ {#eq:qdr-gauss-convergence}
where $E_{2n - 1}(f)$ is the error of the best uniform approximation by polynomials of degree at most $2n - 1$. So $Q_n(f) \to I(f)$ as $n \to \infty$.
:::

::: proof
Let $q$ be a best approximation of degree at most $2n - 1$. By @thm:qdr-gauss-exact, $I(f) - Q_n(f) = I(f - q) - Q_n(f - q)$. Here $\lvert I(f - q) \rvert \le \int \omega \cdot E_{2n - 1}(f)$, and $\lvert Q_n(f - q) \rvert \le \sum_j w_j E_{2n - 1}(f) = \int \omega \cdot E_{2n - 1}(f)$, by @prop:qdr-gauss-weights-positive. By the Weierstrass approximation theorem $E_{2n - 1}(f) \to 0$.
:::

With Chapter 4 this gives rates. If $f$ is analytic inside the Bernstein ellipse $E_\rho$ with $\lvert f \rvert \le M$ there, @thm:bap-analytic-decay bounds $E_{2n - 1}(f)$ by $2M \rho^{1 - 2n}/(\rho - 1)$, so the Gauss-Legendre error is at most $8 M \rho^{1 - 2n}/(\rho - 1)$. The exponent $2n$ is the reward for the degree $2n - 1$. For $1/(1 + 16x^{2})$, with poles at $\pm i/4$ and $\rho = 1.28$, the error falls by about $\rho^{2} = 1.64$ per added node.

## Computing the nodes and weights

@fig:qdr-gauss-nodes shows the Gauss-Legendre nodes for $n = 2$ to $10$. They cluster near the ends like the Chebyshev points.

::: figure fig:qdr-gauss-nodes {fig=c1-qdr-gauss-nodes width=0.95}
The nodes of the Gauss-Legendre rules on $[-1, 1]$ for $n = 2$ (top) to $n = 10$ (bottom), with $n = 5$ in accent. The nodes of consecutive rules interlace, and they crowd toward $\pm 1$, where the gap is of the order $n^{-2}$.
:::

For a few hundred nodes, Newton's method on $P_n$ is simple and fast. The Go function starts from the approximation $\cos(\pi(i + \frac{3}{4})/(n + \frac{1}{2}))$ of the $i$-th zero, evaluates $P_n$ by the recurrence @eq:bap-legendre, and gets $P_n'$ from $P_n'(z) = n(z P_n(z) - P_{n - 1}(z))/(z^{2} - 1)$. The weights are $w_i = 2/((1 - x_i^{2}) P_n'(x_i)^{2})$ [@davis1984].

```go file=examples/C1/quad/quad.go region=gauss-legendre
x, w = make([]float64, n), make([]float64, n)
for i := 0; i < (n+1)/2; i++ {
    z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
    var dp float64
    for it := 0; it < 100; it++ {
        p0, p1 := 1.0, z // P_0 and P_1 at z
        for k := 1; k < n; k++ {
            p0, p1 = p1, (float64(2*k+1)*z*p1-float64(k)*p0)/float64(k+1)
        }
        dp = float64(n) * (z*p1 - p0) / (z*z - 1) // P_n'(z) from P_n and P_(n-1)
        dz := p1 / dp
        z -= dz
        if math.Abs(dz) < 1e-16 {
            break
        }
    }
    p0, p1 := 1.0, z // evaluate once more at the final z for the weight
    for k := 1; k < n; k++ {
        p0, p1 = p1, (float64(2*k+1)*z*p1-float64(k)*p0)/float64(k+1)
    }
    dp = float64(n) * (z*p1 - p0) / (z*z - 1)
    x[i], x[n-1-i] = z, -z
    w[i] = 2 / ((1 - z*z) * dp * dp)
    w[n-1-i] = w[i]
}
return x, w
```

The Go test checks the nodes for $n = 5$ against tables to $10^{-15}$. For general weights the three-term recurrence gives a cleaner method.

::: proposition prop:qdr-golub-welsch (Golub-Welsch) {lean="none: Mathlib has no orthogonal polynomials for a general weight and no Gauss rules"}
Let the monic orthogonal polynomials satisfy @eq:bap-three-term with the numbers $\alpha_k$ and $\beta_k > 0$, and let $J_n$ be the symmetric tridiagonal matrix with diagonal $\alpha_0, \dots, \alpha_{n - 1}$ and off-diagonal $\sqrt{\beta_1}, \dots, \sqrt{\beta_{n - 1}}$. Then the nodes of the Gauss rule with $n$ nodes are the eigenvalues of $J_n$. If $v^{(j)}$ is a unit eigenvector for $x_j$, the weight is $w_j = \bigl( \int \omega \bigr) (v^{(j)}_1)^{2}$.
:::

::: proof
We prove the statement on the nodes; @exr:qdr-golub-welsch-weights proves the weights. Let $\pi_k = p_k/\lVert p_k \rVert$ be the orthonormal polynomials. From @eq:bap-three-term and $\lVert p_k \rVert^{2} = \beta_k \lVert p_{k - 1} \rVert^{2}$,
$$ x \pi_k(x) = \sqrt{\beta_{k + 1}} \, \pi_{k + 1}(x) + \alpha_k \pi_k(x) + \sqrt{\beta_k} \, \pi_{k - 1}(x) , $$
with $\pi_{-1} = 0$. For $k = 0, \dots, n - 1$ these equations say $x \pi(x) = J_n \pi(x) + \sqrt{\beta_n} \, \pi_n(x) e_n$, where $\pi(x) = (\pi_0(x), \dots, \pi_{n - 1}(x))^{T}$. At a zero $x_j$ of $\pi_n$ the last term drops, and $J_n \pi(x_j) = x_j \pi(x_j)$. The vector $\pi(x_j)$ is not zero, since its first entry is the constant $\pi_0 \ne 0$. So each of the $n$ distinct nodes is an eigenvalue of the $n \times n$ matrix $J_n$, and these are all its eigenvalues.
:::

For Legendre, $\alpha_k = 0$ and $\beta_k = k^{2}/(4k^{2} - 1)$, so for $n = 2$ the matrix has the entries $0$ and $1/\sqrt{3}$, and its eigenvalues are $\pm 1/\sqrt{3}$. The symmetric tridiagonal eigenvalue problem costs $O(n^{2})$ operations with the methods of Chapter 9, and it works for any weight whose recurrence is known.

A non-example for the convergence theorem: $f(x) = x^{-1/2} \cos x$ on $[0, 1]$ is not continuous at 0, and Gauss-Legendre converges only like $1/n$ (@fig:qdr-singular). The substitution $x = t^{2}$ gives $\int_0^1 2 \cos t^{2} \, dt$, and then 8 nodes give 14 digits.

::: figure fig:qdr-singular {fig=c1-qdr-singular width=0.95}
The error of Gauss-Legendre with $n$ nodes for $\int_0^1 x^{-1/2} \cos x \, dx = 1.8090484758$ (black), which falls like $1/n$, from $0.35$ at $n = 2$ to $6.8 \cdot 10^{-3}$ at $n = 128$. After the substitution $x = t^{2}$ the same integral is $\int_0^1 2 \cos t^{2} \, dt$ (accent), and the error is $4.4 \cdot 10^{-14}$ at $n = 8$.
:::

::: pitfall pit:qdr-gauss-not-nested
The nodes of the Gauss rules with $n$ and $2n$ nodes have no common points except possibly 0. A program that estimates its error by comparing $Q_n$ and $Q_{2n}$ throws away the $n$ values of the first rule. Nested families, such as the Gauss-Kronrod rules of @sec:qdr-adaptive or the Clenshaw-Curtis rules of @sec:qdr-clenshaw-curtis, reuse them.
:::

::: check chk:qdr-gauss
1. Transform the Gauss-Legendre rule from $[-1, 1]$ to $[a, b]$: what are the nodes and the weights?
2. Why must the nodes of a Gauss rule lie inside $(a, b)$, and why does this matter for $f(x) = x^{-1/2} \cos x$?
3. Find the eigenvalues of the Jacobi matrix for Legendre with $n = 3$, using $\beta_1 = \frac{1}{3}$ and $\beta_2 = \frac{4}{15}$.
:::
