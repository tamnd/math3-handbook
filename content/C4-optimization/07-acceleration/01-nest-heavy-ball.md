---
title: The heavy ball
---

[[gradient-descent|Gradient descent]] forgets the past: the step from $x_k$ uses only $\nabla f(x_k)$. On a long valley the iterates swing from wall to wall and advance slowly along the floor. Polyak's idea is to keep part of the previous step [@polyak1964]. The steps across the valley change sign and cancel, and the steps along the floor add up.

## The method

::: definition def:nest-heavy-ball (Heavy ball method)
Let $f$ be differentiable, let $\alpha > 0$ and $0 \le \beta < 1$, and let $x_0$ be a start. The **heavy ball method** sets $x_{-1} = x_0$ and, for $k = 0, 1, 2, \dots$,
$$ x_{k+1} = x_k - \alpha \nabla f(x_k) + \beta (x_k - x_{k-1}) . $$ {#eq:nest-heavy-ball}
The term $\beta (x_k - x_{k-1})$ is the **momentum**, and the number $\beta$ is its coefficient.
:::

::: lean def:nest-heavy-ball
:::

The method is also called the momentum method. For $\beta = 0$ it is gradient descent with the step $\alpha$. The name comes from a ball of unit mass that rolls on the graph of $f$, slowed by a friction with the coefficient $a > 0$:
$$ \ddot x(t) + a \dot x(t) + \nabla f(x(t)) = 0 . $$ {#eq:nest-heavy-ball-ode}
Replace the derivatives by the differences $(x_{k+1} - 2x_k + x_{k-1})/h^2$ and $(x_k - x_{k-1})/h$ with a time step $h$, and solve for $x_{k+1}$. The result is @eq:nest-heavy-ball with $\alpha = h^2$ and $\beta = 1 - ah$. @fig:nest-heavy-ball shows the ball in a valley of one variable.

::: figure fig:nest-heavy-ball {fig=c4-nest-heavy-ball width=1}
The heavy ball on $f(x) = \frac12 x^2$ with $\alpha = 0.1$ and $\beta = 0.7$, from $x_0 = x_{-1} = 2$. (a) The positions $x_0, \dots, x_{10}$ on the graph of $f$: $2$, $1.8$, $1.48$, $1.108$, and so on. The ball passes the bottom between $x_6$ and $x_7$ and climbs to $x_{10} = -0.308$. (b) The heavy ball against gradient descent with the same step, $x_k = 2 \cdot 0.9^k$. The amplitude of the heavy ball shrinks like $0.837^k$.
:::

In @fig:nest-heavy-ball the recurrence is $x_{k+1} = 1.6 x_k - 0.7 x_{k-1}$. Its characteristic polynomial $z^2 - 1.6 z + 0.7$ has two complex roots of modulus $\sqrt{0.7} \approx 0.837$, so $x_k$ is a damped oscillation.

::: algorithm alg:nest-heavy-ball (Heavy ball method) {lean="none: the routine works with floating point numbers, and Mathlib has no specification for its output"}
Input: $f$ and its gradient, a start $x_0$, a step $\alpha > 0$, a momentum $\beta \in [0, 1)$ and a count of steps $n$.
1. set $x = x_0$ and $x_{\text{prev}} = x_0$; record $f(x)$ and $\lVert \nabla f(x) \rVert$
2. for $k = 0, 1, \dots, n - 1$:
3. | set $g = \nabla f(x)$
4. | set $x_{\text{new}} = x - \alpha g + \beta (x - x_{\text{prev}})$, then $x_{\text{prev}} = x$ and $x = x_{\text{new}}$
5. | record $f(x)$ and $\lVert \nabla f(x) \rVert$
6. return $x$ and the record
:::

Each step costs one gradient. The function `HeavyBall` in `examples/C4/accel/` has the loop body

```go file=examples/C4/accel/accel.go region=heavy-ball
for i := range x {
    next := x[i] - alpha*g[i] + beta*(x[i]-prev[i]) // a gradient step plus the momentum β (x_k − x_{k−1})
    prev[i], x[i] = x[i], next
}
```

## The heavy ball on a quadratic

Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$, where $A$ is symmetric with its eigenvalues in $[\mu, L]$, $0 < \mu \le L$. Then $\nabla f(x) = A (x - x^*)$, and the errors $e_k = x_k - x^*$ satisfy $e_{k+1} = \big( (1 + \beta) I - \alpha A \big) e_k - \beta e_{k-1}$. In the pairs $(e_k, e_{k-1})$ this is a recurrence of the first order:
$$ \begin{pmatrix} e_{k+1} \\ e_k \end{pmatrix} = T \begin{pmatrix} e_k \\ e_{k-1} \end{pmatrix} , \qquad T = \begin{pmatrix} (1 + \beta) I - \alpha A & -\beta I \\ I & 0 \end{pmatrix} . $$ {#eq:nest-pair}
So $(e_k, e_{k-1}) = T^k (e_0, e_0)$, and by Gelfand's formula (@thm:man-gelfand) the rate is the [[spectral-radius|spectral radius]] $\rho(T)$.

Let $Q$ be orthogonal with $Q^{\mathsf T} A Q = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Conjugate $T$ by $\operatorname{diag}(Q, Q)$ and put the coordinates $i$ and $n + i$ next to each other. The result is block diagonal, with the $2 \times 2$ blocks
$$ M(\lambda_i) = \begin{pmatrix} 1 + \beta - \alpha \lambda_i & -\beta \\ 1 & 0 \end{pmatrix} , \qquad i = 1, \dots, n . $$ {#eq:nest-block}
So the eigenvalues of $T$ are the roots of the characteristic polynomials
$$ z^2 - (1 + \beta - \alpha \lambda) z + \beta , \qquad \lambda = \lambda_1, \dots, \lambda_n . $$ {#eq:nest-char}
The two roots have the product $\beta$. When $(1 + \beta - \alpha \lambda)^2 \le 4\beta$ they are complex conjugate or equal, and both have the modulus $\sqrt{\beta}$.

::: theorem thm:nest-heavy-ball-quadratic (Rate of the heavy ball on a quadratic) {lean="none: the proof needs the spectral analysis of the iteration matrix, which Mathlib does not have for this method"}
Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ with $A$ symmetric and all its eigenvalues in $[\mu, L]$, where $0 < \mu \le L$, and let $\kappa = L / \mu$. Run the heavy ball method with
$$ \alpha = \frac{4}{(\sqrt{L} + \sqrt{\mu})^2} , \qquad \beta = \Big( \frac{\sqrt{L} - \sqrt{\mu}}{\sqrt{L} + \sqrt{\mu}} \Big)^2 . $$ {#eq:nest-heavy-ball-parameters}
Then every eigenvalue of the matrix $T$ of @eq:nest-pair has the modulus $\sqrt{\beta}$, so
$$ \rho(T) = \sqrt{\beta} = \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} . $$
For every $\varepsilon > 0$ there is a constant $C_\varepsilon$, which depends on $A$ and $\varepsilon$ but not on $x_0$, such that $\lVert x_k - x^* \rVert \le C_\varepsilon (\rho(T) + \varepsilon)^k \lVert x_0 - x^* \rVert$ for all $k$.
:::

::: proof
Write $s = \sqrt{L} + \sqrt{\mu}$ and $d = \sqrt{L} - \sqrt{\mu}$, so $\alpha = 4/s^2$ and $\beta = d^2/s^2$. Since $s^2 + d^2 = 2(L + \mu)$, the middle coefficient of @eq:nest-char is
$$ c(\lambda) = 1 + \beta - \alpha \lambda = \frac{2(L + \mu) - 4\lambda}{s^2} . $$
It is linear in $\lambda$, with $c(\mu) = 2(L - \mu)/s^2 = 2d/s = 2\sqrt{\beta}$ and $c(L) = -2\sqrt{\beta}$. So $c(\lambda)^2 \le 4\beta$ on $[\mu, L]$. If $c(\lambda)^2 = 4\beta$, the root is the double root $\pm\sqrt{\beta}$. Otherwise the roots are $\frac12 \big( c(\lambda) \pm i \sqrt{4\beta - c(\lambda)^2} \big)$, with the squared modulus $\frac14 \big( c(\lambda)^2 + 4\beta - c(\lambda)^2 \big) = \beta$. So $\rho(T) = \sqrt{\beta} = d/s$, and dividing $d$ and $s$ by $\sqrt{\mu}$ gives $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. The bound with $C_\varepsilon$ follows from Gelfand's formula; @exr:nest-heavy-ball-proof gives the details.
:::

In @fig:nest-spectral the momentum moves the eigenvalues off the real axis, where gradient descent with its best step $2/(\mu + L)$ keeps them (@prop:gdes-optimal-step).

::: figure fig:nest-spectral {fig=c4-nest-spectral width=0.7}
The eigenvalues of $T$ for $\mu = 1$ and $L = 100$, with $\alpha = \frac{4}{121}$ and $\beta = \frac{81}{121}$, for $25$ values of $\lambda$ in $[1, 100]$ (filled dots). They run in conjugate pairs from the double eigenvalue $\frac{9}{11}$ at $\lambda = 1$ to $-\frac{9}{11}$ at $\lambda = 100$. The hollow dots are the eigenvalues of gradient descent with the step $\frac{2}{101}$, in $[-\frac{99}{101}, \frac{99}{101}]$. The solid circle has the radius $\frac{9}{11}$, and the unit circle is dashed.
:::

A decimal digit of the error costs $\log 10 / \log \frac{11}{9} \approx 11.5$ steps of the heavy ball, and $\log 10 / \log \frac{101}{99} \approx 115$ steps of gradient descent with its best step. For large $\kappa$ the factors are about $1 - 2/\sqrt{\kappa}$ and $1 - 2/\kappa$: the momentum replaces $\kappa$ by $\sqrt{\kappa}$. On the valley with $\kappa = 100$ from $(1, 1)$, the heavy ball brings $f$ below $10^{-6}$ in $69$ steps, against $653$ for gradient descent with the step $1/L$ (`TestCounts`). As the dimension grows, no other pair $(\alpha, \beta)$ does better for all quadratics with the constants $\mu$ and $L$, by the lower bound @thm:nest-lower-strong of the next section.

## A function on which the heavy ball fails

On a quadratic the matrix $T$ is the same at each step. For other functions it changes, and the eigenvalues of each matrix do not control the product. Lessard, Recht and Packard found an example in one variable [@lessard2016].

::: proposition prop:nest-heavy-ball-fails (The heavy ball can cycle) {lean="none: the claim needs a long analysis of the iterates on a piecewise quadratic function"}
Let $f : \mathbb{R} \to \mathbb{R}$ be
$$ f(x) = \begin{cases} \frac{25}{2} x^2 , & x < 1 , \\ \frac12 x^2 + 24 x - 12 , & 1 \le x < 2 , \\ \frac{25}{2} x^2 - 24 x + 36 , & x \ge 2 . \end{cases} $$ {#eq:nest-lrp}
Then $f$ is strongly convex with $\mu = 1$, L-smooth with $L = 25$, and $x^* = 0$. The parameters @eq:nest-heavy-ball-parameters are $\alpha = \frac19$ and $\beta = \frac49$. With them the heavy ball method has the cycle of period $3$
$$ \frac{792}{1225} \;\to\; -\frac{2208}{1225} \;\to\; \frac{2592}{1225} \;\to\; \frac{792}{1225} \;\to\; \cdots $$
from $x_{-1} = \frac{2592}{1225}$ and $x_0 = \frac{792}{1225}$, so it does not converge from every start. Gradient descent with the step $1/L$ converges from every start.
:::

::: proof
The derivative is $f'(x) = 25x$ for $x < 1$, $x + 24$ on $[1, 2)$, and $25x - 24$ for $x \ge 2$. The pieces agree at $1$ and at $2$, so $f'$ is continuous, with slopes $25$, $1$ and $25$. So $(f'(x) - f'(y))/(x - y) \in [1, 25]$ for $x \ne y$. The upper bound makes $f'$ Lipschitz with the constant $25$. The lower bound makes $f'(x) - x$ nondecreasing, so $f(x) - \frac12 x^2$ is convex. Also $f'(0) = 0$. With $\sqrt{L} = 5$ and $\sqrt{\mu} = 1$ we get $\alpha = \frac{4}{36} = \frac19$ and $\beta = (\frac46)^2 = \frac49$.

Write $a = \frac{792}{1225}$, $b = -\frac{2208}{1225}$ and $c = \frac{2592}{1225} \approx 2.116$. For $x_k < 1$ the step is $x_{k+1} = x_k - \frac{25}{9} x_k + \frac49 (x_k - x_{k-1}) = -\frac{12 x_k + 4 x_{k-1}}{9}$.

1. From $(x_{k-1}, x_k) = (c, a)$: $x_{k+1} = -\frac{12 \cdot 792 + 4 \cdot 2592}{9 \cdot 1225} = -\frac{19872}{9 \cdot 1225} = b$.
2. From $(a, b)$: $x_{k+1} = -\frac{12 \cdot (-2208) + 4 \cdot 792}{9 \cdot 1225} = \frac{23328}{9 \cdot 1225} = c$.
3. From $(b, c)$, with $c \ge 2$: $x_{k+1} = c - \frac{25c - 24}{9} + \frac49 (c - b) = \frac{-12c + 24 - 4b}{9} = \frac{-31104 + 29400 + 8832}{9 \cdot 1225} = \frac{7128}{9 \cdot 1225} = a$.

So the iterates repeat $a, b, c$ for ever. For gradient descent, @thm:gdes-strong-rate gives $f(x_k) - f^* \le (1 - \frac{1}{25})^k (f(x_0) - f^*)$.
:::

From $x_0 = x_{-1} = 3.3$ the iterates approach the same cycle, through about $0.6465$, $-1.8024$ and $2.1159$, while gradient descent with the step $\frac{1}{25}$ converges (`TestHeavyBallCycles`). So the rate of the heavy ball is a fact about quadratics, not a guarantee for the class of strongly convex L-smooth functions. Nesterov's method of @sec:nest-method takes the gradient at the point that the momentum reaches, and with this change the acceleration holds for the whole class.

::: check chk:nest-heavy-ball
Let $f(x) = \frac12 \lambda x^2$ with $\lambda > 0$ in one variable, and run the heavy ball with the step $\alpha$ and the momentum $\beta$. Write the $2 \times 2$ iteration matrix. For $\lambda = 4$, $\alpha = \frac14$ and $\beta = \frac14$, find its eigenvalues and the spectral radius. Compare with gradient descent with the step $\frac14$.
:::
