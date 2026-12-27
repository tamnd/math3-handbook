---
title: Double angles
---

The addition formulas hold for all angles $a$ and $b$, also when $b = a$. Then $a + b = 2a$, and the formulas for $\sin(a + b)$ and $\cos(a + b)$ become formulas for $\sin 2a$ and $\cos 2a$.

## The formulas

::: theorem thm:dha-double (The double angle formulas)
For every angle $a$,
$$ \sin 2a = 2\sin a \cos a , \qquad \cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a . $$ {#eq:dha-double}
If $\tan a$ and $\tan 2a$ both exist, then
$$ \tan 2a = \frac{2\tan a}{1 - \tan^2 a} . $$ {#eq:dha-tan-double}
:::

::: proof
Put $b = a$ in @eq:afm-addition:
$$ \begin{gathered} \sin 2a = \sin a \cos a + \cos a \sin a = 2\sin a \cos a , \\ \cos 2a = \cos a \cos a - \sin a \sin a = \cos^2 a - \sin^2 a . \end{gathered} $$
Replace $\sin^2 a$ by $1 - \cos^2 a$ to get $2\cos^2 a - 1$, or replace $\cos^2 a$ by $1 - \sin^2 a$ to get $1 - 2\sin^2 a$. For the tangent, put $b = a$ in the formula for $\tan(a + b)$ of @thm:afm-tangent.
:::

These are the **double angle formulas**. The opening of the chapter proved the first one with areas, but only for $0 < 2a < \pi$. The proof here holds for every angle, also for negative angles and for angles larger than a full turn.

The cosine of a double angle has three forms. Choose the form that fits the data. If you know only $\cos a$, use $2\cos^2 a - 1$. If you know only $\sin a$, use $1 - 2\sin^2 a$. You do not need the other function, and you do not need its sign.

::: example ex:dha-from-sine (From the sine to the double angle)
Let $\sin a = \frac35$ with $\frac{\pi}{2} < a < \pi$. Find $\sin 2a$, $\cos 2a$ and $\tan 2a$.

The angle $a$ is in the second quarter, so $\cos a < 0$ and $\cos a = -\sqrt{1 - \frac{9}{25}} = -\frac45$. Then
$$ \sin 2a = 2 \cdot \frac35 \cdot \left(-\frac45\right) = -\frac{24}{25} , \qquad \cos 2a = 1 - 2 \cdot \frac{9}{25} = \frac{7}{25} , \qquad \tan 2a = \frac{\sin 2a}{\cos 2a} = -\frac{24}{7} . $$
Check the signs: $\pi < 2a < 2\pi$, so $\sin 2a$ must be negative. Check with the third formula: $\tan a = -\frac34$, and $\frac{2 \cdot (-3/4)}{1 - 9/16} = \frac{-3/2}{7/16} = -\frac{24}{7}$.
:::

::: example ex:dha-square-sum (A square of a sum)
For every $x$,
$$ (\sin x + \cos x)^2 = \sin^2 x + 2\sin x \cos x + \cos^2 x = 1 + \sin 2x . $$
So if $\sin x + \cos x = \frac12$, then $1 + \sin 2x = \frac14$ and $\sin 2x = -\frac34$. We found $\sin 2x$ without finding $x$.
:::

::: example ex:dha-four (The cosine of four times an angle)
Write $c = \cos a$. Use the double angle formula twice:
$$ \cos 4a = 2\cos^2 2a - 1 = 2\left(2c^2 - 1\right)^2 - 1 = 8c^4 - 8c^2 + 1 . $$
Test with $a = 60^\circ$: then $c = \frac12$ and $8 \cdot \frac{1}{16} - 8 \cdot \frac14 + 1 = -\frac12$, which is $\cos 240^\circ$.
:::

In the same way, $\cos na$ is a polynomial in $\cos a$ for every whole number $n$. Section 3 finds the polynomial for $n = 3$.

::: pitfall pit:dha-double (Doubling the angle)
The rules $\sin 2x = 2\sin x$ and $\cos 2x = 2\cos x$ are false. Test with $x = 90^\circ$: $\sin 180^\circ = 0$, but $2\sin 90^\circ = 2$. The factor 2 goes in front of the product $\sin x \cos x$, not in front of $\sin x$.
:::

::: check chk:dha-double
1. Let $\cos a = \frac{5}{13}$ with $0 < a < \frac{\pi}{2}$. Find $\sin 2a$ and $\cos 2a$.
2. Find the values of $2\sin 75^\circ \cos 75^\circ$ and $\cos^2 15^\circ - \sin^2 15^\circ$.
3. Show that $(\cos x - \sin x)(\cos x + \sin x) = \cos 2x$ for every $x$.
:::
