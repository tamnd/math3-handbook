---
title: The complex exponential
---

N1 defined the [[exponential-function]] on the real line by its series (@def:exp). The series has infinite radius, so it converges for each complex number too.

::: definition def:cps-exp (The complex exponential)
The **complex exponential function** is the function $\exp \colon \mathbb{C} \to \mathbb{C}$ with
$$ \exp z = e^z = \sum_{n=0}^{\infty} \frac{z^n}{n!} = 1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \cdots . $$ {#eq:cps-exp-series}
:::

::: lean def:cps-exp
:::

On the real line the complex exponential agrees with the real one. By @thm:cps-holomorphic it is holomorphic on $\mathbb{C}$, and its derived series is the series itself:
$$ \frac{d}{dz} e^z = \sum_{n=1}^{\infty} \frac{n z^{n-1}}{n!} = \sum_{m=0}^{\infty} \frac{z^m}{m!} = e^z . $$
The coefficients are real, so the conjugate of a partial sum at $z$ is the partial sum at $\bar z$, and $\overline{e^z} = e^{\bar z}$.

## The addition rule

::: theorem thm:cps-exp-add (Addition rule)
For all complex $z$ and $w$, $e^{z + w} = e^z e^w$. In particular $e^z \ne 0$, and $e^{-z} = 1/e^z$.
:::

::: proof
Both series converge absolutely, so their Cauchy product converges to $e^z e^w$ (@thm:cauchy-product). Its term of degree $n$ is, by the binomial formula,
$$ \sum_{k=0}^{n} \frac{z^k}{k!} \cdot \frac{w^{n-k}}{(n - k)!} = \frac{1}{n!} \sum_{k=0}^{n} \binom{n}{k} z^k w^{n-k} = \frac{(z + w)^n}{n!} . $$
So the Cauchy product is the series of $e^{z+w}$. For $w = -z$ we get $e^z e^{-z} = e^0 = 1$, so $e^z \ne 0$ and $e^{-z} = 1/e^z$.
:::

::: lean thm:cps-exp-add
:::

@exr:cps-exp-unique gives a second proof with derivatives.

## Euler's formula

The exponential of an imaginary number joins the series of the [[sine]] and the [[cosine]] (@def:sin, @def:cos).

::: proposition prop:cps-euler-formula (Euler's formula)
For real $y$, $e^{iy} = \cos y + i \sin y$. For $z = x + iy$ with real $x$ and $y$,
$$ e^{x + iy} = e^x (\cos y + i \sin y) . $$ {#eq:cps-euler}
So $|e^z| = e^{\operatorname{Re} z}$, and $\operatorname{Im} z$ is an argument of $e^z$.
:::

::: proof
The powers of $i$ are $i^{2k} = (-1)^k$ and $i^{2k+1} = (-1)^k i$. The series of $e^{iy}$ converges absolutely, so we may split it into the terms of even and of odd degree (@prop:ser-rearrange-absolute):
$$ e^{iy} = \sum_{k=0}^{\infty} \frac{(-1)^k y^{2k}}{(2k)!} + i \sum_{k=0}^{\infty} \frac{(-1)^k y^{2k+1}}{(2k + 1)!} = \cos y + i \sin y . $$
Then @eq:cps-euler follows from @thm:cps-exp-add. Since $\cos^2 y + \sin^2 y = 1$ (@prop:sin-sq-add-cos-sq), we get $|e^{iy}| = 1$ and $|e^{x+iy}| = e^x$.
:::

::: lean prop:cps-euler-formula
:::

So each $w \ne 0$ is $w = |w| e^{i\theta}$ for an argument $\theta$ of $w$, and $e^{i\pi} = -1$.

@fig:cps-exp-grid shows what $e^z$ does to lines. A horizontal line $y = b$ goes to the ray from $0$ at the angle $b$. A vertical line $x = a$ goes to the circle of radius $e^a$.

::: figure fig:cps-exp-grid {fig=n5-cps-exp-grid width=0.75}
(a) A grid of the plane: the lines $y = k\pi/4$ for $k = -3, \dots, 4$ and the lines $x = -1, -1/2, 0, 1/2, 1$. (b) Their images under $e^z$. The horizontal lines go to rays at the angles $k\pi/4$, and the vertical lines go to circles of radii $e^{-1} = 0.368$, $0.607$, $1$, $1.649$ and $e = 2.718$. The lines and their images meet at right angles.
:::

## The period $2\pi i$

::: theorem thm:cps-exp-periodic (The periods of the exponential)
For all $z$, $e^{z + 2\pi i} = e^z$. Moreover $e^z = 1$ exactly when $z = 2\pi i k$ for an integer $k$. So $e^z = e^w$ exactly when $z - w \in 2\pi i \mathbb{Z}$.
:::

::: proof
By @eq:cps-euler, $e^{2\pi i} = \cos 2\pi + i \sin 2\pi = 1$, and the addition rule gives $e^{z + 2\pi i} = e^z$. Let $e^{x + iy} = 1$. Then $e^x = 1$, so $x = 0$, and $\cos y = 1$, $\sin y = 0$. The zeros of the sine are the numbers $k\pi$ (@prop:elem-periodic), and $\cos k\pi = (-1)^k$, so $y = k\pi$ with $k$ even. The last claim follows, since $e^z = e^w$ means $e^{z - w} = 1$.
:::

::: lean thm:cps-exp-periodic
:::

::: proposition prop:cps-exp-strip (The fundamental strip)
Let $S = \{ z : -\pi < \operatorname{Im} z \le \pi \}$. The exponential maps $S$ one to one onto $\mathbb{C} \setminus \{0\}$. It maps the open strip $-\pi < \operatorname{Im} z < \pi$ onto the plane without the ray $(-\infty, 0]$.
:::

::: proof
The value $0$ is never taken, by @thm:cps-exp-add. Let $w \ne 0$, and let $\theta \in (-\pi, \pi]$ be the [[principal-value-argument]] of $w$ (@def:hol-argument). Then $z = \ln |w| + i\theta$ lies in $S$, and $e^z = |w| e^{i\theta} = w$. If $z, z' \in S$ have $e^z = e^{z'}$, then $z - z' = 2\pi i k$ by @thm:cps-exp-periodic. The imaginary parts of $z$ and $z'$ differ by less than $2\pi$, so $k = 0$. The image of the line $\operatorname{Im} z = \pi$ is the open ray $(-\infty, 0)$, which gives the second claim.
:::

::: lean prop:cps-exp-strip
:::

@fig:cps-exp-strip shows the strip and its image. A rectangle $a < \operatorname{Re} z < b$ in the strip goes to the ring $e^a < |w| < e^b$.

::: figure fig:cps-exp-strip {fig=n5-cps-exp-strip width=0.75}
(a) The strip $-\pi < \operatorname{Im} z \le \pi$, with the rectangle $-1 < \operatorname{Re} z < 1$ in it. (b) The exponential maps the strip one to one onto the plane without $0$, and the rectangle onto the ring $0.368 < |w| < 2.718$. The real axis goes to the positive real axis, and the top edge $\operatorname{Im} z = \pi$ goes to the negative real axis.
:::

## Computing the exponential

The series @eq:cps-exp-series converges for all $z$, but it is a bad way to compute $e^z$ when $|z|$ is large. For $z = 100i$ the largest terms have modulus about $10^{42}$, while the sum has modulus $1$. The addition rule gives a better way: $e^z = (e^{z/2^k})^{2^k}$.

::: algorithm alg:cps-exp (The exponential by halving and squaring)
1. given $z$
2. set $u = z$ and $k = 0$; while $|u| > 1/2$, set $u = u/2$ and $k = k + 1$
3. sum the series of $e^u$ until the bound $2|u|^{n+1}/(n + 1)!$ on the tail is less than the unit roundoff
4. set $w$ to this sum, and square $w$ $k$ times
5. return $w$, and the bound $(1 + \delta)^{2^k} - 1$ on its relative error, where $\delta$ bounds the relative error of the sum
:::

For $|u| \le 1/2$ the tail is below the unit roundoff $2^{-53}$ after at most $17$ terms. Each squaring doubles the relative error, so the error grows by about $2^k < 4|z|$. @exr:cps-exp-compute shows that no method does much better.

For $z = 100i$ the program halves $8$ times and sums $14$ terms, with a relative error of $1.1 \times 10^{-14}$. The plain series gives $1.2 \times 10^{26}$ for the same number.

::: check chk:cps-exponential
1. Write $e^{2 + i\pi/3}$ in the form $a + bi$.
2. Find all $z$ with $e^z = -2$.
3. Show that $|e^{iz}| = e^{-\operatorname{Im} z}$, and deduce that $e^{iz}$ is bounded on the upper half plane.
:::
