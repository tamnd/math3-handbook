---
title: "Slopes of exponentials and of the sine"
---

We return to the question of the chapter: how steep is the graph of $y = 2^x$ at $(0, 1)$? The secant to the point at $h$ has the slope $\frac{2^h - 1}{h}$. No algebra cancels the $h$ here, so we start with a table from both sides.

| $h$ | 1 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|
| $\frac{2^h - 1}{h}$ | 1 | 0.7177 | 0.6956 | 0.6934 |
| $\frac{2^{-h} - 1}{-h}$ | 0.5 | 0.6697 | 0.6908 | 0.6929 |

The slopes from the right come down and the slopes from the left climb up, and both settle near $0.693$. In S18, @prop:logd-slope proved that one row of chords gives the number $\ln 2 = 0.693\,147\ldots$ To prove that every sequence of steps gives it, we first treat the base $e$.

## The slope of e to the x

The chords of @prop:enum-chord in S18 come from the two rows $\left(1 + \frac1k\right)^k$ and $\left(1 + \frac1k\right)^{k+1}$, which tend to $e$ by @prop:sql-e-limit. They give the bounds $1 < \frac{e^h - 1}{h} < \frac{1}{1 - h}$ for the steps $h = \frac1k$. Other steps lie between two of these.

::: lemma lem:sec-exp-bounds (Bounds for the chords of e to the x)
Let $0 < |h| \le \frac12$, and let $k$ be the whole number with $k \le \frac{1}{|h|} < k + 1$. Then $k \ge 2$ and
$$ \frac{k - 1}{k + 1} < \frac{e^h - 1}{h} < \frac{k + 1}{k - 1}. $$
:::

::: proof
Since $\frac{1}{|h|} \ge 2$, we have $k \ge 2$, and $\frac{1}{k + 1} < |h| \le \frac1k$. First let $h > 0$. By the rule of order @prop:rexp-order-real, $e^{1/(k+1)} < e^h \le e^{1/k}$. @prop:enum-chord with the steps $\frac{1}{k + 1}$ and $\frac1k$ gives
$$ 1 + \frac{1}{k + 1} < e^h < \frac{1}{1 - \frac1k} = \frac{k}{k - 1}, \qquad \text{so} \qquad \frac{1}{k + 1} < e^h - 1 < \frac{1}{k - 1}. $$
Divide by $h$, and use $k \le \frac1h < k + 1$: the quotient lies between $\frac{k}{k + 1}$ and $\frac{k + 1}{k - 1}$, and $\frac{k}{k + 1} > \frac{k - 1}{k + 1}$.

Now let $h = -u$ with $u > 0$. Then
$$ \frac{e^{-u} - 1}{-u} = \frac{1 - e^{-u}}{u} = e^{-u} \cdot \frac{e^u - 1}{u}. $$
The first case gives $\frac{k}{k + 1} < \frac{e^u - 1}{u} < \frac{k + 1}{k - 1}$ and $1 < e^u < \frac{k}{k - 1}$, so $\frac{k - 1}{k} < e^{-u} < 1$. Multiply the two bounds: $\frac{k - 1}{k} \cdot \frac{k}{k + 1} = \frac{k - 1}{k + 1}$ below and $\frac{k + 1}{k - 1}$ above.
:::

::: theorem thm:sec-exp (The slope of e to the x)
The graph of $y = e^x$ has the slope $e^a$ at the point $(a, e^a)$. In particular, its slope at $(0, 1)$ is 1.
:::

::: proof
First let $a = 0$, and let $h_n \ne 0$ with $h_n \to 0$. From some index on, $|h_n| \le \frac12$. Let $k_n$ be the whole number of @lem:sec-exp-bounds. Then $k_n + 1 > \frac{1}{|h_n|}$, and $\frac{1}{|h_n|} \to \infty$ by @prop:sql-reciprocal, so $k_n \to \infty$. The bounds of the lemma are
$$ \frac{k_n - 1}{k_n + 1} = 1 - \frac{2}{k_n + 1} \qquad \text{and} \qquad \frac{k_n + 1}{k_n - 1} = 1 + \frac{2}{k_n - 1}, $$
and both tend to 1. The squeeze @thm:sql-squeeze gives $\frac{e^{h_n} - 1}{h_n} \to 1$.

For any $a$, the laws of exponents give $e^{a + h} - e^a = e^a\left(e^h - 1\right)$. So the secant slope at $a$ is $e^a$ times the secant slope at 0, and it tends to $e^a \cdot 1$ by the rule for multiples.
:::

So the graph of $e^x$ is as steep at each point as it is high. Other bases follow with the natural logarithm.

::: corollary cor:sec-base (The slope of b to the x)
Let $b > 0$. The graph of $y = b^x$ has the slope $(\ln b)\, b^a$ at the point $(a, b^a)$. For $b = 2$ the slope at $(0, 1)$ is $\ln 2 = 0.693\,147\ldots$
:::

::: proof
Let $c = \ln b$, so $b = e^c$ and $b^x = e^{cx}$. If $c = 0$, then $b = 1$, the function is constant, and its slope is $0 = (\ln 1) \cdot 1$. Let $c \ne 0$, and let $h_n \ne 0$ with $h_n \to 0$. Put $u_n = c h_n$, which is nonzero and tends to 0. Then
$$ \frac{b^{h_n} - 1}{h_n} = c \cdot \frac{e^{u_n} - 1}{u_n} \to c \cdot 1 = c $$
by @thm:sec-exp. At a point $a$, the factor $b^a$ comes out as in the proof of the theorem.
:::

