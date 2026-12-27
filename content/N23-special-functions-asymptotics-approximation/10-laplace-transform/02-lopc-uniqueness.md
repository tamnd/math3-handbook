---
title: Uniqueness
---

## Zeros in an arithmetic progression

A holomorphic function that is not 0 can have infinitely many zeros, but they have no limit point in its region. A transform must obey a much stronger rule. If it vanishes at $s_0 + \ell$, $s_0 + 2\ell$, $s_0 + 3\ell$ and so on with one step $\ell > 0$, then it is 0 everywhere, and its function is 0 almost everywhere. @fig:lopc-lerch shows the points.

::: figure fig:lopc-lerch {fig=n23-lopc-lerch width=0.95}
Left: the plane of $s$ with the point $s_0$ and the points $s_0 + n\ell$ for $n = 1, \dots, 6$. The transform converges in the shaded half-plane. Right: the map $x = e^{-\ell t}$ takes the half-line $t \ge 0$ to the interval $(0, 1]$, with $t = \infty$ at $x = 0$. The function $e^{-n\ell t}$ becomes the power $x^n$, here for $n = 1, 2, 3, 6$.
:::

::: theorem thm:lopc-lerch (Lerch) {lean="none: Mathlib has no uniqueness theorem for Laplace transforms of locally integrable functions"}
Let $f$ be locally integrable on $[0, \infty)$, let its transform $F$ converge at $s_0 \in \mathbb{C}$, and let $\ell > 0$. If
$$ F(s_0 + n\ell) = 0 \qquad \text{for } n = 1, 2, 3, \dots , $$
then $f(t) = 0$ for almost every $t \ge 0$.
:::

The idea is one substitution. With $x = e^{-\ell t}$ the values $F(s_0 + n\ell)$ become the moments of a function on $[0, 1]$. If $f$ is only locally integrable, this function can be bad. So we first go to the integral $\Phi$, which is continuous and has a limit at infinity.

::: proof
Let $\Phi(t) = \int_0^t e^{-s_0 u} f(u) \, du$ as in @eq:lopc-phi. It is continuous on $[0, \infty)$, and $\Phi(t) \to F(s_0)$ as $t \to \infty$. By @eq:lopc-by-parts with $s - s_0 = n\ell$,
$$ 0 = F(s_0 + n\ell) = n\ell \int_0^\infty e^{-n\ell t} \, \Phi(t) \, dt \qquad (n \ge 1) . $$
We substitute $x = e^{-\ell t}$, so $dx = -\ell x \, dt$, and put
$$ g(x) = \Phi\Big( {-\frac{\ln x}{\ell}} \Big) \quad (0 < x \le 1) , \qquad g(0) = F(s_0) . $$
Then $g$ is continuous on $[0, 1]$, also at 0, and
$$ \int_0^1 x^{n-1} g(x) \, dx = 0 \qquad (n = 1, 2, 3, \dots) . $$
So all moments of $g$ are 0. The powers are real, so this holds for the real part and for the imaginary part of $g$. By @prop:sw-moments both are 0. Hence $\Phi(t) = 0$ for all $t \ge 0$.

By Lebesgue's theorem (@thm:ldiff-ftc) $\Phi'(t) = e^{-s_0 t} f(t)$ for almost every $t$. Since $\Phi = 0$ and $e^{-s_0 t} \ne 0$, we get $f(t) = 0$ for almost every $t$.
:::

This is **Lerch's theorem**. The convergence at $s_0$ gives $g$ its value at 0, and the moments do the rest. They determine a continuous function by the theorem of Weierstrass on approximation by polynomials.

::: corollary cor:lopc-unique (A transform determines its function) {lean="none: Mathlib has no uniqueness theorem for Laplace transforms of locally integrable functions"}
Let $f$ and $g$ be locally integrable on $[0, \infty)$. Suppose that there is a real $a$ such that both transforms converge for real $s > a$ and are equal there. Then $f = g$ almost everywhere. If $f$ and $g$ are also continuous from the right at each point of $[0, \infty)$, then $f(t) = g(t)$ for every $t \ge 0$.
:::

