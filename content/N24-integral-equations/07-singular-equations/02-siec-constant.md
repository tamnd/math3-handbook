---
title: Constant coefficients on a closed curve
---

Let $\Gamma$ be a closed curve of class $C^2$ as in Chapter 6, with the inside $D$ on the left. Let $S$ be the singular Cauchy operator,
$$ (S\varphi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau . $$
Let $a$, $b$ and $f$ be functions on $\Gamma$, and let $k(t, \tau)$ be a kernel with a weak singularity. A **singular integral equation** is an equation for $\varphi$ of the form
$$ a(t) \, \varphi(t) + b(t) \, (S\varphi)(t) + \int_\Gamma k(t, \tau) \, \varphi(\tau) \, d\tau = f(t) . $$ {#eq:siec-equation}
In this section $a$ and $b$ are numbers, and $k = 0$.

## Why the constants decide

By @thm:plem-boundary-values each density has two parts. With the projections $P_+ = \frac12 (I + S)$ and $P_- = \frac12 (I - S)$ we have $\varphi = P_+\varphi + P_-\varphi$, and $P_+ \varphi$ and $-P_-\varphi$ are the limits of the Cauchy integral $C\varphi$ from the inside and from the outside. On the first part $S$ is 1, and on the second part it is $-1$. So
$$ a\varphi + bS\varphi = (a + b) P_+\varphi + (a - b) P_-\varphi . $$ {#eq:siec-split}
The equation multiplies one part by $a + b$ and the other one by $a - b$. If neither number is 0, we can divide.

::: theorem thm:siec-constant (Constant coefficients) {lean="none: the operator S is not in Mathlib; the algebra of the proof is exr:siec-algebra-lean"}
Let $X$ be $C^\alpha(\Gamma)$ with $0 < \alpha < 1$, or $L^2(\Gamma)$, and let $a, b \in \mathbb{C}$.

1. If $a^2 \ne b^2$, then for each $f \in X$ the equation $a\varphi + bS\varphi = f$ has exactly one solution in $X$, namely
$$ \varphi = \frac{af - bSf}{a^2 - b^2} . $$ {#eq:siec-constant-solution}
2. Let $a = b \ne 0$. The equation has a solution in $X$ if and only if $Sf = f$. The solutions are then $\varphi = \frac{1}{2a} f + \psi$ with all $\psi \in X$ for which $S\psi = -\psi$.
3. Let $a = -b \ne 0$. The equation has a solution in $X$ if and only if $Sf = -f$. The solutions are then $\varphi = \frac{1}{2a} f + \psi$ with all $\psi \in X$ for which $S\psi = \psi$.

In parts 2 and 3 the homogeneous equation has a space of solutions of infinite dimension, and the right sides must satisfy infinitely many independent linear conditions.
:::

::: proof
The operator $S$ maps $X$ into $X$, it is bounded, and $S^2 = I$. For $C^\alpha(\Gamma)$ these facts are @thm:plem-privalov and @thm:plem-boundary-values, and for $L^2(\Gamma)$ they are part 1 of @thm:plem-l2.

*Part 1.* Numbers commute with $S$, so
$$ (aI - bS)(aI + bS) = (aI + bS)(aI - bS) = a^2 I - b^2 S^2 = (a^2 - b^2) I . $$ {#eq:siec-product}
If $a\varphi + bS\varphi = f$, we apply $aI - bS$ and get @eq:siec-constant-solution. Conversely, the second product shows that this $\varphi$ is a solution.

*Parts 2 and 3.* Let $a = b \neq 0$. The equation says $2a P_+\varphi = f$. If it has a solution, then $f$ is in the range of $P_+$, so $Sf = f$. If $Sf = f$, then $P_+ f = f$, and $\varphi = \frac{1}{2a} f$ is a solution. The others differ from it by an element of the null space of $P_+$, that is, by a $\psi$ with $S\psi = -\psi$. For $a = -b$ exchange $P_+$ and $P_-$.

*The dimensions.* Let $z_0 \in D$. The functions $\tau^n$, $n \ge 0$, satisfy $S\varphi = \varphi$, since they are boundary values of functions that are holomorphic in $D$. The functions $(\tau - z_0)^{-n}$, $n \ge 1$, satisfy $S\varphi = -\varphi$, since they are holomorphic outside with the limit 0 at $\infty$. Both families are linearly independent. So the ranges of $P_+$ and $P_-$ have infinite dimension. In part 2 the null space is the range of $P_-$. The condition on $f$ is $P_-f = 0$, and the quotient of $X$ by the range of $P_+$ is isomorphic to the range of $P_-$. Part 3 is the same with the signs exchanged.
:::

If $a^2 = b^2$, both existence and uniqueness fail, and infinitely often. If $a^2 \ne b^2$, then $aI + bS$ has a bounded inverse of the same form. In contrast to Fredholm's equation $\varphi - \lambda K\varphi = f$, there is no sequence of exceptional values: the spectrum of $S$ has only the two points 1 and $-1$, and each is an eigenvalue of infinite multiplicity.

::: example ex:siec-constant (Two and one)
Let 0 be inside $\Gamma$. We solve
$$ 2\varphi + S\varphi = \tau^2 + \frac1\tau . $$
Here $\tau^2$ is a boundary value from the inside, and $\frac1\tau$ is one from the outside with the limit 0 at $\infty$. So $a + b = 3$ acts on the first term and $a - b = 1$ on the second one:
$$ \varphi(\tau) = \frac{\tau^2}{3} + \frac1\tau . $$
The formula @eq:siec-constant-solution gives the same: $\frac13 \big( 2\tau^2 + \frac2\tau - \tau^2 + \frac1\tau \big)$. The solution is the same for each curve around 0.
:::

::: example ex:siec-two-signs (Real and imaginary coefficients)
For $a = 1$ and $b = i$ we have $a^2 - b^2 = 2$, so $\varphi + iS\varphi = f$ has the solution $\varphi = \frac12 (f - iSf)$. If $a$ is real and $b \ne 0$ is purely imaginary, then $a^2 - b^2 = a^2 + |b|^2 > 0$, and the equation is always uniquely solvable. On the real line also $S^2 = I$ (@prop:plem-line), and the same formula holds. There this is the case for the equation $a\varphi(x) + \frac{c}{\pi} \operatorname{PV} \int_{\mathbb{R}} \frac{\varphi(t)}{t - x} \, dt = f(x)$ with real $a$ and $c \neq 0$, since $\frac1\pi = \frac{i}{\pi i}$. On an interval $S^2$ is not $I$, and Section 7.5 needs another method.
:::

## The Hilbert kernel

On the unit circle we can write the equation with real functions of the parameter. For $f \in L^2(-\pi, \pi)$ let $Mf = \frac{1}{2\pi} \int_{-\pi}^\pi f(\sigma) \, d\sigma$ be the mean of $f$, and put
$$ \mathcal{H}f = i(S - M)f , \qquad (\mathcal{H}f)(s) = \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma . $$ {#eq:siec-hilbert-kernel}
The second formula is @eq:plem-circle-kernel, and it holds for $f$ of the class $C^\alpha$ with the period $2\pi$. From @eq:plem-circle we get
$$ \mathcal{H}e^{ins} = i \operatorname{sgn}(n) \, e^{ins} , \qquad \mathcal{H} \cos ns = -\sin ns , \qquad \mathcal{H} \sin ns = \cos ns \quad (n \ge 1) , \qquad \mathcal{H}1 = 0 . $$ {#eq:siec-hilbert-fourier}
So $\mathcal{H}$ is a bounded operator on $L^2(-\pi, \pi)$, and $\mathcal{H}^2 = -(I - M)$.

::: example ex:siec-hilbert-equation (The equation of the first kind)
We solve $\mathcal{H}\varphi = f$ in $L^2(-\pi, \pi)$. The mean of $\mathcal{H}\varphi$ is always 0, so
$$ \int_{-\pi}^\pi f(\sigma) \, d\sigma = 0 $$ {#eq:siec-mean-condition}
is necessary. If it holds, then $\mathcal{H}(-\mathcal{H}f) = f - Mf = f$, so $-\mathcal{H}f$ is a solution. If $\mathcal{H}\psi = 0$, then $\psi = M\psi$ is a constant. So the solutions are
$$ \varphi(s) = c - \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi f(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma , \qquad c \in \mathbb{C} , $$ {#eq:siec-hilbert-inverse}
where the integral is the one of @eq:siec-hilbert-kernel for Hölder functions $f$, and stands for $\mathcal{H}f$ in general. There is one condition on $f$, and there is one free constant. This looks like Fredholm's alternative with a null space of dimension 1. But the kernel is singular, and we shall see that on other curves and with other coefficients both numbers need not be equal.
:::

::: pitfall pit:siec-first-kind (First kind, and still well posed)
The equation $S\varphi = f$ has no term $a\varphi$ outside the integral, so it is an equation of the first kind. For a compact operator such an equation is ill posed: small errors in $f$ can change $\varphi$ by any amount. For $S$ this is false. The solution is $\varphi = Sf$, and $S$ is bounded. The strong singularity of the kernel does here what the term $a\varphi$ does in an equation of the second kind.
:::

::: check chk:siec-constant
1. For which numbers $a$ is $a\varphi + S\varphi = f$ uniquely solvable in $L^2(\Gamma)$ for each $f$?
2. Solve $\varphi + iS\varphi = \tau$, where 0 is inside $\Gamma$.
3. Why is the operator $aI + bS$ with $a^2 \ne b^2$ and $b \neq 0$ not of the form "number times $I$ plus a compact operator"?
:::
