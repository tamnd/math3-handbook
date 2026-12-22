---
title: Finite differences
---

A program that minimizes a function, or solves $f(x) = 0$ by Newton's method, often needs $f'(x)$ when only a routine for $f$ is at hand. The definition $f'(x) = \lim_{h \to 0} (f(x + h) - f(x))/h$ suggests taking a small $h$. For $f = \exp$ at $x = 1$ and $h = 10^{-4}$ the quotient is $2.7184177$, against $e = 2.7182818$: four correct digits.

## Formulas from Taylor's theorem

::: definition def:qdr-finite-difference (Finite difference formula)
Let $k \ge 1$, let $j_0 < j_1 < \dots < j_r$ be integers and let $c_0, \dots, c_r$ be real numbers. The **finite difference formula** with the stencil $j_0, \dots, j_r$ and the coefficients $c_i$ approximates the derivative $f^{(k)}(x)$ by
$$ D_h f(x) = \frac{1}{h^{k}} \sum_{i = 0}^{r} c_i \, f(x + j_i h) . $$
It has the order $p$ if $D_h f(x) - f^{(k)}(x) = O(h^{p})$ as $h \to 0$ for every $f$ with enough continuous derivatives.
:::

::: lean def:qdr-finite-difference
:::

The three basic examples, for the first and second derivative, are
$$ \frac{f(x + h) - f(x)}{h} , \qquad \frac{f(x + h) - f(x - h)}{2h} , \qquad \frac{f(x + h) - 2 f(x) + f(x - h)}{h^{2}} , $$ {#eq:qdr-basic-differences}
the forward, the central and the second central difference. The coefficients of any formula come from Taylor's theorem. Expand $f(x + jh) = \sum_{m} f^{(m)}(x) (jh)^{m}/m!$ and ask that the combination $\sum_i c_i f(x + j_i h)$ has the coefficient $h^{k}$ in front of $f^{(k)}(x)$ and 0 in front of the other low derivatives:
$$ \sum_{i = 0}^{r} c_i \, j_i^{m} = k! \, \delta_{mk} , \qquad m = 0, 1, \dots, r . $$ {#eq:qdr-difference-moments}
This is a Vandermonde system (@def:itp-vandermonde) with distinct nodes $j_i$, so it has exactly one solution. For the stencil $-1, 0, 1$ and $k = 1$ the equations are $c_0 + c_1 + c_2 = 0$, $-c_0 + c_2 = 1$ and $c_0 + c_2 = 0$, so $c = (-\frac{1}{2}, 0, \frac{1}{2})$: the central difference.

::: proposition prop:qdr-central-error (Truncation error of the differences)
Let $f$ be real on an interval that holds $[x - h, x + h]$.

1. If $f \in C^{2}$, then $\dfrac{f(x + h) - f(x)}{h} - f'(x) = \dfrac{h}{2} f''(\xi)$ for some $\xi \in (x, x + h)$.
2. If $f \in C^{3}$, then $\dfrac{f(x + h) - f(x - h)}{2h} - f'(x) = \dfrac{h^{2}}{6} f'''(\xi)$ for some $\xi \in (x - h, x + h)$.
3. If $f \in C^{4}$, then $\dfrac{f(x + h) - 2f(x) + f(x - h)}{h^{2}} - f''(x) = \dfrac{h^{2}}{12} f^{(4)}(\xi)$ for some $\xi \in (x - h, x + h)$.
:::

::: proof
1. By @thm:taylor-lagrange, $f(x + h) = f(x) + h f'(x) + \frac{h^{2}}{2} f''(\xi)$. Subtract $f(x)$ and divide by $h$.
2. By @thm:taylor-lagrange, $f(x \pm h) = f(x) \pm h f'(x) + \frac{h^{2}}{2} f''(x) \pm \frac{h^{3}}{6} f'''(\xi_\pm)$ with $\xi_+ \in (x, x + h)$ and $\xi_- \in (x - h, x)$. The difference of the two lines, divided by $2h$, is $f'(x) + \frac{h^{2}}{6} \cdot \frac{1}{2} (f'''(\xi_+) + f'''(\xi_-))$. The mean of two values of the continuous $f'''$ is a value $f'''(\xi)$ between them, by the intermediate value theorem.
3. The same argument with one more term: the sum of the two expansions to the order 4 cancels the odd terms and leaves $2 f(x) + h^{2} f''(x) + \frac{h^{4}}{24} (f^{(4)}(\xi_+) + f^{(4)}(\xi_-))$.
:::

::: lean prop:qdr-central-error
:::

So the forward difference has the order 1 and the two central differences have the order 2. The central difference costs the same two values of $f$ as the forward difference, and gains one order by symmetry.

```go file=examples/C1/quad/quad.go region=central
return (f(x+h) - f(x-h)) / (2 * h)
```

Richardson extrapolation (@eq:num-richardson) applies here as it did to the trapezoidal rule in N1. The error of the central difference is $c_2 h^{2} + c_4 h^{4} + \dots$ with only even powers, so $(4 D_{h/2} - D_h)/3$ has the order 4. In stencil form it is $(f(x - 2h) - 8 f(x - h) + 8 f(x + h) - f(x + 2h))/(12 h)$, which also comes out of @eq:qdr-difference-moments.

## Rounding error and the best step

The table of errors for $e^{x}$ at $x = 1$ shows the trouble of @fig:qdr-opening:

| $h$ | $10^{-2}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-10}$ | $10^{-12}$ |
| --- | --- | --- | --- | --- | --- | --- |
| forward | $1.4 \cdot 10^{-2}$ | $1.4 \cdot 10^{-4}$ | $1.4 \cdot 10^{-6}$ | $6.6 \cdot 10^{-9}$ | $1.5 \cdot 10^{-6}$ | $4.3 \cdot 10^{-4}$ |
| central | $4.5 \cdot 10^{-5}$ | $4.5 \cdot 10^{-9}$ | $1.6 \cdot 10^{-10}$ | $6.6 \cdot 10^{-9}$ | $6.7 \cdot 10^{-7}$ | $2.1 \cdot 10^{-4}$ |

The computed values $\hat{f}(x \pm h)$ carry relative errors of the size of $u$, and the numerator subtracts two nearly equal numbers. This is the cancellation of @def:flp-cancellation: the absolute error of the numerator stays near $u \lvert f \rvert$ while the numerator itself shrinks like $h$.

::: proposition prop:qdr-best-step (The best step)
Let $\lvert f \rvert \le M_0$ and $\lvert f''' \rvert \le M_3$ near $x$, let $x \pm h$ be floating point numbers, and let the computed values satisfy $\hat{f}(x \pm h) = f(x \pm h)(1 + \delta_\pm)$ with $\lvert \delta_\pm \rvert \le \varepsilon$. If the subtraction and the division are done exactly, the computed central difference $\hat{D}$ satisfies
$$ \lvert \hat{D} - f'(x) \rvert \le \frac{M_3 h^{2}}{6} + \frac{\varepsilon M_0}{h} . $$ {#eq:qdr-best-step}
The bound is smallest for $h_* = (3 \varepsilon M_0/M_3)^{1/3}$, where it equals $\frac{3}{2} \varepsilon M_0/h_*$, which is of the order $\varepsilon^{2/3}$.
:::

::: proof
$\hat{D} - D_h = (f(x + h) \delta_+ - f(x - h) \delta_-)/(2h)$, whose size is at most $2 \varepsilon M_0/(2h)$. Add the truncation error of @prop:qdr-central-error. The derivative of $g(h) = M_3 h^{2}/6 + \varepsilon M_0/h$ is $M_3 h/3 - \varepsilon M_0/h^{2}$, which vanishes at $h_*$. There $M_3 h_*^{2}/6 = \frac{1}{2} \varepsilon M_0/h_*$, so $g(h_*) = \frac{3}{2} \varepsilon M_0/h_*$.
:::

::: lean prop:qdr-best-step
:::

For $e^{x}$ at $1$ with $\varepsilon = u = 1.1 \cdot 10^{-16}$ and $M_0 = M_3 = e$, the best step is $h_* = (3u)^{1/3} = 6.9 \cdot 10^{-6}$ and the bound is $6.6 \cdot 10^{-11}$. The measured errors at $h = 10^{-5}$ and $10^{-6}$ are $5.9 \cdot 10^{-11}$ and $1.6 \cdot 10^{-10}$. The same argument for the forward difference gives the bound $M_2 h/2 + 2\varepsilon M_0/h$, with the best step $2 (\varepsilon M_0/M_2)^{1/2}$ and an error of the order $\sqrt{\varepsilon}$. In double precision the rules are: about 8 digits with the forward difference and $h \approx \sqrt{u}$, and about 10 digits with the central difference and $h \approx u^{1/3}$. A formula of order $p$ gives about $u^{p/(p + 1)}$ with $h \approx u^{1/(p + 1)}$, so higher order helps, but full accuracy is out of reach.

A non-example: when $f$ is measured data with relative noise $\varepsilon = 10^{-3}$, the best step for the central difference gives only about $\varepsilon^{2/3} = 10^{-2}$, two digits. Differentiation amplifies noise, and no choice of formula cures this.

## The complex step

If the routine for $f$ also accepts complex arguments, the subtraction can be avoided.

::: definition def:qdr-complex-step (Complex step derivative)
Let $f$ be analytic in a disc around the real point $x$ and real on the real axis. For a real $h > 0$, the **complex step derivative** is
$$ D^{\mathrm{cs}}_h f(x) = \frac{\operatorname{Im} f(x + ih)}{h} . $$
:::

::: lean def:qdr-complex-step
:::

The Taylor series at $x$ has real coefficients, so
$$ f(x + ih) = f(x) - \frac{h^{2}}{2} f''(x) + \dots + i \Bigl( h f'(x) - \frac{h^{3}}{6} f'''(x) + \dots \Bigr) , $$
and $D^{\mathrm{cs}}_h f(x) = f'(x) - \frac{h^{2}}{6} f'''(x) + O(h^{4})$. The truncation error is that of the central difference, but no two values are subtracted: the imaginary part is computed directly, with a small relative error. So $h$ can be taken as small as we like. For $e^{x}$ the complex step is $e \sin h/h$, and in @fig:qdr-opening its error falls like $h^{2}$ to $4.4 \cdot 10^{-15}$ at $h = 10^{-7}$ and is 0 or one rounding unit for all smaller $h$. @exr:qdr-complex-step-error makes the argument exact.

```go file=examples/C1/quad/quad.go region=complex-step
return imag(f(complex(x, h))) / h
```

For $f(z) = z^{2}$ at $x = 3$, $\operatorname{Im}(3 + ih)^{2}/h = 6h/h = 6$ for every $h$: the formula is exact for quadratics.

::: pitfall pit:qdr-complex-step-code
The complex step needs the program for $f$ to compute an analytic function of $z$. A program that uses $\lvert z \rvert$, $\bar{z}$, or a comparison such as `if x > 0` on the complex argument breaks this. For example $f(z) = z \bar{z}$ equals $x^{2}$ on the real axis, but the complex step returns $0$ instead of $2x$. Use $z^{2}$ in its place.
:::

::: check chk:qdr-differences
1. Use @prop:qdr-central-error to predict the error of the forward difference for $e^{x}$ at $1$ with $h = 10^{-3}$.
2. Why is the central difference for $e^{x}$ at $1$ worse with $h = 10^{-12}$ than with $h = 10^{-4}$?
3. Compute the complex step for $f(z) = z^{3}$ at $x = 1$ with $h = 0.1$, and compare it with $f'(1) = 3$.
:::
