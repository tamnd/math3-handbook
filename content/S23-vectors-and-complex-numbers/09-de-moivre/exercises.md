---
title: Exercises
---

::: exercise exr:moivre-powers-basic {level=1}
Compute with @thm:moivre-formula, and give the result in the form $a + bi$.

(a) $\left(\cos\frac{\pi}{8} + i\sin\frac{\pi}{8}\right)^4$ (b) $(1 + \sqrt{3}\,i)^6$ (c) $(-2 + 2i)^4$
:::

::: exercise exr:moivre-negative-powers {level=1}
Compute in the form $a + bi$.

(a) $(1 + i)^{-6}$ (b) $\left(\cos\frac{\pi}{9} + i\sin\frac{\pi}{9}\right)^{-3}$
:::

::: exercise exr:moivre-exp-convert {level=1}
Write (a) to (d) in exponential form with the principal argument, and write (e) and (f) in the form $a + bi$.

(a) $5$ (b) $-4$ (c) $3i$ (d) $\sqrt{3} - i$ (e) $2e^{-i\pi/3}$ (f) $\sqrt{2}\,e^{3\pi i/4}$
:::

::: exercise exr:moivre-exp-compute {level=1}
Compute in exponential form, and then in the form $a + bi$.

(a) $3e^{i\pi/4} \cdot 2e^{i\pi/12}$ (b) $\dfrac{8e^{i\pi/2}}{2e^{i\pi/6}}$ (c) $\left(2e^{i\pi/6}\right)^3$
:::

::: exercise exr:moivre-sin3-check {level=1}
Check @eq:moivre-cos3 and @eq:moivre-sin3 for $\theta = \pi/3$ and for $\theta = \pi/2$.
:::

::: exercise exr:moivre-real-power {level=2}
(a) For which positive integers $n$ is $(1 + \sqrt{3}\,i)^n$ a real number? For which is it a positive real number?

(b) For which positive integers $n$ is $(1 + i)^n$ a purely imaginary number $bi$ with $b \ne 0$?
:::

::: exercise exr:moivre-cos5 {level=2}
Use the method of @prop:moivre-triple to prove $\cos 5\theta = 16\cos^5\theta - 20\cos^3\theta + 5\cos\theta$.
:::

::: exercise exr:moivre-tan3 {level=2}
Let $t = \tan\theta$, with $\cos\theta \ne 0$ and $\cos 3\theta \ne 0$. Prove
$$ \tan 3\theta = \frac{3t - t^3}{1 - 3t^2}. $$
Use the formula to find $\tan 3\theta$ when $\tan\theta = \frac{1}{2}$.
:::

::: exercise exr:moivre-sin-power {level=2}
Use the method of @ex:moivre-cos-cubed to prove

(a) $\sin^4\theta = \frac{1}{8}(\cos 4\theta - 4\cos 2\theta + 3)$;

(b) $\cos^5\theta = \frac{1}{16}(\cos 5\theta + 5\cos 3\theta + 10\cos\theta)$.
:::

::: exercise exr:moivre-sum-check {level=2}
(a) Compute $\sin 0 + \sin\frac{\pi}{4} + \sin\frac{\pi}{2} + \sin\frac{3\pi}{4}$ directly, and then with @thm:moivre-cos-sum.

(b) Compute $\sum_{k = 0}^{11} \cos\frac{k\pi}{6}$.
:::

::: exercise exr:moivre-cos-pi5 {level=2}
Use @cor:moivre-full-turn with $n = 5$ and the rule $\cos(\pi - x) = -\cos x$ to prove
$$ \cos\frac{\pi}{5} - \cos\frac{2\pi}{5} = \frac{1}{2}. $$
:::

::: exercise exr:moivre-exp-equal {level=2}
(a) Find all $\theta$ in $(-\pi, \pi]$ with $e^{2i\theta} = e^{i\pi/3}$.

(b) Find all $\theta$ in $[0, 2\pi)$ with $e^{4i\theta} = -1$.
:::

::: exercise exr:moivre-odd-cos-sum {level=3}
Prove that
$$ \cos\frac{\pi}{7} + \cos\frac{3\pi}{7} + \cos\frac{5\pi}{7} = \frac{1}{2}. $$
:::

::: exercise exr:moivre-cos36 {level=3}
Let $c = \cos\frac{\pi}{5}$. Use @exr:moivre-cos-pi5 and $\cos 2x = 2\cos^2 x - 1$ to find a quadratic equation for $c$, and prove $\cos 36^\circ = \frac{1 + \sqrt{5}}{4}$.
:::

::: exercise exr:moivre-binomial-sum {level=3}
Let $n$ be a positive integer and $\theta$ real. Prove
$$ \sum_{k = 0}^{n} \binom{n}{k} \cos k\theta = \left(2\cos\frac{\theta}{2}\right)^n \cos\frac{n\theta}{2}. $$
:::

::: exercise exr:moivre-chebyshev {level=3}
(a) Use @prop:moivre-z-plus-inverse to prove $\cos(n + 1)\theta + \cos(n - 1)\theta = 2\cos\theta\cos n\theta$.

(b) Let $T_0(x) = 1$, $T_1(x) = x$ and $T_{n + 1}(x) = 2xT_n(x) - T_{n - 1}(x)$. Prove $\cos n\theta = T_n(\cos\theta)$ for all $n \ge 0$.

(c) Compute $T_4$ and compare with @ex:moivre-cos4. What is the leading coefficient of $T_n$ for $n \ge 1$?
:::

::: exercise exr:moivre-cos-squares {level=3}
Let $n \ge 3$. Prove
$$ \sum_{k = 0}^{n - 1} \cos^2\frac{2\pi k}{n} = \frac{n}{2}. $$
What is the sum for $n = 2$, and why does the proof fail there?
:::

::: exercise exr:moivre-viete {level=4 source=oconnor2000a}
(a) Prove $\sin 5\theta = 16\sin^5\theta - 20\sin^3\theta + 5\sin\theta$.

(b) Let $n$ be odd. Prove that $\sin n\theta = P(\sin\theta)$ for a polynomial $P$ of degree $n$.

(c) Viète solved an equation of degree $45$ that comes from $\sin 45\theta$. Use $45 = 3 \cdot 3 \cdot 5$ to explain how such an equation can be solved with equations of degree $3$, $3$ and $5$.
:::

## Talk about it

1. A friend says that $(-8)^{1/3} = -2$. Another friend uses De Moivre's formula with $-8 = 8(\cos\pi + i\sin\pi)$ and gets $1 + \sqrt{3}\,i$. Discuss who is right, and what @pit:moivre-integer-only says about this.
2. We defined $e^{i\theta}$, and we did not prove it. Discuss the difference between a definition and a theorem here, and which reasons make the definition a good one.
3. Prove $\cos 3\theta = 4\cos^3\theta - 3\cos\theta$ with the addition formulas for $\cos(2\theta + \theta)$. Compare the work with the proof of @prop:moivre-triple.
4. Is $e^{i\theta}$ also a good notation when $\theta$ is measured in degrees? Use @rem:moivre-derivative in your answer.
