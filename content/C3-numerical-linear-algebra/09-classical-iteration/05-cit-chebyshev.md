---
title: Chebyshev acceleration
---

In this section $A$ is symmetric and its eigenvalues lie in an interval $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ with $0 < \lambda_{\mathrm{lo}} < \lambda_{\mathrm{hi}}$. We write $\kappa = \lambda_{\mathrm{hi}}/\lambda_{\mathrm{lo}}$.

## Richardson iteration

::: definition def:cit-richardson (Richardson iteration)
**Richardson iteration** with the step $\alpha > 0$ is $x_{k+1} = x_k + \alpha (b - A x_k)$. Its iteration matrix is $I - \alpha A$.
:::

::: lean def:cit-richardson
:::

C1 met this method in @ex:itm-richardson. It is the splitting $M = \alpha^{-1} I$. One step costs one product with $A$.

::: algorithm alg:cit-richardson (One Richardson step)
1. $r \leftarrow b - A x$
2. $x \leftarrow x + \alpha r$
:::

```go file=examples/C3/classical/classical.go region=richardson
r := Residual(A, b, x)
for i := range x {
    x[i] += alpha * r[i]
}
```

::: proposition prop:cit-richardson-optimal (The best step)
The spectral radius of $I - \alpha A$ is $\max(\lvert 1 - \alpha \lambda_{\min} \rvert, \lvert 1 - \alpha \lambda_{\max} \rvert)$. It is least for $\alpha = 2/(\lambda_{\min} + \lambda_{\max})$, and then it is $(\kappa - 1)/(\kappa + 1)$, with $\kappa$ for the interval $[\lambda_{\min}, \lambda_{\max}]$.
:::

::: proof
The eigenvalues $1 - \alpha \lambda$ lie between $1 - \alpha \lambda_{\max}$ and $1 - \alpha \lambda_{\min}$. For $\alpha \le 2/(\lambda_{\min} + \lambda_{\max})$ the larger absolute value is $1 - \alpha \lambda_{\min}$, which decreases with $\alpha$. For larger $\alpha$ it is $\alpha \lambda_{\max} - 1$, which increases. This gives the value of $\alpha$, and $1 - \alpha \lambda_{\min} = (\lambda_{\max} - \lambda_{\min}) / (\lambda_{\max} + \lambda_{\min})$.
:::

::: lean prop:cit-richardson-optimal
:::

@fig:cit-richardson shows three steps $\alpha$ for the $7 \times 7$ grid.

::: figure fig:cit-richardson {fig=c3-cit-richardson width=0.85}
The 49 eigenvalues of $I - \alpha A$ for the 5-point matrix of the $7 \times 7$ grid, whose eigenvalues fill $[0.304, 7.696]$. For $\alpha = 0.15$ the radius is 0.954. The best step $\alpha = 0.25$ centres the set at 0 and gives 0.924. For $\alpha = 0.28$ the radius is 1.155, and the iteration diverges.
:::

For the model problem $\kappa \approx 4/(\pi h)^{2}$, so the best Richardson step is as slow as Jacobi. In fact the two are the same method here, since $D = 4I$.

## Polynomial acceleration

