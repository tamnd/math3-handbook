---
title: Wirtinger's inequality
---

A function of mean $0$ must change sign, and a function that changes sign cannot be large unless its derivative is large somewhere. Fourier series make this exact. If $f$ has the coefficients $\hat f(n)$, then $f'$ has the coefficients $in \hat f(n)$, and the factor $n$ has absolute value at least $1$ for every $n \ne 0$.

::: theorem thm:fwrk-wirtinger (Wirtinger's inequality)
Let $f$ be continuous on $\mathbb{T}$ and piecewise $C^1$, with mean $\hat f(0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) \, d\theta = 0$. Then
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} |f(\theta)|^2 \, d\theta \le \frac{1}{2\pi} \int_{-\pi}^{\pi} |f'(\theta)|^2 \, d\theta , $$ {#eq:fwrk-wirtinger}
that is, $\lVert f \rVert_2 \le \lVert f' \rVert_2$. Equality holds exactly when $f(\theta) = a \cos\theta + b \sin\theta$ for some constants $a, b \in \mathbb{C}$.
:::

::: proof
The derivative $f'$ is piecewise continuous, so $f$ and $f'$ lie in $L^2(\mathbb{T})$. By @prop:fser-derivative, $\widehat{f'}(n) = in \hat f(n)$ for every $n$. Parseval's identity (@thm:hilb-parseval, with @thm:hilb-trig-complete) applies to both functions, and $\hat f(0) = 0$, so
$$ \lVert f' \rVert_2^2 - \lVert f \rVert_2^2 = \sum_{n \ne 0} n^2 |\hat f(n)|^2 - \sum_{n \ne 0} |\hat f(n)|^2 = \sum_{|n| \ge 2} (n^2 - 1) |\hat f(n)|^2 . $$ {#eq:fwrk-wirtinger-gap}
Every term on the right is at least $0$, which proves @eq:fwrk-wirtinger. Equality holds exactly when every term is $0$. Since $n^2 - 1 > 0$ for $|n| \ge 2$, this means $\hat f(n) = 0$ for $|n| \ge 2$. Then $f$ and $g = \hat f(1) e^{i\theta} + \hat f(-1) e^{-i\theta}$ are continuous with the same coefficients, so $f = g$ by @thm:fser-uniqueness. With $a = \hat f(1) + \hat f(-1)$ and $b = i(\hat f(1) - \hat f(-1))$ we get $g = a \cos\theta + b \sin\theta$. Conversely, $f = a \cos\theta + b \sin\theta$ has $\hat f(n) = 0$ for $|n| \ne 1$, and the sum @eq:fwrk-wirtinger-gap is $0$.
:::

The inequality @eq:fwrk-wirtinger is **Wirtinger's inequality**. Both hypotheses matter. A nonzero constant has $f' = 0$, and the mean condition excludes it. The identity @eq:fwrk-wirtinger-gap measures how far $f$ is from the case of equality: the gap is a weighted energy of the waves with $|n| \ge 2$. The proof uses only the rule $\widehat{f'}(n) = in \hat f(n)$, and Chapter 3 extends it to every $f$ with a derivative in $L^2(\mathbb{T})$.

For an example, take the triangle wave of Chapter 1 minus its mean, $f(\theta) = |\theta| - \frac{\pi}{2}$ on $[-\pi, \pi]$. It is continuous and piecewise $C^1$, with $f' = -1$ on $(-\pi, 0)$ and $f' = 1$ on $(0, \pi)$. So $\lVert f' \rVert_2 = 1$, and
$$ \lVert f \rVert_2^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} \Big( |\theta| - \frac{\pi}{2} \Big)^2 d\theta = \frac{\pi^2}{12} , $$
so $\lVert f \rVert_2 = \pi/\sqrt{12} = 0.90690$. The coefficients are $\hat f(n) = -\frac{2}{\pi n^2}$ for odd $n$ and $0$ otherwise. The two waves with $n = \pm 1$ carry the part $8/\pi^2 = 0.81057$ of $\lVert f' \rVert_2^2$, and this is why the two norms are close. @fig:fwrk-wirtinger draws $f$ and $f'$.

::: figure fig:fwrk-wirtinger {fig=n8-fwrk-wirtinger width=0.95}
The function $f(\theta) = |\theta| - \frac{\pi}{2}$ on $[-\pi, \pi]$, of mean $0$ (solid), and its derivative $f' = \pm 1$ (dashed). The horizontal lines mark the norms $\lVert f \rVert_2 = 0.90690$ and $\lVert f' \rVert_2 = 1$. The dotted curve is $-\frac{4}{\pi} \cos\theta$, the part of $f$ with $n = \pm 1$, for which equality holds.
:::

## Other periods and an interval

Let $f$ have the period $\ell > 0$ and the mean $0$ over a period, and be continuous and piecewise $C^1$. The function $g(\theta) = f(\ell\theta/2\pi)$ has the period $2\pi$ and $g'(\theta) = \frac{\ell}{2\pi} f'(\ell\theta/2\pi)$. @thm:fwrk-wirtinger for $g$, after the substitution $x = \ell\theta/2\pi$, gives
$$ \int_0^\ell |f(x)|^2 \, dx \le \Big( \frac{\ell}{2\pi} \Big)^2 \int_0^\ell |f'(x)|^2 \, dx . $$ {#eq:fwrk-wirtinger-period}
A function on an interval need not be periodic, but zero values at the ends serve as well as a zero mean.

::: proposition prop:fwrk-wirtinger-interval (Wirtinger's inequality with zero ends)
Let $g$ be continuous on $[0, \pi]$ and piecewise $C^1$, with $g(0) = g(\pi) = 0$. Then
$$ \int_0^\pi |g(x)|^2 \, dx \le \int_0^\pi |g'(x)|^2 \, dx , $$
with equality exactly when $g(x) = c \sin x$ for a constant $c$. On $[0, \ell]$ the constant is $(\ell/\pi)^2$.
:::

::: proof
Extend $g$ to an odd function on $[-\pi, \pi]$ by $f(-x) = -g(x)$, and then with period $2\pi$. Since $g(0) = 0$ the two halves agree at $0$, and since $g(\pi) = 0$ the values at $\pm\pi$ agree. So $f$ is continuous on $\mathbb{T}$ and piecewise $C^1$. It is odd, so its mean is $0$. The integrals of $|f|^2$ and $|f'|^2$ over $[-\pi, \pi]$ are twice those of $|g|^2$ and $|g'|^2$ over $[0, \pi]$, and @thm:fwrk-wirtinger gives the inequality. In the case of equality $f = a \cos x + b \sin x$, and $f(0) = 0$ forces $a = 0$. For $[0, \ell]$, apply the result to $g(\ell x/\pi)$.
:::

The constants $(\ell/2\pi)^2$ and $(\ell/\pi)^2$ differ by the factor $4$. The odd extension doubles the length of the interval, and the extremal function $\sin x$ fills only half a period of $\sin$ on $[0, \pi]$.

## The first eigenvalue

Wirtinger's inequality is a statement about the [[eigenvalue|eigenvalues]] of $-\frac{d^2}{d\theta^2}$. On functions of period $2\pi$ the waves are eigenfunctions, $-e_n'' = n^2 e_n$, so the eigenvalues are $0, 1, 4, 9, \dots$. The eigenvalue $0$ belongs to the constants, and the condition $\hat f(0) = 0$ removes them. For $f$ of class $C^2$, an integration by parts over a period gives $\lVert f' \rVert_2^2 = \langle f, -f'' \rangle$. The inequality then says that the quotient $\langle f, -f'' \rangle / \lVert f \rVert_2^2$ is at least the smallest remaining eigenvalue, $1$. It is the form for functions of Rayleigh's theorem (@thm:rayleigh), and the proof is the same: by @eq:fwrk-wirtinger-gap the quotient is an average of the numbers $n^2$, $n \ne 0$, with the weights $|\hat f(n)|^2$.

On $[0, \pi]$ with zero ends the eigenfunctions are $\sin nx$, $n \ge 1$, with the eigenvalues $n^2$, and the smallest is again $1$. On $[0, \ell]$ the smallest is $(\pi/\ell)^2$, the reciprocal of the constant of @prop:fwrk-wirtinger-interval. Section 4.5 meets the same eigenvalues as the decay rates $e^{-n^2 t}$ of the heat equation.

::: check chk:fwrk-wirtinger
1. Check @eq:fwrk-wirtinger for $f(\theta) = \sin 2\theta$. What is the ratio $\lVert f \rVert_2 / \lVert f' \rVert_2$?
2. Why does $f(\theta) = 1 + \cos\theta$ not contradict @thm:fwrk-wirtinger?
3. Which constant does @eq:fwrk-wirtinger-period give for functions of period $1$?
:::
