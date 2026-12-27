---
title: A bound without a kernel
---

In the plane a kernel solves the $\bar\partial$-equation. Let $f$ be a function of class $C^1$ with compact support in the unit disc $\Delta$. Its Cauchy transform @eq:hart-transform is a function $u$ with $\frac{\partial u}{\partial \bar z} = f$. For $z \in \Delta$ the disc $\Delta$ lies in the disc $D(z, 2)$, so
$$ \lvert u(z) \rvert \le \frac{\sup \lvert f \rvert}{\pi} \int_{D(z, 2)} \frac{d\lambda(\zeta)}{\lvert z - \zeta \rvert} = \frac{\sup \lvert f \rvert}{\pi} \cdot 2\pi \cdot 2 = 4 \sup \lvert f \rvert . $$ {#eq:dbar-disc-sup}
We get a solution and a bound for it. The bound depends on the size of the disc.

## The whole plane

On all of $\mathbb{C}$ the kernel does not help. For $f = 1$ the integral of $\frac{1}{\lvert z - \zeta \rvert}$ over the plane is infinite. There is a solution, $u = \bar z$, but it is not bounded.

No other solution is bounded. Let $u$ be a solution of class $C^1$. Then $h = u - \bar z$ is an entire function. If $u$ is bounded, then $\lvert h(z) \rvert \le \lvert z \rvert + C$ for some $C$, and by Cauchy's estimates $h(z) = a + b z$. On the circle $\lvert z \rvert = r$ the numbers $\bar z + b z = \bar z (1 + b z^2 / r^2)$ have the size $r \lvert 1 + b z^2 / r^2 \rvert$. The point $z^2 / r^2$ runs through the unit circle, so we can choose it with $\lvert 1 + b z^2 / r^2 \rvert \ge 1$. Hence $\lvert u \rvert \ge r - \lvert a \rvert$ at some point of each circle.

So we measure in another way. We give the far points a small weight, as in @fig:dbar-weights, and compare integrals. In polar coordinates
$$ \int_{\mathbb{C}} \lvert \bar z \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda = 2\pi \int_0^\infty r^3 e^{-r^2} \, dr = \pi , \qquad \int_{\mathbb{C}} \lvert 1 \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda = 2\pi \int_0^\infty r e^{-r^2} \, dr = \pi . $$ {#eq:dbar-pi-pi}
The solution $\bar z$ and the right side 1 have the same weighted norm.

::: figure fig:dbar-weights {fig=n15-dbar-weights width=0.75}
The weight $e^{-\varphi}$ along the real axis of the plane, for $\varphi = \lvert z \rvert^2$, for $\varphi = 2 \lvert z \rvert^2$ and for $\varphi = \lvert z \rvert^2 + \log \lvert z \rvert^2$. The first two weights are bounded. The third one goes to infinity at the point 0.
:::

## Is this an accident?

Let us change the weight to $e^{-t \lvert z \rvert^2}$ with $t > 0$. The substitution $z \to z / \sqrt t$ gives
$$ \int_{\mathbb{C}} \lvert \bar z \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda = \frac{\pi}{t^2} , \qquad \int_{\mathbb{C}} e^{-t \lvert z \rvert^2} \, d\lambda = \frac{\pi}{t} . $$ {#eq:dbar-pi-t}
Now the quotient is $\frac1t$. The number $t$ is the second derivative $\frac{\partial^2 \varphi}{\partial z \, \partial \bar z}$ of $\varphi = t \lvert z \rvert^2$, the only entry of its Levi form. The more the weight is curved, the smaller is the solution.

Another solution cannot do better. Let $h$ be entire. The function $z \, h(z)$ is 0 at 0, so its mean over each circle with center 0 is 0. Hence
$$ \int_{\lvert z \rvert < R} \lvert \bar z + h \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda = \int_{\lvert z \rvert < R} \lvert z \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda + \int_{\lvert z \rvert < R} \lvert h \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda $$ {#eq:dbar-pythagoras}
for each $R$, because $\lvert \bar z + h \rvert^2 = \lvert z \rvert^2 + \lvert h \rvert^2 + 2 \operatorname{Re}(z h)$. For $R \to \infty$ we see that $\bar z$ has the least norm of all solutions, and that $\bar z$ is orthogonal to the entire functions in the weighted space.

Two questions are open. Does each $f$ with $\int \lvert f \rvert^2 e^{-\lvert z \rvert^2} d\lambda < \infty$ have a solution $u$ with
$$ \int_{\mathbb{C}} \lvert u \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda \le \int_{\mathbb{C}} \lvert f \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda \ ? $$ {#eq:dbar-question}
And is there such a bound in several variables, on domains for which we know no kernel?

The answer to both is yes, and the proof writes down no solution. It is a principle of linear algebra. For a matrix $T$ the equation $T u = g$ has a solution with $\lvert u \rvert \le C$ exactly if $\lvert \langle g, f \rangle \rvert \le C \, \lvert T^* f \rvert$ for all vectors $f$. So we do not look for $u$. We prove an inequality for the adjoint $T^*$. For the $\bar\partial$-operator the adjoint is again a differential operator, and the inequality comes from integration by parts. There the second derivatives of $\varphi$ appear, and there the domain must be pseudoconvex.

::: check chk:dbar-opening
1. Find a solution of $\frac{\partial u}{\partial \bar z} = 1$ on $\mathbb{C}$ with $u(1) = 0$, and compute $\int \lvert u \rvert^2 e^{-\lvert z \rvert^2} d\lambda$.
2. Take $f = z$ and $u = z \bar z$. Compute the two integrals of @eq:dbar-question. Is the inequality true?
3. Let $T$ be the matrix with the rows $(1, 0)$ and $(0, 0)$, and $g = (0, 1)$. For which $f$ does the inequality for $T^* f$ fail?
:::