Any method that forms $x_{k+1}$ from $x_0$ and the residuals $r_0, \dots, r_k$ by fixed linear combinations has the error $e_k = x_k - x^{*} = p_k(A) e_0$, with a polynomial $p_k$ of degree at most $k$ and $p_k(0) = 1$. For Richardson $p_k(\lambda) = (1 - \alpha \lambda)^{k}$. Since $A$ is symmetric,
$$ \lVert e_k \rVert_2 \le \max_{\lambda_{\mathrm{lo}} \le \lambda \le \lambda_{\mathrm{hi}}} \lvert p_k(\lambda) \rvert \, \lVert e_0 \rVert_2 . $$
So we want the polynomial with $p(0) = 1$ that is smallest on $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$. The map $y(\lambda) = (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}} - 2\lambda)/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}})$ sends $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ onto $[-1, 1]$ and 0 to $\sigma = (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}})/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}}) > 1$. By the minimal property of the Chebyshev polynomial (@thm:bap-chebyshev-minimal, @exr:cit-chebyshev-optimal), the best choice is
$$ p_k(\lambda) = \frac{T_k(y(\lambda))}{T_k(\sigma)} , \qquad \max_{\lambda_{\mathrm{lo}} \le \lambda \le \lambda_{\mathrm{hi}}} \lvert p_k(\lambda) \rvert = \frac{1}{T_k(\sigma)} . $$ {#eq:cit-chebyshev-p}
@fig:cit-chebyshev compares this polynomial with five Richardson steps.

::: figure fig:cit-chebyshev {fig=c3-cit-chebyshev width=0.8}
Two polynomials of degree 5 with $p(0) = 1$ on the interval $[1, 9]$ (shaded). Five Richardson steps with the best step $1/5$ give $(1 - t/5)^{5}$, which reaches 0.328 in absolute value at $t = 9$. The scaled Chebyshev polynomial $T_5((10 - 2t)/8)/T_5(5/4)$ is at most $1/T_5(5/4) = 1/16.015625 = 0.0624$ on the interval.
:::

## The Chebyshev iteration

The polynomials $p_k$ do not form a product of fixed factors, but they satisfy a three-term recurrence. That gives an iteration with two vectors.

::: definition def:cit-chebyshev-iteration (Chebyshev iteration)
Let $\gamma = 2/(\lambda_{\mathrm{lo}} + \lambda_{\mathrm{hi}})$ and $\sigma = (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}})/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}})$. The **Chebyshev iteration** is $x_1 = x_0 + \gamma r_0$ and
$$ x_{k+1} = \omega_{k+1} \bigl( x_k + \gamma r_k - x_{k-1} \bigr) + x_{k-1} , \qquad k \ge 1 , $$
where $r_k = b - A x_k$, $\omega_2 = 1/\bigl( 1 - 1/(2\sigma^{2}) \bigr)$ and $\omega_{k+1} = 1/\bigl( 1 - \omega_k/(4\sigma^{2}) \bigr)$.
:::

::: lean def:cit-chebyshev-iteration
:::

::: theorem thm:cit-chebyshev-semi (Chebyshev semi-iteration) {lean="none: the bound needs the 2-norm of p_k(A) through an orthonormal eigenbasis of A, and Mathlib has the matrix 2-norm only as a scoped instance without this bound"}
The Chebyshev iteration has $e_k = p_k(A) e_0$ with $p_k$ from @eq:cit-chebyshev-p. So
$$ \lVert e_k \rVert_2 \le \frac{\lVert e_0 \rVert_2}{T_k(\sigma)} \le 2 \Bigl( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \Bigr)^{k} \lVert e_0 \rVert_2 . $$
:::

::: proof
Let $c_k = T_k(\sigma)$, so $c_{k+1} = 2\sigma c_k - c_{k-1}$. Note that $y(\lambda) = \sigma (1 - \gamma \lambda)$. The recurrence $T_{k+1}(y) = 2y T_k(y) - T_{k-1}(y)$ (@def:bap-chebyshev-t), divided by $c_{k+1}$, gives
$$ p_{k+1}(\lambda) = \frac{2\sigma c_k}{c_{k+1}} (1 - \gamma \lambda) p_k(\lambda) - \frac{c_{k-1}}{c_{k+1}} p_{k-1}(\lambda) . $$
Let $\omega_{k+1} = 2\sigma c_k / c_{k+1}$. Then $c_{k-1}/c_{k+1} = \omega_{k+1} - 1$, so
$$ p_{k+1}(\lambda) = \omega_{k+1} \bigl( p_k(\lambda) - \gamma \lambda p_k(\lambda) - p_{k-1}(\lambda) \bigr) + p_{k-1}(\lambda) . $$
Since $r_k = -A e_k$, the errors of @def:cit-chebyshev-iteration satisfy the same recurrence with $A$ in place of $\lambda$. They also start with $p_0 = 1$ and $p_1(\lambda) = 1 - \gamma \lambda = y(\lambda)/\sigma$. The parameters agree: $\omega_2 = 2\sigma^{2}/(2\sigma^{2} - 1)$, and from $c_{k-1}/c_k = \omega_k / (2\sigma)$,
$$ \omega_{k+1} = \frac{2\sigma c_k}{2\sigma c_k - c_{k-1}} = \frac{1}{1 - \omega_k/(4\sigma^{2})} . $$
For the bound, @eq:bap-chebyshev-outside gives $T_k(\sigma) \ge \frac{1}{2} (\sigma + \sqrt{\sigma^{2} - 1})^{k}$, and $\sigma + \sqrt{\sigma^{2} - 1} = (\sqrt{\kappa} + 1)/(\sqrt{\kappa} - 1)$, as in the proof of @thm:itm-cg-chebyshev.
:::

