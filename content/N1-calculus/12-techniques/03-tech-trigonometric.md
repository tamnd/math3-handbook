---
title: Trigonometric integrals and substitutions
---

This section uses the sine, the cosine and the number $\pi$ of Chapter 16 throughout. We need four facts from there: $\sin' = \cos$ and $\cos' = -\sin$ (@thm:sin-cos-derivatives), $\sin^2 x + \cos^2 x = 1$ (@prop:sin-sq-add-cos-sq), the addition formulas @eq:elem-addition, and the values $\sin 0 = 0$, $\sin(\pi/2) = 1$, $\cos(\pi/2) = 0$, $\sin \pi = 0$ and $\cos \pi = -1$ (@prop:elem-periodic).

## Powers of the sine and the cosine

The addition formulas with $y = x$ give $\cos 2x = \cos^2 x - \sin^2 x$ and $\sin 2x = 2 \sin x \cos x$. With $\sin^2 x + \cos^2 x = 1$ the first one gives
$$ \sin^2 x = \frac{1 - \cos 2x}{2} , \qquad \cos^2 x = \frac{1 + \cos 2x}{2} . $$ {#eq:tech-half-angle}
These formulas lower an even power. An odd power has a factor left over for a substitution.

::: example ex:tech-sine-powers (Powers of the sine)
1. By @eq:tech-half-angle, $\int_0^\pi \sin^2 x \, dx = \Big[ \frac x2 - \frac{\sin 2x}{4} \Big]_0^\pi = \frac\pi2$. In the same way $\int_0^\pi \cos^2 x \, dx = \frac\pi2$. The two add up to $\int_0^\pi 1 \, dx = \pi$, as they must.
2. For an odd power, write $\sin^3 x = (1 - \cos^2 x) \sin x$. Rule 3 of @sec:tech-table with $g = \cos$ gives the antiderivative $-\cos x + \frac13 \cos^3 x$. So $\int_0^\pi \sin^3 x \, dx = \big( 1 - \tfrac13 \big) - \big( -1 + \tfrac13 \big) = \frac43$.
3. For $\sin^2 x \cos^3 x = \sin^2 x (1 - \sin^2 x) \cos x$, take $g = \sin$: the antiderivative is $\frac13 \sin^3 x - \frac15 \sin^5 x$, and $\int_0^{\pi/2} \sin^2 x \cos^3 x \, dx = \frac13 - \frac15 = \frac{2}{15}$.
:::

The products $\sin(mx) \cos(nx)$, $\sin(mx) \sin(nx)$ and $\cos(mx) \cos(nx)$ turn into sums by the addition formulas. For example $2 \sin(mx) \sin(nx) = \cos((m - n)x) - \cos((m + n)x)$. For integers $m, n \ge 1$ this gives
$$ \int_0^{2\pi} \sin(mx) \sin(nx) \, dx = \begin{cases} 0 & m \ne n , \\ \pi & m = n , \end{cases} $$ {#eq:tech-orthogonality}
because $\int_0^{2\pi} \cos(kx) \, dx = \big[ \sin(kx)/k \big]_0^{2\pi} = 0$ for each integer $k \ne 0$. This fact is the start of Fourier series, which a later volume studies.

## Integration by parts twice

Chapter 11 promised the integral of $e^x \sin x$. Integration by parts with $f = \sin$ and $g' = \exp$ gives an integral with the cosine. A second integration by parts brings back the integral we started with, and we solve for it.

::: example ex:tech-exp-sine (The integral of exp times sine)
Let $I = \int_0^\pi e^x \sin x \, dx$ and $J = \int_0^\pi e^x \cos x \, dx$. By @thm:integration-by-parts with $g = \exp$ (@thm:exp-derivative),
$$ I = \big[ e^x \sin x \big]_0^\pi - \int_0^\pi e^x \cos x \, dx = 0 - J , \qquad J = \big[ e^x \cos x \big]_0^\pi + \int_0^\pi e^x \sin x \, dx = -e^\pi - 1 + I . $$
So $I = -J = e^\pi + 1 - I$, and
$$ \int_0^\pi e^x \sin x \, dx = \frac{e^\pi + 1}{2} \approx 12.0703 . $$
The same steps on $[0, x]$ give the antiderivative $\frac12 e^x (\sin x - \cos x)$. Check it by the product rule: its derivative is $\frac12 e^x (\sin x - \cos x) + \frac12 e^x (\cos x + \sin x) = e^x \sin x$.
:::

## The substitution x = sin θ

The area of a disk of radius 1 is $\pi$. In the language of integrals, the area of a quarter of it is $\int_0^1 \sqrt{1 - x^2} \, dx$, and this should be $\pi/4$. The integrand has no antiderivative in the table. The substitution $x = \sin \theta$ removes the square root, since $1 - \sin^2 \theta = \cos^2 \theta$. @fig:tech-trig-substitution shows the triangle behind it.

::: figure fig:tech-trig-substitution {fig=n1-trig-substitution width=1}
(a) The point $(\cos \theta, \sin \theta)$ on the unit circle, with $\theta = 0.7$. In the right triangle with the hypotenuse 1, the side opposite to $\theta$ is $x = \sin \theta \approx 0.644$, and the other side is $\sqrt{1 - x^2} = \cos \theta \approx 0.765$. (b) The quarter disk as the region under $\sqrt{1 - x^2}$ on $[0, 1]$. Its area is $\int_0^1 \sqrt{1 - x^2} \, dx = \pi/4 \approx 0.785$.
:::

::: example ex:tech-quarter-disk (The area of a quarter disk)
Apply @thm:substitution with $g(\theta) = \sin \theta$ on $[0, \pi/2]$ and $f(x) = \sqrt{1 - x^2}$ on $[0, 1]$. The function $g$ has the continuous derivative $\cos$, it maps $[0, \pi/2]$ into $[0, 1]$, and $g(0) = 0$, $g(\pi/2) = 1$. On $[0, \pi/2]$ the cosine is not negative (@prop:elem-periodic), so $\sqrt{1 - \sin^2 \theta} = \cos \theta$. Thus
$$ \int_0^1 \sqrt{1 - x^2} \, dx = \int_0^{\pi/2} \sqrt{1 - \sin^2 \theta} \, \cos \theta \, d\theta = \int_0^{\pi/2} \cos^2 \theta \, d\theta = \Big[ \frac\theta2 + \frac{\sin 2\theta}{4} \Big]_0^{\pi/2} = \frac\pi4 . $$
With @cor:ftc-linear-substitution, the disk of radius $r$ has the area $4 \int_0^r \sqrt{r^2 - x^2} \, dx = 4 r^2 \int_0^1 \sqrt{1 - u^2} \, du = \pi r^2$. So the number $\pi$ of Chapter 16, defined by the cosine series, is the number of school geometry.
:::

Other square roots call for other substitutions. For $1 + x^2$ take $x = \tan \theta$, since $1 + \tan^2 \theta = 1/\cos^2 \theta$ by @eq:elem-tan-derivative. For $x^2 - 1$ take $x = \cosh t$ with the hyperbolic functions of Chapter 16, since $\cosh^2 t - 1 = \sinh^2 t$ (@prop:elem-hyperbolic).

::: example ex:tech-tan-substitution (The substitution x = tan θ)
Take $g(\theta) = \tan \theta$ on $[0, \pi/4]$, with $g(0) = 0$, $g(\pi/4) = 1$ and $g'(\theta) = 1/\cos^2 \theta$. For $f(x) = 1/(1 + x^2)^2$ we get $f(\tan \theta) \, g'(\theta) = \cos^4 \theta / \cos^2 \theta = \cos^2 \theta$. So
$$ \int_0^1 \frac{dx}{(1 + x^2)^2} = \int_0^{\pi/4} \cos^2 \theta \, d\theta = \Big[ \frac\theta2 + \frac{\sin 2\theta}{4} \Big]_0^{\pi/4} = \frac\pi8 + \frac14 \approx 0.6427 . $$
@exr:tech-quadratic-recursion finds the same value by integration by parts.
:::

::: pitfall pit:tech-square-root-sign
The equality $\sqrt{\cos^2 \theta} = \cos \theta$ holds only where $\cos \theta \ge 0$. In general $\sqrt{\cos^2 \theta} = \lvert \cos \theta \rvert$. With $x = \sin \theta$ on $[0, \pi]$, the function $\sqrt{1 - \sin^2 \theta} \cos \theta$ equals $\cos^2 \theta$ on $[0, \pi/2]$ and $-\cos^2 \theta$ on $[\pi/2, \pi]$. Its integral over $[0, \pi]$ is 0, and this agrees with $\int_{\sin 0}^{\sin \pi} \sqrt{1 - x^2} \, dx = \int_0^0 = 0$. If you write $\cos^2 \theta$ on the whole interval, you get $\pi/2$, which is wrong.
:::

::: check chk:tech-trigonometric
1. Compute $\int_0^{\pi/2} \cos^2 x \, dx$ and $\int_0^{\pi/2} \sin x \cos x \, dx$.
2. Compute $\int_0^{\pi} \sin(2x) \sin(3x) \, dx$.
3. Use $x = \sin \theta$ to compute $\int_0^{1/2} \frac{dx}{\sqrt{1 - x^2}}$, and compare with the row of $\arcsin$ in the table.
:::