This answers the question at the start of the chapter. The graph of $2^x$ has the slope $\ln 2 \approx 0.693$ at $(0, 1)$, and its tangent there is $y = 1 + 0.693\,147\ldots \cdot x$. @fig:sec-exp-slopes plots the secant slopes of three exponentials against the step. Each curve has a hole at $h = 0$, and the height of the hole is the slope: $\ln 2$, 1 and $\ln 3$.

::: figure fig:sec-exp-slopes {fig=s24-sec-exp-slopes width=0.8}
The secant slopes $\frac{b^h - 1}{h}$ at $(0, 1)$ against the step $h$, for $b = 2$, $e$ and $3$. Each curve has a hole at $h = 0$, at the heights $\ln 2 = 0.693$, $1$ and $\ln 3 = 1.099$.
:::

## The slope of the sine

For the sine at 0 the secant slope is $\frac{\sin h - 0}{h} = \frac{\sin h}{h}$, the quotient of @thm:nfo-sinc. For the cosine at 0 it is $\frac{\cos h - 1}{h}$.

::: lemma lem:sec-sin-zero (Sine and cosine at 0)
Let $h_n \ne 0$ with $h_n \to 0$. Then $\frac{\sin h_n}{h_n} \to 1$ and $\frac{\cos h_n - 1}{h_n} \to 0$.
:::

::: proof
From some index on, $|h_n| < \frac{\pi}{2}$, and @thm:nfo-sinc gives $\cos h_n < \frac{\sin h_n}{h_n} < 1$. By @prop:sql-inside, $\cos h_n \to \cos 0 = 1$, and the squeeze gives the first limit. For the second, the double angle formula $\cos 2v = 1 - 2\sin^2 v$ with $v = \frac{h}{2}$ gives
$$ \frac{\cos h - 1}{h} = \frac{-2\sin^2 \frac{h}{2}}{h} = -\sin\frac{h}{2} \cdot \frac{\sin \frac{h}{2}}{\frac{h}{2}}. $$
With $h = h_n$, the first factor tends to $\sin 0 = 0$ by @prop:sql-inside. The second tends to 1 by the first part, used with the steps $\frac{h_n}{2} \to 0$. The product tends to 0.
:::

::: theorem thm:sec-sin (The slopes of sine and cosine)
At $x = a$, the graph of $y = \sin x$ has the slope $\cos a$, and the graph of $y = \cos x$ has the slope $-\sin a$.
:::

::: proof
By the [[addition-formulas|addition formula]], $\sin(a + h) = \sin a \cos h + \cos a \sin h$. So
$$ \frac{\sin(a + h) - \sin a}{h} = \sin a \cdot \frac{\cos h - 1}{h} + \cos a \cdot \frac{\sin h}{h}. $$
For steps $h_n \to 0$, @lem:sec-sin-zero and @thm:sql-rules give the limit $\sin a \cdot 0 + \cos a \cdot 1 = \cos a$. In the same way $\cos(a + h) = \cos a \cos h - \sin a \sin h$ gives
$$ \frac{\cos(a + h) - \cos a}{h} = \cos a \cdot \frac{\cos h - 1}{h} - \sin a \cdot \frac{\sin h}{h} \to -\sin a. $$
:::

@fig:sec-sin-slopes shows the tangents of the sine at five points. At $0$ and $2\pi$ the slope is $\cos 0 = 1$, and the tangent is the line $y = x$ near the origin. At $\frac{\pi}{2}$ and $\frac{3\pi}{2}$ the slope is 0, and at $\pi$ it is $-1$.

::: figure fig:sec-sin-slopes {fig=s24-sec-sin-slopes width=0.9}
The graph of $y = \sin x$ for $0 \le x \le 2\pi$, with short tangent lines at $x = 0$, $\frac{\pi}{2}$, $\pi$, $\frac{3\pi}{2}$ and $2\pi$. Their slopes are $1$, $0$, $-1$, $0$ and $1$, the values of $\cos x$ there.
:::

::: pitfall pit:sec-degrees (The slope of the sine needs radians)
If $x$ is measured in degrees, the function is $\sin\left(\frac{\pi x}{180}\right)$ in radians, and its slope at 0 is $\frac{\pi}{180} \approx 0.017\,45$, not 1. A calculator in degrees gives $\frac{\sin 1^\circ}{1} = 0.017\,45$. The neat results $\sin \to \cos$ and $\cos \to -\sin$ hold only in radians, and this is why calculus measures angles in radians.
:::

::: check chk:sec-exp-sin
1. Find the slope of $y = e^x$ at $x = 2$ and at $x = \ln 5$.
2. Find the slope of $y = 3^x$ at $(0, 1)$ to three decimals, and of $y = \left(\frac12\right)^x$ at $(0, 1)$.
3. Find the tangent line of $y = \sin x$ at $(\pi, 0)$ and of $y = \cos x$ at $\left(\frac{\pi}{2}, 0\right)$.
4. At which points of $[0, 2\pi]$ does the graph of $\cos x$ have the slope $-1$?
:::