On $[1, 9]$ we have $\sigma = 5/4$, $\kappa = 9$, and the rate $1/(\sigma + \sqrt{\sigma^{2} - 1}) = 1/2$ per step, against $(\kappa - 1)/(\kappa + 1) = 0.8$ for Richardson. The number of steps falls from the order of $\kappa$ to the order of $\sqrt{\kappa}$.

::: algorithm alg:cit-chebyshev (Chebyshev iteration with a preconditioner $M$)
1. $\gamma \leftarrow 2/(\lambda_{\mathrm{lo}} + \lambda_{\mathrm{hi}})$, $\sigma \leftarrow (\lambda_{\mathrm{hi}} + \lambda_{\mathrm{lo}})/(\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}})$, $x_{\mathrm{old}} \leftarrow x$
2. for $k = 1, 2, \dots$
3. | $z \leftarrow M^{-1} (b - A x)$
4. | if $k = 1$, $\omega \leftarrow 1$; if $k = 2$, $\omega \leftarrow 1/(1 - 1/(2\sigma^{2}))$; else $\omega \leftarrow 1/(1 - \omega/(4\sigma^{2}))$
5. | $(x_{\mathrm{old}}, x) \leftarrow (x, \ \omega (x + \gamma z - x_{\mathrm{old}}) + x_{\mathrm{old}})$
:::

```go file=examples/C3/classical/classical.go region=chebyshev
gamma := 2 / (lo + hi)
sigma := (hi + lo) / (hi - lo)
old, x := make([]float64, n), make([]float64, n)
omega := 1.0
for k := 1; k <= maxit; k++ {
    r := Residual(A, b, x)
    if k > 1 {
        hist = append(hist, Norm(r)/nb)
        if hist[len(hist)-1] <= tol {
            return x, k - 1, hist
        }
    }
    z := prec(r)
    switch k {
    case 1:
        omega = 1
    case 2:
        omega = 1 / (1 - 1/(2*sigma*sigma))
    default:
        omega = 1 / (1 - omega/(4*sigma*sigma))
    }
    for i := range x {
        next := omega*(x[i]+gamma*z[i]-old[i]) + old[i]
        old[i], x[i] = x[i], next
    }
}
```

With a preconditioner $M$, the iteration works on $M^{-1} A$, and $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$ must hold the eigenvalues of $M^{-1} A$. For Jacobi, $M = D$ and $M^{-1} A = I - G_J$. When $G_J$ has a real spectrum in $[-\rho_J, \rho_J]$, we take $\lambda_{\mathrm{lo}} = 1 - \rho_J$ and $\lambda_{\mathrm{hi}} = 1 + \rho_J$, so $\gamma = 1$ and $\sigma = 1/\rho_J$.

From $\omega_2$ on, the parameters $\omega_k$ decrease to the fixed point of $\omega = 1/(1 - \omega/(4\sigma^{2}))$, which is $2/(1 + \sqrt{1 - \rho_J^{2}}) = \omega_{\mathrm{opt}}$ of @eq:cit-omega-opt (@exr:cit-chebyshev-omegas). The rate per step is $1/(\sigma + \sqrt{\sigma^{2} - 1}) = \rho_J / (1 + \sqrt{1 - \rho_J^{2}})$, and that equals $\sqrt{\omega_{\mathrm{opt}} - 1}$. This is the Chebyshev rate 0.9063 of the table in @sec:cit-opening. Chebyshev acceleration of Jacobi is slower than SOR by a factor of about 2 in the steps. But it needs no ordering, every step is parallel, and it works for any symmetric splitting with a known interval.

The method needs the end points $\lambda_{\mathrm{lo}}$ and $\lambda_{\mathrm{hi}}$. A poor $\lambda_{\mathrm{hi}}$ can make it diverge, and a poor $\lambda_{\mathrm{lo}}$ makes it slow. The conjugate gradient method of Chapter 12 gets the same rate with no knowledge of the interval, and C1 proved its bound with the same polynomial (@thm:itm-cg-chebyshev).

::: check chk:cit-chebyshev
1. What is the best Richardson step for a symmetric matrix whose eigenvalues fill $[2, 10]$, with 2 and 10 among them, and what is its rate?
2. For the same interval, what are $\sigma$ and the Chebyshev rate per step?
3. Why does the Chebyshev iteration need two earlier vectors and Richardson only one?
:::
