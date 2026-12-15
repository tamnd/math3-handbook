---
title: The tangent of a sum and the angle between two lines
---

In Chapter 2 a construction gave $\tan 15^\circ = 2 - \sqrt3$. Can we get this number by a computation? We need a rule for the tangent of a difference. It comes from the formulas of the sine and the cosine, since $\tan x = \frac{\sin x}{\cos x}$.

## The formula

::: theorem thm:afm-tangent (The tangent of a sum and of a difference)
Let $a$ and $b$ be angles such that $\tan a$, $\tan b$ and $\tan(a + b)$ exist. Then $1 - \tan a \tan b \ne 0$ and
$$ \tan(a + b) = \frac{\tan a + \tan b}{1 - \tan a \tan b} . $$ {#eq:afm-tan-sum}
If $\tan a$, $\tan b$ and $\tan(a - b)$ exist, then $1 + \tan a \tan b \ne 0$ and
$$ \tan(a - b) = \frac{\tan a - \tan b}{1 + \tan a \tan b} . $$ {#eq:afm-tan-difference}
:::

::: proof
The tangents exist, so $\cos a \ne 0$, $\cos b \ne 0$ and $\cos(a + b) \ne 0$. By @thm:afm-addition,
$$ \tan(a + b) = \frac{\sin a \cos b + \cos a \sin b}{\cos a \cos b - \sin a \sin b} . $$
Divide the numerator and the denominator by $\cos a \cos b$, which is not 0:
$$ \tan(a + b) = \frac{\frac{\sin a}{\cos a} + \frac{\sin b}{\cos b}}{1 - \frac{\sin a}{\cos a} \cdot \frac{\sin b}{\cos b}} = \frac{\tan a + \tan b}{1 - \tan a \tan b} . $$
The new denominator is $\frac{\cos(a + b)}{\cos a \cos b}$, which is not 0. The second formula is the first one with $-b$ in place of $b$, since $\tan(-b) = \frac{\sin(-b)}{\cos(-b)} = -\tan b$.
:::

::: example ex:afm-tan-15 (The tangent of $15^\circ$ again)
With $\tan 45^\circ = 1$ and $\tan 30^\circ = \frac{1}{\sqrt3}$, @eq:afm-tan-difference gives
$$ \tan 15^\circ = \frac{1 - \frac{1}{\sqrt3}}{1 + \frac{1}{\sqrt3}} = \frac{\sqrt3 - 1}{\sqrt3 + 1} = \frac{(\sqrt3 - 1)^2}{3 - 1} = \frac{4 - 2\sqrt3}{2} = 2 - \sqrt3 . $$
This is the value of Chapter 2.
:::

When $\tan a \tan b = 1$, the formula has the denominator 0. Then $\cos(a + b) = 0$, so $\tan(a + b)$ does not exist. For example, $\tan 30^\circ \tan 60^\circ = \frac{1}{\sqrt3} \cdot \sqrt3 = 1$, and $30^\circ + 60^\circ = 90^\circ$.

## The angle between two lines

By Chapter 5, a line that makes the angle $\theta$ with the positive $x$-axis has the slope $m = \tan\theta$. We take $\theta$ between $-90^\circ$ and $90^\circ$; a vertical line has no slope. Two lines that are not parallel meet, and they make two pairs of angles. The two angles add up to $180^\circ$, so one of them is at most $90^\circ$. We call this one the **angle between the two lines**. @fig:afm-lines shows an example.

::: figure fig:afm-lines {fig=s19-afm-lines width=0.75}
The line $y = 3x$ makes the angle $\theta_1$ with the $x$-axis, and the line $y = \frac12 x$ makes the angle $\theta_2$. The angle between the lines is $\theta_1 - \theta_2 = 45^\circ$.
:::

::: proposition prop:afm-angle-lines (The angle between two lines)
Let two lines have the slopes $m_1$ and $m_2$, with $m_1 m_2 \ne -1$ and $m_1 \ne m_2$. Then the angle $\varphi$ between them satisfies
$$ \tan\varphi = \left| \frac{m_1 - m_2}{1 + m_1 m_2} \right| . $$ {#eq:afm-angle-lines}
:::

::: proof
Let the lines make the angles $\theta_1$ and $\theta_2$ with the $x$-axis, so $m_1 = \tan\theta_1$ and $m_2 = \tan\theta_2$. A slide does not change angles, so we may move both lines through the origin, as in @fig:afm-lines. The angle from the second line to the first is $\theta_1 - \theta_2$, and by @eq:afm-tan-difference
$$ \tan(\theta_1 - \theta_2) = \frac{m_1 - m_2}{1 + m_1 m_2} . $$
The angle $\theta_1 - \theta_2$ lies between $-180^\circ$ and $180^\circ$. The angles between the lines are $|\theta_1 - \theta_2|$ and $180^\circ - |\theta_1 - \theta_2|$. Their tangents are $\pm\tan(\theta_1 - \theta_2)$, since $\tan(-x) = -\tan x$ and $\tan(180^\circ - x) = -\tan x$. The angle $\varphi$ that is at most $90^\circ$ has a tangent at least 0. So $\tan\varphi$ is the absolute value.
:::

::: example ex:afm-two-lines (Two lines at $45^\circ$)
The lines $y = 3x$ and $y = \frac12 x$ of @fig:afm-lines have $\tan\varphi = \left| \frac{3 - \frac12}{1 + \frac32} \right| = 1$. So the angle between them is $45^\circ$.
:::

What happens when $m_1 m_2 = -1$? Then the formula has the denominator 0, and $\tan\varphi$ does not exist. So $\varphi = 90^\circ$: the lines are perpendicular. This is the rule of S14 (@thm:ppl-perp), now with a new proof.

::: pitfall pit:afm-tan-sum (The tangent of a sum)
The rule $\tan(a + b) = \tan a + \tan b$ is false. For $a = b = 30^\circ$ the left side is $\tan 60^\circ = \sqrt3 \approx 1.73$, and the right side is $\frac{2}{\sqrt3} \approx 1.15$. The denominator $1 - \tan a \tan b$ is the part that people forget.
:::

::: check chk:afm-tangent
1. Find $\tan 75^\circ$ exactly from $75^\circ = 45^\circ + 30^\circ$.
2. Let $\tan a = 2$ and $\tan b = 3$. Find $\tan(a + b)$. If $a$ and $b$ are acute, what is $a + b$?
3. Find the angle between the lines $y = 2x + 1$ and $y = -3x + 4$.
:::
