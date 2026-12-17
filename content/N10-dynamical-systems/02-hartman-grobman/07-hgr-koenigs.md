---
title: Koenigs linearization in one dimension
---

In one dimension there is no resonance at an attracting fixed point, and the conjugacy to the linear part has a formula. Koenigs found it in 1884 [@koenigs1884]: follow the orbit of $x$ towards the fixed point and rescale it by the powers of the multiplier.

::: theorem thm:hgr-koenigs (Koenigs linearization)
Let $f$ be a $C^2$ map near $0$ in $\mathbb{R}$ with $f(0) = 0$ and $f'(0) = \lambda$, where $0 < |\lambda| < 1$. Then on some interval $[-r, r]$ the limit
$$ \varphi(x) = \lim_{n \to \infty} \frac{f^n(x)}{\lambda^n} $$ {#eq:hgr-koenigs}
exists uniformly, $\varphi$ is a $C^1$ diffeomorphism onto its image with $\varphi(0) = 0$ and $\varphi'(0) = 1$, and
$$ \varphi(f(x)) = \lambda \, \varphi(x) . $$ {#eq:hgr-schroeder}
If $\psi$ is a $C^1$ map near $0$ with $\psi(0) = 0$, $\psi'(0) = 1$ and $\psi \circ f = \lambda \psi$ near $0$, then $\psi = \varphi$ near $0$.
:::

The map $\varphi$ is the **Koenigs linearization** of $f$ at $0$, also called Koenigs' function, and @eq:hgr-schroeder is Schröder's equation.

::: proof
Let $M$ bound $\frac12 |f''|$ near $0$. Taylor's theorem gives $|f(x) - \lambda x| \le M x^2$ and $|f'(x) - \lambda| \le 2M|x|$. Choose $r > 0$ so small that $\kappa = |\lambda| + Mr$ satisfies $\kappa^2 < |\lambda|$. Then $|f(x)| \le (|\lambda| + M|x|)|x| \le \kappa |x|$ for $|x| \le r$, so the points $x_j = f^j(x)$ satisfy $|x_j| \le \kappa^j |x|$.

*Convergence.* Let $\varphi_n(x) = x_n / \lambda^n$. Then
$$ |\varphi_{n+1}(x) - \varphi_n(x)| = \frac{|f(x_n) - \lambda x_n|}{|\lambda|^{n+1}} \le \frac{M \kappa^{2n} x^2}{|\lambda|^{n+1}} = \frac{M x^2}{|\lambda|} \Big( \frac{\kappa^2}{|\lambda|} \Big)^n . $$
The right side is a convergent geometric series, so $\varphi_n$ converges uniformly on $[-r, r]$, and $\varphi(0) = 0$. Since $\varphi_n(f(x)) = x_{n+1}/\lambda^n = \lambda \varphi_{n+1}(x)$, the limit satisfies @eq:hgr-schroeder.

*Derivative.* By the chain rule, $\varphi_n'(x) = \prod_{j=0}^{n-1} f'(x_j)/\lambda = \prod_{j=0}^{n-1} (1 + a_j)$ with $|a_j| \le 2M \kappa^j r / |\lambda|$. The sum of the bounds is finite, so the products converge uniformly to a continuous function, which has no zero if $r$ is so small that every $|a_j| < 1$. By the theorem on uniform limits of derivatives, $\varphi$ is $C^1$ with $\varphi'(x) = \prod_{j \ge 0} f'(x_j)/\lambda$, and $\varphi'(0) = 1$. A $C^1$ function with a derivative of constant sign is a diffeomorphism onto its image.

*Uniqueness.* Let $g = \psi \circ \varphi^{-1}$ near $0$. It is $C^1$ with $g(0) = 0$ and $g'(0) = 1$, and @eq:hgr-schroeder for $\psi$ and $\varphi$ gives $g(\lambda y) = \lambda g(y)$. So $g(y) = g(\lambda^n y)/\lambda^n$ for every $n$, and the right side tends to $g'(0) y = y$.
:::

The formula @eq:hgr-koenigs is an algorithm. The proof bounds its error by a constant times $(\kappa^2/|\lambda|)^n$, which goes to $0$ fast for points near $0$, where $\kappa$ is close to $|\lambda|$.

::: algorithm alg:hgr-koenigs (Koenigs' function)
1. input: a map $f$ with an attracting fixed point at $0$ and multiplier $\lambda$, a point $x$ in its basin, a number $n$ of steps
2. $y \leftarrow x$, $p \leftarrow 1$
3. repeat $n$ times: $y \leftarrow f(y)$, $p \leftarrow \lambda p$
4. return $y / p$
:::

```go file=examples/N10/linearize/linearize.go region=koenigs
y, p := x, 1.0
for k := 0; k < n; k++ {
    y = f(y)
    p *= lambda
}
return y / p
```

## An example

Let $f(x) = x/2 + x^2$, with $\lambda = \frac12$. Its fixed points are $0$, which attracts, and $\frac12$, which repels. A power series $\varphi(x) = x + a x^2 + b x^3 + \cdots$ satisfies @eq:hgr-schroeder when
$$ \frac{x}{2} + \Big( 1 + \frac a4 \Big) x^2 + \Big( a + \frac b8 \Big) x^3 + \cdots = \frac x2 + \frac a2 x^2 + \frac b2 x^3 + \cdots , $$
so $a = 4$ and $b = \frac{32}{3}$. Each coefficient is found from a linear equation whose leading factor is $\lambda^m - \lambda$, with $\lambda^m$ from $\varphi(f(x))$ and $\lambda$ from $\lambda \varphi(x)$. This factor is never $0$, since there is no resonance. With $n = 60$, @alg:hgr-koenigs gives $\varphi(0.1) = 0.154233$, $\varphi(0.2) = 0.526459$ and $\varphi(0.3) = 1.638603$, and the package `linearize` checks @eq:hgr-schroeder to $10^{-12}$.

The function $\varphi$ extends beyond the interval of the theorem. The formula $\varphi(x) = \lambda^{-k} \varphi(f^k(x))$, with $k$ large enough to bring $f^k(x)$ near $0$, defines $\varphi$ on the whole basin of $0$, which is the interval $(-1, \frac12)$. On $(-\frac14, \frac12)$ the map $f$ is increasing, $\varphi$ is a diffeomorphism onto $(\varphi(-\frac14), \infty)$, and $\varphi(-\frac14) = -0.098227$. As $x$ tends to the repelling point $\frac12$, the orbit of $x$ lingers near $\frac12$, and $\varphi(x)$ tends to $\infty$. At the critical point $-\frac14$ the derivative $\varphi'$ vanishes, since $f'(-\frac14) = 0$ is a factor of the product in the proof. @fig:hgr-koenigs draws $\varphi$ and the conjugacy.

::: figure fig:hgr-koenigs {fig=n10-hgr-koenigs panels=2 width=1.0}
Koenigs' function of $f(x) = x/2 + x^2$. (a) The graph of $\varphi$ on the basin $(-1, \frac12)$, cut at the height $4$, with its cubic approximation $x + 4x^2 + \frac{32}{3} x^3$ near $0$ (dashed). Since $f(-\frac12 - x) = f(x)$, the graph is symmetric about the critical point $-\frac14$, and it grows without bound at both ends. (b) The orbit of $f$ from $x_0 = 0.4$ (black) and its image $\varphi(x_n) = \varphi(x_0)/2^n$ (accent) against $n$, on a logarithmic scale. The image lies on a straight line, and the orbit approaches it as $x_n$ tends to $0$.
:::

Koenigs' theorem holds for holomorphic maps of the complex plane with $0 < |\lambda| < 1$ too, with the same proof, and then $\varphi$ is holomorphic. It is the starting point of the local theory of complex dynamics, where the case $|\lambda| = 1$ leads to questions of number theory, about how well $\theta$ in $\lambda = e^{2\pi i \theta}$ is approximated by fractions.

::: check chk:hgr-koenigs
1. Find Koenigs' function of $f(x) = \lambda x / (1 + x)$ for $0 < \lambda < 1$. (Hint: consider $1/f(x)$.)
2. For $f(x) = x/2 + x^2$, compute the coefficient of $x^4$ in $\varphi$.
3. Why does the proof need $\lambda \ne 0$?
:::
