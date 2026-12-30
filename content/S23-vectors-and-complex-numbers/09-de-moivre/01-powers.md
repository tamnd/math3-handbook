---
title: Powers of a complex number
---

For a complex number $z$ and a positive integer $n$, the power $z^n$ is the product of $n$ factors $z$. As for real numbers, $z^0 = 1$, and for $z \ne 0$ the negative power $z^{-n}$ is $1/z^n$. The usual rules $z^m z^n = z^{m + n}$ and $(z^m)^n = z^{mn}$ hold for integers $m$ and $n$, with the same proofs as for real numbers.

## The formula

@thm:polar-product multiplies the moduli and adds the arguments. A power multiplies the same number many times.

::: theorem thm:moivre-formula (De Moivre's formula)
Let $z = r(\cos\theta + i\sin\theta)$ with $r > 0$. For every integer $n$,
$$ z^n = r^n(\cos n\theta + i\sin n\theta). $$ {#eq:moivre-power}
In particular, $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$.
:::

The second formula, the case $r = 1$, is called **De Moivre's formula**. The plan of the proof: induction on $n$ for $n \ge 0$, with @thm:polar-product in the step, and then the quotient rule for negative $n$.

::: proof
For $n = 0$ both sides are $1$. Let the formula hold for some $n \ge 0$. By @thm:polar-product,
$$ z^{n + 1} = z^n \cdot z = r^n(\cos n\theta + i\sin n\theta) \cdot r(\cos\theta + i\sin\theta) = r^{n + 1}\big(\cos(n + 1)\theta + i\sin(n + 1)\theta\big). $$
So the formula holds for all $n \ge 0$.

Now let $n = -m$ with $m > 0$. Then $z^m = r^m(\cos m\theta + i\sin m\theta)$, and by @prop:polar-quotient,
$$ z^{-m} = \frac{1}{z^m} = r^{-m}\big(\cos(-m\theta) + i\sin(-m\theta)\big). $$
This is @eq:moivre-power for $n = -m$.
:::

::: lean thm:moivre-formula
:::

So to raise a number to the power $n$, raise the modulus to the power $n$ and multiply the argument by $n$. The angle $n\theta$ is an argument of $z^n$, but often not the principal one.

::: example ex:moivre-powers
For $\sqrt{3} + i = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$,
$$ (\sqrt{3} + i)^6 = 2^6(\cos\pi + i\sin\pi) = -64. $$
For $1 - i = \sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$ and $n = -4$, we get $(\sqrt{2})^{-4}(\cos\pi + i\sin\pi) = -\frac{1}{4}$. Check: $(1 - i)^2 = -2i$, so $(1 - i)^4 = (-2i)^2 = -4$.
:::

## Powers on the unit circle

When $|z| = 1$, all powers of $z$ lie on the unit circle, and each power turns one step further.

::: example ex:moivre-unit-powers
Let $w = \cos 40^\circ + i\sin 40^\circ$. Its powers $w$, $w^2$, $w^3$, and so on, turn by $40^\circ$ each time (@fig:moivre-powers-unit). Since $9 \cdot 40^\circ = 360^\circ$,
$$ w^9 = \cos 360^\circ + i\sin 360^\circ = 1. $$
So $w^{10} = w$, $w^{11} = w^2$, and the powers repeat with period $9$. The nine numbers $1, w, \dots, w^8$ are the corners of a regular polygon with nine sides. Chapter 10 studies such numbers.
:::

::: figure fig:moivre-powers-unit {fig=s23-moivre-powers-unit width=0.5}
The powers of $w = \cos 40^\circ + i\sin 40^\circ$. Each power turns $40^\circ$ further, and $w^9 = 1$. The points are the corners of a regular polygon with nine sides.
:::

::: remark rem:moivre-spiral
By @eq:moivre-power, $|z^n| = |z|^n$. If $|z| > 1$, the powers move away from $0$. If $|z| = 1$, they stay on the unit circle. If $|z| < 1$, they move towards $0$. When $z$ is not real and $|z| \ne 1$, they go round $0$ on a spiral (@fig:moivre-spiral).
:::

::: figure fig:moivre-spiral {fig=s23-moivre-spiral width=0.95}
The powers $z^0, z^1, \dots, z^{12}$ for $\arg z = 30^\circ$ and three moduli. (a) $|z| = 1.1$: the powers spiral out. (b) $|z| = 1$: they stay on the unit circle. (c) $|z| = 0.9$: they spiral in towards $0$.
:::

## Only whole exponents

::: pitfall pit:moivre-integer-only (Only whole exponents)
@thm:moivre-formula is for integers $n$. It gives no single value for $n = 1/2$. For example, $1 = \cos 0 + i\sin 0$ and also $1 = \cos 2\pi + i\sin 2\pi$. Halving the angles gives $\cos 0 + i\sin 0 = 1$ and $\cos\pi + i\sin\pi = -1$. Both numbers square to $1$. The angles $\theta$ and $\theta + 2\pi$ give the same number, but $\theta/2$ and $\theta/2 + \pi$ give different numbers. For whole $n$ this does not happen, since $n\theta$ and $n\theta + 2\pi n$ give the same number.
:::

So a number has two square roots, and more roots of higher order. Chapter 10 finds all of them.

::: check chk:moivre-powers
1. Compute $\left(\cos\frac{\pi}{12} + i\sin\frac{\pi}{12}\right)^6$.
2. Compute $(1 - i)^8$.
3. Compute $\left(2\left(\cos\frac{\pi}{5} + i\sin\frac{\pi}{5}\right)\right)^{-5}$.
4. Is $(-1 + i)^{10}$ a real number?
:::