::: proof
The transform of $f - g$ converges for $s > a$ and is 0. We apply @thm:lopc-lerch with $s_0 = a + 1$ and $\ell = 1$. So $f = g$ outside a set $N$ of measure 0. Each interval $(t, t + \varepsilon)$ contains points outside $N$, so continuity from the right gives $f(t) = g(t)$ for every $t \ge 0$.
:::

This closes the gap of N4. That volume says that two continuous functions of exponential order with the same transform for all large $s$ are equal, and it states this without a proof. The corollary is stronger: the functions need not be bounded by an exponential, and it is enough that the transforms agree at the points $a + 1, a + 2, a + 3, \dots$ with convergence at $a + 1$. So the last move of the method, the look in the table, is safe.

## A method for integrals

Uniqueness also computes integrals. If an integral depends on a parameter $t$, we take the transform in $t$. If the result is in the table, we know the integral.

::: example ex:lopc-cosine-integral (An integral with a parameter)
Let
$$ f(t) = \int_0^\infty \frac{\cos tx}{1 + x^2} \, dx \qquad (t \ge 0) . $$
By dominated convergence (@thm:mct-dominated) $f$ is continuous, and $|f(t)| \le \frac\pi2$. Let $s > 0$. The function $\frac{e^{-st} \cos tx}{1 + x^2}$ is integrable on the quarter plane $t, x > 0$, so we can change the order of integration (@thm:fub-fubini). With $\mathcal{L}\{\cos xt\} = \frac{s}{s^2 + x^2}$ this gives
$$ F(s) = \int_0^\infty \frac{s}{(s^2 + x^2)(1 + x^2)} \, dx . $$
For $s \ne 1$ partial fractions in $x^2$ give
$$ F(s) = \frac{s}{s^2 - 1} \int_0^\infty \Big( \frac{1}{1 + x^2} - \frac{1}{s^2 + x^2} \Big) dx = \frac{s}{s^2 - 1} \cdot \frac\pi2 \Big( 1 - \frac1s \Big) = \frac\pi2 \cdot \frac{1}{s + 1} . $$
This is the transform of $\frac\pi2 e^{-t}$, for all $s > 1$. Both functions are continuous. By @cor:lopc-unique $f(t) = \frac\pi2 e^{-t}$ for each $t \ge 0$.
:::

## What the theorem excludes

The theorem says that some functions of $s$ are not transforms. The function $\sin \pi s$ is 0 at $1, 2, 3, \dots$, so no product $G(s) \sin \pi s$ is a transform, if $G$ is holomorphic in a half-plane $\operatorname{Re} s > a$ and not 0 everywhere. The function $e^{-s^2}$ has no zeros, but it is not a transform either, for a different reason. By @eq:lopc-by-parts a transform is $O(|s|)$ on each line $\operatorname{Re} s = c$ inside its half-plane. The modulus of $e^{-s^2}$ at $s = c + iy$ is $e^{y^2 - c^2}$, and it grows much faster.

::: pitfall pit:lopc-vertical-zeros (The direction of the step matters)
The function $f = 1$ on $[0, 1]$ and $f = 0$ on $(1, \infty)$ has the transform $F(s) = \frac{1 - e^{-s}}{s}$. It vanishes at $2\pi i n$ for $n = 1, 2, 3, \dots$, and $f \ne 0$. This is no contradiction, because the step $2\pi i$ is not a positive number. For an imaginary step the substitution $x = e^{-\ell t}$ winds the half-line around a circle.
:::

::: check chk:lopc-uniqueness
1. The transforms of $f$ and $g$ converge at $s = 1$, and $F(n) = G(n)$ for all even integers $n \ge 2$. Is $f = g$ almost everywhere?
2. Is there a locally integrable $f$ with $F(s) = \frac{\sin \pi s}{s^2 + 1}$ for all real $s > 0$?
3. Where does the proof use that the transform converges at $s_0$ and not only at $s_0 + \ell, s_0 + 2\ell, \dots$?
:::
