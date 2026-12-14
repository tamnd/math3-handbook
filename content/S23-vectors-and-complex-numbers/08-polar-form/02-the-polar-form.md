---
title: The polar form
---

Let $z = a + bi \ne 0$, let $r = |z|$, and let $\theta$ be an argument of $z$. By @def:polar-argument, $a = r\cos\theta$ and $b = r\sin\theta$. So we can write $z$ with its distance and its direction only.

::: definition def:polar-form (Polar form)
Let $z \ne 0$ be a complex number with modulus $r = |z|$ and an argument $\theta$. The expression
$$ z = r(\cos\theta + i\sin\theta) $$ {#eq:polar-form}
is a **polar form** of $z$.
:::

::: lean def:polar-form
:::

The numbers $r$ and $\theta$ are the polar coordinates of the point $z$. In a polar form the factor $r$ is positive, and the same angle $\theta$ appears in the cosine and in the sine. Each $z \ne 0$ has many polar forms, one for each argument. When we use $\theta = \arg z$, we get one of them, and we call it the polar form with the principal argument. The number $0$ has no polar form, because it has no argument.

## From one form to the other

From the polar form to the form $a + bi$, compute $a = r\cos\theta$ and $b = r\sin\theta$. From $a + bi$ to the polar form, compute $r = \sqrt{a^2 + b^2}$, and an argument from the quadrant and @eq:polar-arg-formula.

::: example ex:polar-convert
Write $z = -\sqrt{3} + i$ in polar form. The modulus is $r = \sqrt{3 + 1} = 2$. The number lies in the second quadrant, with $a < 0$ and $b > 0$. So $\arg z = \arctan(-1/\sqrt{3}) + \pi = -\pi/6 + \pi = 5\pi/6$ (@fig:polar-form-convert). Hence
$$ -\sqrt{3} + i = 2\left(\cos\frac{5\pi}{6} + i\sin\frac{5\pi}{6}\right). $$

The other way: $4\left(\cos\left(-\frac{2\pi}{3}\right) + i\sin\left(-\frac{2\pi}{3}\right)\right) = 4\left(-\frac{1}{2} - \frac{\sqrt{3}}{2}\,i\right) = -2 - 2\sqrt{3}\,i$.
:::

::: figure fig:polar-form-convert {fig=s23-polar-form-convert width=0.6}
The number $z = -\sqrt{3} + i$. The right triangle with the legs $\sqrt{3}$ and $1$ gives the angle $\pi/6$ with the negative real axis, so $\arg z = \pi - \pi/6 = 5\pi/6$. The modulus is $r = 2$.
:::

For the angles $\pi/6$, $\pi/4$ and $\pi/3$ and their multiples, the sines and cosines are exact. For other numbers, a calculator gives decimals: $3 + 4i = 5(\cos\theta + i\sin\theta)$ with $\theta = \arctan(4/3) \approx 0.927$.

## When are two polar forms equal?

Two polar forms can look different and give the same number. The next proposition tells exactly when.

::: proposition prop:polar-equal (Equal polar forms)
Let $r > 0$ and $s > 0$. Then $r(\cos\alpha + i\sin\alpha) = s(\cos\beta + i\sin\beta)$ exactly when $r = s$ and $\alpha - \beta = 2\pi k$ for an integer $k$.
:::

::: proof
The modulus of $r(\cos\alpha + i\sin\alpha)$ is $\sqrt{r^2\cos^2\alpha + r^2\sin^2\alpha} = r$. So equal numbers give $r = s$. Then $\cos\alpha = \cos\beta$ and $\sin\alpha = \sin\beta$, so $\alpha$ and $\beta$ are arguments of the same number. By Section 1, they differ by $2\pi k$. Conversely, if $r = s$ and $\alpha = \beta + 2\pi k$, the cosines and the sines are equal.
:::

::: lean prop:polar-equal
:::

So a number has one modulus, and its arguments are known up to multiples of $2\pi$. This is all we need for the next section.

## Expressions that are not polar forms

An expression with a negative factor, or with a minus sign before $i\sin$, is not a polar form. To rewrite it, use $\cos(\theta + \pi) = -\cos\theta$, $\sin(\theta + \pi) = -\sin\theta$, $\cos(-\theta) = \cos\theta$ and $\sin(-\theta) = -\sin\theta$.

::: example ex:polar-not-polar
The expression $-2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$ has the negative factor $-2$. The turn through $\pi$ changes both signs, so it is $2\left(\cos\frac{7\pi}{6} + i\sin\frac{7\pi}{6}\right)$. With the principal argument it is $2\left(\cos\left(-\frac{5\pi}{6}\right) + i\sin\left(-\frac{5\pi}{6}\right)\right)$.

The expression $3\left(\cos\frac{\pi}{5} - i\sin\frac{\pi}{5}\right)$ has a minus sign. It is $3\left(\cos\left(-\frac{\pi}{5}\right) + i\sin\left(-\frac{\pi}{5}\right)\right)$.
:::

The second example is a conjugate. If $z = r(\cos\theta + i\sin\theta)$, then
$$ \overline{z} = r(\cos\theta - i\sin\theta) = r\big(\cos(-\theta) + i\sin(-\theta)\big). $$ {#eq:polar-conjugate}
The reflection in the real axis keeps the modulus and changes the sign of the argument, as in Chapter 7. In the same way $-z = r\big(\cos(\theta + \pi) + i\sin(\theta + \pi)\big)$: the opposite number is the half turn of $z$.

For principal arguments, $\arg \overline{z} = -\arg z$ for all $z$ that are not negative real numbers. For a negative real number $z$, $\overline{z} = z$, and $\arg \overline{z} = \pi$, not $-\pi$.

::: check chk:polar-form
1. Write $1 + i$, $-3$ and $-2i$ in polar form with the principal argument.
2. Write $6\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)$ in the form $a + bi$.
3. Is $3\left(\cos\frac{\pi}{4} - i\sin\frac{\pi}{4}\right)$ a polar form? If not, rewrite it.
4. Let $z = 2\left(\cos\frac{\pi}{5} + i\sin\frac{\pi}{5}\right)$. Give polar forms of $\overline{z}$ and $-z$.
:::
