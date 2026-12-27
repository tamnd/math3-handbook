---
title: A jump of a logarithm
---

Take the segment from $-1$ to 1 on the real axis and a point $z$ that is not on it. The function $\tau \mapsto \frac{1}{\tau - z}$ is continuous on the segment, so the integral
$$ \Phi(z) = \frac{1}{2\pi i} \int_{-1}^1 \frac{d\tau}{\tau - z} $$ {#eq:plem-segment}
exists. It is a holomorphic function of $z$ off the segment, by @prop:cif-integral-holomorphic. What happens when $z$ comes near a point $x$ inside the segment?

We can compute the integral. Let $z = x + iy$ with $y \ne 0$. For real $\tau$ the number $\tau - z$ stays in one half-plane, so the principal logarithm of $\tau - z$ is a primitive. Hence
$$ \Phi(z) = \frac{1}{2\pi i} \big( \operatorname{Log}(1 - z) - \operatorname{Log}(-1 - z) \big) = \frac{1}{2\pi i} \log \frac{z - 1}{z + 1} . $$ {#eq:plem-log}
The logarithm on the right is the one that tends to 0 as $z \to \infty$. Its imaginary part is the angle at which the segment is seen from $z$, with a sign. It is positive for $z$ above the segment and negative for $z$ below.

::: example ex:plem-log (Above and below the segment)
Let $x = 0.5$ and $z = x \pm i\varepsilon$. The formula @eq:plem-log gives the numbers of this table, and a program that computes the integral @eq:plem-segment gives the same.

| $\varepsilon$ | $\Phi(x + i\varepsilon)$ | $\Phi(x - i\varepsilon)$ | difference |
| --- | --- | --- | --- |
| 0.1 | $0.45799 + 0.17208 i$ | $-0.45799 + 0.17208 i$ | 0.91598 |
| 0.01 | $0.49576 + 0.17482 i$ | $-0.49576 + 0.17482 i$ | 0.99151 |
| 0.001 | $0.49958 + 0.17485 i$ | $-0.49958 + 0.17485 i$ | 0.99915 |

Both columns have a limit, and the limits are different. As $\varepsilon \to 0$, the angle at which the segment is seen from $x + i\varepsilon$ tends to $\pi$. The modulus of $\frac{z - 1}{z + 1}$ tends to $\frac{1 - x}{1 + x}$. So the limits are
$$ \Phi^+(x) = \frac12 + \frac{1}{2\pi i} \log \frac{1 - x}{1 + x} , \qquad \Phi^-(x) = -\frac12 + \frac{1}{2\pi i} \log \frac{1 - x}{1 + x} . $$ {#eq:plem-log-limits}
For $x = 0.5$ this is $\pm 0.5 + 0.17485 i$.
:::

::: figure fig:plem-cut {fig=n24-plem-cut width=0.72}
The argument of $\frac{z - 1}{z + 1}$ over the line from $0.5 - 2i$ to $0.5 + 2i$. It jumps by $2\pi$ where the line crosses the segment. The small picture shows the angle at which the segment is seen from $z$.
:::

The difference of the two limits is 1 (@fig:plem-cut). This is the value of the density: in @eq:plem-segment the function 1 stands before $\frac{1}{\tau - z}$. We shall see that a density $\varphi$ gives the jump $\varphi(x)$.

What is the mean of the two limits? It is $\frac{1}{2\pi i} \log \frac{1 - x}{1 + x}$. One would like to say that this is the value of @eq:plem-segment for $z = x$. But $\int_{-1}^1 \frac{d\tau}{\tau - x}$ does not converge: near $x$ the integrand is like $\frac1u$ on both sides. If we leave out the interval from $x - \varepsilon$ to $x + \varepsilon$, however, the two large parts cancel, and
$$ \int_{-1}^{x - \varepsilon} \frac{d\tau}{\tau - x} + \int_{x + \varepsilon}^1 \frac{d\tau}{\tau - x} = \log \frac{\varepsilon}{1 + x} + \log \frac{1 - x}{\varepsilon} = \log \frac{1 - x}{1 + x} $$ {#eq:plem-log-principal}
for each small $\varepsilon$. This is the [[cauchy-principal-value|principal value]] of @def:res-principal-value, and we write $\operatorname{PV} \int$ for it. For $x = 0.5$ it is $-\log 3 = -1.0986$.

::: pitfall pit:plem-unequal (Both sides must be cut equally)
Leave out the interval from $x - \varepsilon$ to $x + 2\varepsilon$ in place of the symmetric one. Then @eq:plem-log-principal gets the extra term $-\log 2$, and the result for $x = 0.5$ is $-1.7918$. This is so for every $\varepsilon$. So a principal value is more than an integral: the way in which we cut belongs to its definition.
:::

In the notation of this chapter, with $\varphi = 1$ on the segment, we have found
$$ \Phi^\pm(x) = \pm \frac12 \varphi(x) + \frac{1}{2\pi i} \operatorname{PV} \int_{-1}^1 \frac{\varphi(\tau)}{\tau - x} \, d\tau . $$
These are the formulas of Sokhotski and Plemelj. The chapter proves them for functions $\varphi$ on a closed curve and draws conclusions from them. First we must say which functions $\varphi$ we allow. Continuity is not enough, as @exr:plem-not-continuous will show.

::: check chk:plem-opening
1. Compute $\Phi^+(0)$ and $\Phi^-(0)$ for the integral @eq:plem-segment.
2. What are the limits of $\Phi(x + i\varepsilon)$ and $\Phi(x - i\varepsilon)$ for a real $x > 1$?
3. Replace $d\tau$ in @eq:plem-segment by $3 \, d\tau$. What is the jump now?
:::
