---
title: Sums of cosines and sines
---

How much is $\cos\theta + \cos 2\theta + \dots + \cos 10\theta$? With real numbers only, this sum is difficult. With complex numbers it is the real part of a geometric series, and we know how to add a geometric series.

## A geometric series

Let $z = \cos\theta + i\sin\theta$ with $z \ne 1$. For a positive integer $n$,
$$ 1 + z + z^2 + \dots + z^{n - 1} = \frac{z^n - 1}{z - 1}. $$ {#eq:moivre-geometric}
To check this, multiply both sides by $z - 1$. By @thm:moivre-formula, the left side is
$$ \sum_{k = 0}^{n - 1} \cos k\theta + i \sum_{k = 0}^{n - 1} \sin k\theta. $$
So the two sums we want are the real part and the imaginary part of the right side of @eq:moivre-geometric. To find these parts, we write the numerator and the denominator in polar form. The next lemma does this.

::: lemma lem:moivre-half-angle (Half angles)
For every real $\varphi$,
$$ 1 - (\cos\varphi + i\sin\varphi) = -2i\sin\frac{\varphi}{2}\left(\cos\frac{\varphi}{2} + i\sin\frac{\varphi}{2}\right). $$
:::

::: proof
Let $u = \cos\frac{\varphi}{2} + i\sin\frac{\varphi}{2}$. By @thm:moivre-formula, $u^2 = \cos\varphi + i\sin\varphi$, and by @prop:moivre-z-plus-inverse, $u^{-1} - u = -2i\sin\frac{\varphi}{2}$. So
$$ 1 - u^2 = u(u^{-1} - u) = -2i\sin\frac{\varphi}{2} \cdot u. $$
:::

::: lean lem:moivre-half-angle
:::

## The sum formula

::: theorem thm:moivre-cos-sum (Sums of cosines and sines)
Let $\theta$ be a real number that is not a multiple of $2\pi$, and let $n$ be a positive integer. Then
$$ \sum_{k = 0}^{n - 1} \cos k\theta = \frac{\sin(n\theta/2)}{\sin(\theta/2)} \cos\frac{(n - 1)\theta}{2}, \qquad \sum_{k = 0}^{n - 1} \sin k\theta = \frac{\sin(n\theta/2)}{\sin(\theta/2)} \sin\frac{(n - 1)\theta}{2}. $$ {#eq:moivre-cos-sum}
:::

::: proof
Let $z = \cos\theta + i\sin\theta$. Since $\theta$ is not a multiple of $2\pi$, $z \ne 1$ and $\sin(\theta/2) \ne 0$. Write $\operatorname{cis}\varphi$ for $\cos\varphi + i\sin\varphi$ in this proof. By @thm:moivre-formula, $z^n = \operatorname{cis} n\theta$. By @lem:moivre-half-angle with $\varphi = n\theta$ and with $\varphi = \theta$,
$$ \frac{z^n - 1}{z - 1} = \frac{1 - z^n}{1 - z} = \frac{-2i\sin(n\theta/2)\operatorname{cis}(n\theta/2)}{-2i\sin(\theta/2)\operatorname{cis}(\theta/2)} = \frac{\sin(n\theta/2)}{\sin(\theta/2)} \operatorname{cis}\frac{(n - 1)\theta}{2}. $$
In the last step we used @prop:polar-quotient. The real part and the imaginary part of this number are the two right sides of @eq:moivre-cos-sum. By @eq:moivre-geometric they are equal to the two sums.
:::

::: lean thm:moivre-cos-sum
:::

::: example ex:moivre-sum-30
Let $n = 6$ and $\theta = \pi/6$. Then $n\theta/2 = \pi/2$ and $(n - 1)\theta/2 = 5\pi/12$. So
$$ \sum_{k = 0}^{5} \cos\frac{k\pi}{6} = \frac{\cos(5\pi/12)}{\sin(\pi/12)} = 1, \qquad \sum_{k = 0}^{5} \sin\frac{k\pi}{6} = \frac{\sin(5\pi/12)}{\sin(\pi/12)} = 2 + \sqrt{3}. $$
The first value is $1$ since $\cos 75^\circ = \sin 15^\circ$. For the second, $\sin 75^\circ/\sin 15^\circ = \cot 15^\circ = 2 + \sqrt{3}$. Check the first sum directly: $1 + \frac{\sqrt{3}}{2} + \frac{1}{2} + 0 - \frac{1}{2} - \frac{\sqrt{3}}{2} = 1$.
:::

@fig:moivre-sum-arc shows the geometry. The arrows $1, z, \dots, z^{n - 1}$ have length $1$, and each one turns $\theta$ further. Put head to tail, they follow a regular polygon. The partial sums are $\frac{1 - z^k}{1 - z} = \frac{1}{1 - z} - \frac{z^k}{1 - z}$, so they all have the distance $\frac{1}{|1 - z|}$ from the point $\frac{1}{1 - z}$. The sum is the chord from $0$ to the last end.

::: figure fig:moivre-sum-arc {fig=s23-moivre-sum-arc width=0.95}
The sum $1 + z + \dots + z^5$ for $z = \cos 30^\circ + i\sin 30^\circ$. (a) The six unit arrows head to tail, each turned $30^\circ$ from the one before. (b) Their ends lie on a circle with centre $\frac{1}{1 - z}$. (c) The sum is the chord from $0$ to the last end, of length $1/\sin 15^\circ$.
:::

## A full turn

::: corollary cor:moivre-full-turn (A full turn)
Let $n \ge 2$ and $\theta = 2\pi/n$. Then
$$ \sum_{k = 0}^{n - 1} \cos\frac{2\pi k}{n} = 0 \quad\text{and}\quad \sum_{k = 0}^{n - 1} \sin\frac{2\pi k}{n} = 0. $$
:::

::: proof
Here $\theta$ is not a multiple of $2\pi$, and $\sin(n\theta/2) = \sin\pi = 0$. So both sums in @eq:moivre-cos-sum are $0$.
:::

::: lean cor:moivre-full-turn
:::

In the picture, the $n$ arrows turn a full turn in total, so they close up into a regular polygon with $n$ sides and come back to $0$ (@fig:moivre-closed-polygon). This is also a statement about forces: $n$ equal forces in the directions of a regular polygon are in balance.

::: figure fig:moivre-closed-polygon {fig=s23-moivre-closed-polygon width=0.8}
For $\theta = 2\pi/n$ the arrows $1, z, \dots, z^{n - 1}$ head to tail close up into a regular polygon, so their sum is $0$. (a) $n = 5$. (b) $n = 8$.
:::

::: check chk:moivre-sums
1. Compute $1 + i + i^2 + \dots + i^7$.
2. Use @cor:moivre-full-turn with $n = 5$ to show $\cos 72^\circ + \cos 144^\circ = -\frac{1}{2}$.
3. Why does @thm:moivre-cos-sum exclude $\theta = 2\pi$? What are the two sums for $\theta = 2\pi$?
:::
