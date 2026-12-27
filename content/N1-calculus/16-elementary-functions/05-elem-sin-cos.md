---
title: Sine and cosine
---

At school $\sin x$ is a ratio of two sides of a right triangle with an angle $x$, and the angle is measured by the length of an arc of the unit circle. Each step uses geometry that this book has not built: the length of a curve needs integrals of Chapter 10 applied to curves, which waits for N2. So we define sine and cosine as we defined $\exp$, by series, prove their rules from the series, and meet the circle at the end, in Section 6.

::: definition def:sin (Sine)
The **sine** is the function $\sin : \mathbb{R} \to \mathbb{R}$ with
$$ \sin x = \sum_{k=0}^\infty \frac{(-1)^k x^{2k+1}}{(2k + 1)!} = x - \frac{x^3}{6} + \frac{x^5}{120} - \frac{x^7}{5040} + \cdots . $$ {#eq:elem-sin-series}
:::

::: lean def:sin
:::

::: definition def:cos (Cosine)
The **cosine** is the function $\cos : \mathbb{R} \to \mathbb{R}$ with
$$ \cos x = \sum_{k=0}^\infty \frac{(-1)^k x^{2k}}{(2k)!} = 1 - \frac{x^2}{2} + \frac{x^4}{24} - \frac{x^6}{720} + \cdots . $$ {#eq:elem-cos-series}
:::

::: lean def:cos
:::

Both series converge absolutely for every $x$: their terms are, up to sign, terms of the series of $\exp |x|$, so @thm:comparison-test applies. The sine has only odd powers, so $\sin(-x) = -\sin x$; the cosine has only even powers, so $\cos(-x) = \cos x$. At 0, $\sin 0 = 0$ and $\cos 0 = 1$. The series of $\exp$ splits into its even and its odd terms, and with alternating signs these become the series of $\cos$ and $\sin$. With complex numbers, which this volume does not use, this becomes Euler's formula $e^{ix} = \cos x + i \sin x$; the notes of the chapter say more.

## The derivatives

::: theorem thm:sin-cos-derivatives (Derivatives of sine and cosine)
$\sin$ and $\cos$ are differentiable on $\mathbb{R}$, with
$$ \sin' = \cos , \qquad \cos' = -\sin . $$
:::

::: proof
Both are power series with infinite radius of convergence. By @thm:power-series-differentiable we may differentiate them term by term. The derivative of the term $(-1)^k x^{2k+1}/(2k + 1)!$ is $(-1)^k x^{2k}/(2k)!$, the term of the cosine series. The derivative of $(-1)^k x^{2k}/(2k)!$ is 0 for $k = 0$, and for $k \ge 1$ it is
$$ \frac{(-1)^k x^{2k-1}}{(2k - 1)!} = -\frac{(-1)^{k-1} x^{2(k-1)+1}}{(2(k - 1) + 1)!} , $$
which is minus the term of index $k - 1$ of the sine series.
:::

::: lean thm:sin-cos-derivatives
:::

So $\sin'' = -\sin$ and $\cos'' = -\cos$. Both functions solve the equation $y'' + y = 0$. Chapter 17 proves that every solution of this equation is $a \cos + b \sin$, and that $\sin$ and $\cos$ are the solutions with the starting values $y(0) = 0, y'(0) = 1$ and $y(0) = 1, y'(0) = 0$.

The method of the next proof is worth learning. To show that two expressions are equal, show that their difference has derivative 0 and is 0 at one point.

::: proposition prop:sin-sq-add-cos-sq (Pythagoras for sine and cosine)
For every real $x$, $\sin^2 x + \cos^2 x = 1$. In particular $|\sin x| \le 1$ and $|\cos x| \le 1$.
:::

::: proof
Let $f = \sin^2 + \cos^2$. By @thm:sin-cos-derivatives and the product rule, $f' = 2 \sin \cos + 2 \cos \cdot (-\sin) = 0$. By @prop:zero-derivative-constant, $f$ is constant, and $f(0) = 0 + 1 = 1$.
:::

::: lean prop:sin-sq-add-cos-sq
:::

The bound $|\sin x| \le 1$ is far from clear in the series. For $x = 10$ the terms grow to $10^9/9! = 2756$ before they fall, and they cancel to $\sin 10 = -0.544$.

## The addition formulas

::: proposition prop:elem-addition (Addition formulas)
For all real $x$ and $y$,
$$ \sin(x + y) = \sin x \cos y + \cos x \sin y , \qquad \cos(x + y) = \cos x \cos y - \sin x \sin y . $$ {#eq:elem-addition}
:::

::: proof
Fix $y$ and put
$$ f(x) = \sin(x + y) - \sin x \cos y - \cos x \sin y , \qquad g(x) = \cos(x + y) - \cos x \cos y + \sin x \sin y . $$
By @thm:sin-cos-derivatives and the chain rule, $f' = g$ and $g' = -f$. So $(f^2 + g^2)' = 2 f g - 2 g f = 0$, and $f^2 + g^2$ is constant. At $x = 0$, $f(0) = \sin y - \sin y = 0$ and $g(0) = \cos y - \cos y = 0$. So $f^2 + g^2 = 0$ everywhere, and $f = g = 0$.
:::

::: lean prop:elem-addition
:::

With $y = x$ we get the double angle formulas $\sin 2x = 2 \sin x \cos x$ and $\cos 2x = \cos^2 x - \sin^2 x = 1 - 2 \sin^2 x$. With $-y$ in place of $y$ we get $\cos(x - y) = \cos x \cos y + \sin x \sin y$. @exr:elem-addition-series asks for a second proof of @eq:elem-addition straight from the series, with the Cauchy product, as for $\exp$.

## Computing with the series

For $|x| \le 2$ the terms of both series fall in absolute value from the second term on, because the ratio of two terms is at most $x^2/6 \le \tfrac23$. So @thm:alternating-series-test puts the value between any two consecutive partial sums. For example, for $0 \le x \le 2$,
$$ 1 - \frac{x^2}{2} \le \cos x \le 1 - \frac{x^2}{2} + \frac{x^4}{24} , \qquad x - \frac{x^3}{6} \le \sin x \le x . $$ {#eq:elem-sin-cos-bounds}
These bounds are the tools of the next section. At $x = 1$ they give $0.5 \le \cos 1 \le 0.5417$; the true value is $\cos 1 = 0.540302$. More terms give more digits: the partial sums of $\cos 1$ up to $x^6$ and up to $x^8$ are $0.5402778$ and $0.5403026$.

::: check chk:elem-sin-cos
1. Find the derivative of $\sin^2 x$ and of $\cos(x^2)$.
2. Use @eq:elem-sin-cos-bounds to bound $\sin \tfrac12$ above and below.
3. Prove $\cos 2x = 2 \cos^2 x - 1$ from @eq:elem-addition and @prop:sin-sq-add-cos-sq.
:::
