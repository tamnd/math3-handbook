---
title: A harmonic function from its edge
---

Let $\Omega$ be the inside of the ellipse $\Gamma$ with the points $\gamma(t) = (2 \cos t, \sin t)$. On $\Gamma$ a function $f$ is given, for example
$$ f(x) = e^{x_1} \cos x_2 , \qquad x = (x_1, x_2) \in \Gamma . $$
We look for the function $u$ that is continuous on $\Omega \cup \Gamma$, harmonic in $\Omega$ and equal to $f$ on $\Gamma$. In this example we know the answer: $e^{x_1} \cos x_2$ is the real part of $e^{x_1 + i x_2}$, so it is harmonic in the whole plane, and it is $u$. We act as if we did not know this, and we use the formula only to measure errors.

**The idea.** For a fixed point $y$ the function $\log |x - y|$ is harmonic in $x \neq y$. So is its derivative in $y$ in any fixed direction. Let $n(y)$ be the unit normal of $\Gamma$ at $y$ that points out of $\Omega$. Then
$$ \frac{(x - y) \cdot n(y)}{2 \pi |x - y|^2} , \qquad x \neq y , $$ {#eq:layr-opening-kernel}
is harmonic in $x$, and so is each sum of such functions with $y$ on $\Gamma$. We take the sum over all points of $\Gamma$, with a density $\varphi$ that we choose later:
$$ u(x) = \int_\Gamma \frac{(x - y) \cdot n(y)}{2 \pi |x - y|^2} \, \varphi(y) \, ds(y) , \qquad x \in \Omega . $$ {#eq:layr-opening-u}
This function is harmonic in $\Omega$ for each continuous $\varphi$. It remains to choose $\varphi$ so that $u$ has the values $f$ on the edge.

**The equation.** Put $x = \gamma(t)$ on $\Gamma$ and $y = \gamma(\tau)$. The kernel of @eq:layr-opening-u with $ds(y) = |\gamma'(\tau)| \, d\tau$ is then
$$ \frac{(\gamma(t) - \gamma(\tau)) \cdot n(\gamma(\tau)) \, |\gamma'(\tau)|}{2 \pi |\gamma(t) - \gamma(\tau)|^2} = - \frac{1}{\pi \, (5 - 3 \cos(t + \tau))} , $$ {#eq:layr-opening-ellipse}
as we show in @ex:layr-opening. It has no singularity at $t = \tau$. We might expect that $u$ tends to the integral with this kernel when $x$ goes to $\gamma(t)$ from inside. This is wrong: there is an extra term $-\frac12 \varphi$. @sec:layr-double proves it. So the condition $u = f$ on $\Gamma$ is the equation
$$ - \frac12 \varphi(t) - \int_0^{2\pi} \frac{\varphi(\tau)}{\pi \, (5 - 3 \cos(t + \tau))} \, d\tau = f(t) , \qquad 0 \le t \le 2\pi , $$ {#eq:layr-opening-equation}
where $\varphi(t)$ and $f(t)$ stand for the values at $\gamma(t)$. This is an equation of the second kind with a smooth kernel.

**The numbers.** Take $N$ parameters $t_j = \frac{2\pi j}{N}$ and replace the integral by the sum with the equal weights $\frac{2\pi}{N}$. The rule with equal steps is the trapezoid rule for a function with the period $2\pi$. We get $N$ linear equations for $N$ numbers $\varphi_j \approx \varphi(t_j)$:
$$ - \frac12 \varphi_i - \frac2N \sum_{j=0}^{N-1} \frac{\varphi_j}{5 - 3 \cos(t_i + t_j)} = f(t_i) , \qquad i = 0, \dots, N - 1 . $$ {#eq:layr-opening-system}
The same rule in @eq:layr-opening-u gives $u(x)$. The table has the errors $|u_N - u|$ at two points, where $u_N$ is the value from $N$ nodes.

| $N$ | error at $(.5, .3)$ | error at $(1.9, 0)$ |
| --- | --- | --- |
| 8 | $2.7 \cdot 10^{-3}$ | 7.8 |
| 16 | $2.7 \cdot 10^{-3}$ | 2.2 |
| 32 | $3.8 \cdot 10^{-6}$ | .32 |
| 64 | $1.6 \cdot 10^{-11}$ | $8.5 \cdot 10^{-3}$ |
| 128 | less than $10^{-14}$ | $6.4 \cdot 10^{-6}$ |

At $(.5, .3)$, where $u = 1.5751$, 32 equations give an error of $3.8 \cdot 10^{-6}$. There is no grid inside the ellipse. The solution at one point costs one sum with $N$ terms. The small error for $N = 8$ is chance: for $N = 8, 10, 12, 14, 16$ the errors with their signs are $-.0027$, $-.013$, $.012$, $-.0067$ and $.0027$.

The second column is much worse. The point $(1.9, 0)$ has the distance $.1$ from $\Gamma$, and the kernel of @eq:layr-opening-u has a high and narrow peak there. The numbers $\varphi_j$ are good, but the last sum does not see the peak. Section 12.7 repairs this.

::: example ex:layr-opening (The kernel on an ellipse)
Let $\gamma(t) = (a \cos t, b \sin t)$ with $a \ge b > 0$. The outer normal times $|\gamma'(\tau)|$ is $(b \cos \tau, a \sin \tau)$. Put $\delta = \frac{t - \tau}{2}$ and $\sigma = \frac{t + \tau}{2}$. The formulas for a difference of two cosines and of two sines give
$$ \gamma(t) - \gamma(\tau) = 2 \sin \delta \, (- a \sin \sigma, \; b \cos \sigma) . $$
The scalar product with the normal is $2ab \sin \delta \, (\cos \sigma \sin \tau - \sin \sigma \cos \tau) = -2ab \sin \delta \sin(\sigma - \tau) = -2ab \sin^2 \delta$, since $\sigma - \tau = \delta$. And
$$ |\gamma(t) - \gamma(\tau)|^2 = 4 \sin^2 \delta \, (a^2 \sin^2 \sigma + b^2 \cos^2 \sigma) = 2 \sin^2 \delta \, \big( a^2 + b^2 - (a^2 - b^2) \cos 2\sigma \big) . $$
The factor $\sin^2 \delta$ cancels, and the kernel is
$$ - \frac{ab}{2\pi \, \big( a^2 + b^2 - (a^2 - b^2) \cos(t + \tau) \big)} . $$ {#eq:layr-ellipse-kernel}
For $a = 2$ and $b = 1$ this is @eq:layr-opening-ellipse. For $a = b$ it is the constant $-\frac{1}{4\pi}$.
:::

The next sections explain the term $-\frac12 \varphi$ and show that the equation has a solution for each $f$ and for each smooth curve. Then we go outside the curve, and we take the flow through the edge as the given function.

::: check chk:layr-opening
1. Write down the system @eq:layr-opening-system for $N = 2$ and solve it for $f = 1$. Which value does the rule give for $u(0)$?
2. Show that $\int_0^{2\pi} \frac{d\tau}{5 - 3 \cos(t + \tau)} = \frac\pi2$. Which constant $\varphi$ solves @eq:layr-opening-equation for $f = 1$?
3. For which points $x$ is the kernel @eq:layr-opening-kernel positive if $\Gamma$ is a circle and $y$ is fixed?
:::
