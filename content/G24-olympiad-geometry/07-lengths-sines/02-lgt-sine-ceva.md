---
title: Ceva in sines
---

Ceva's theorem tests three cevians with three ratios of lengths. The ratio lemma writes each ratio with two sines and two sides. In the product of the three ratios the sides cancel, and only the sines stay.

## The theorem

::: theorem thm:lgt-sine-ceva (Ceva's theorem in sines) {lean="none: G24 writes no Lean; the proof is the ratio lemma three times"}
Let $D$, $E$, $F$ be points inside the sides $BC$, $CA$, $AB$ of the triangle $ABC$. The cevians $AD$, $BE$, $CF$ pass through one point exactly when
$$ \frac{\sin \angle BAD}{\sin \angle DAC} \cdot \frac{\sin \angle CBE}{\sin \angle EBA} \cdot \frac{\sin \angle ACF}{\sin \angle FCB} = 1 . $$ {#eq:lgt-sine-ceva}
:::

This is *Ceva's theorem in sines*. The angles run around the triangle as the ratios of @eq:cev-ceva do: at each vertex, first the angle on the side of the next vertex.

::: proof
Write $a$, $b$, $c$ for the sides. By @lem:lgt-ratio,
$$ \frac{\lvert BD \rvert}{\lvert DC \rvert} = \frac{c \sin \angle BAD}{b \sin \angle DAC} , \quad \frac{\lvert CE \rvert}{\lvert EA \rvert} = \frac{a \sin \angle CBE}{c \sin \angle EBA} , \quad \frac{\lvert AF \rvert}{\lvert FB \rvert} = \frac{b \sin \angle ACF}{a \sin \angle FCB} . $$
In the product the factors $a$, $b$, $c$ cancel, so the product of the three ratios is the left side of @eq:lgt-sine-ceva. The feet are inside the sides, so each directed ratio is positive and equal to its ratio of lengths (@prop:rax-signed-ratio). By @thm:cev-ceva the product is $1$ exactly when the cevians pass through one point or are parallel. Three parallel cevians have exactly one foot inside its side (@ex:cev-positions), and here all three are inside. So the cevians are not parallel.
:::

For a point $P$ inside the triangle, the cevians through $P$ have their feet inside the sides (@ex:cev-positions). So @eq:lgt-sine-ceva holds with $\angle BAP$, $\angle PAC$, $\angle CBP$, $\angle PBA$, $\angle ACP$, $\angle PCB$. Now let $P$ lie outside the triangle and off the side lines, and let its three cevians have feet. Then two feet lie outside the sides, and two minus signs cancel. So the equation holds also then. For feet outside the sides the converse is false. A product $1$ of sines can come from a product $-1$ of directed ratios, as for three points on a line by Menelaus's theorem. For feet outside the sides, test the directed ratios with @thm:cev-ceva.

## One equation, one angle

In the opening problem, @eq:lgt-sine-ceva gives an equation for $x$. We need to know that a solution is the only one. Subtract the first line of @eq:afm-addition from the second. This gives the product formula of @exr:afm-products
$$ 2 \sin a \sin b = \cos(a - b) - \cos(a + b) . $$ {#eq:lgt-product}

::: lemma lem:lgt-one-angle (One equation in one angle) {lean="none: G24 writes no Lean; the proof is the product formula"}
Let $0^\circ < \varphi < 180^\circ$. On the interval $0^\circ < x < \varphi$ the function $f(x) = \sin x / \sin(\varphi - x)$ is increasing. So for every number $k$ the equation $f(x) = k$ has at most one solution there.
:::

::: proof
Let $0^\circ < x < y < \varphi$. The angles $x$, $y$, $\varphi - x$, $\varphi - y$ lie between $0^\circ$ and $180^\circ$, so their sines are positive. Then $f(y) - f(x)$ has the positive denominator $\sin(\varphi - y) \sin(\varphi - x)$ and the numerator $N = \sin y \sin(\varphi - x) - \sin x \sin(\varphi - y)$. By @eq:lgt-product,
$$ \begin{aligned} 2N &= \bigl( \cos(\varphi - x - y) - \cos(\varphi - x + y) \bigr) - \bigl( \cos(\varphi - x - y) - \cos(\varphi + x - y) \bigr) \\ &= 2 \sin \varphi \sin(y - x) , \end{aligned} $$
where the last step is @eq:lgt-product with $a = \varphi$ and $b = y - x$. Here $\sin \varphi > 0$ and $\sin(y - x) > 0$, so $N > 0$ and $f(y) > f(x)$.
:::

::: example ex:lgt-opening (The opening problem)
Solve the opening problem: find $x = \angle PBC$.
:::

*How the figure leads to the idea.* In @fig:lgt-opening four of the six angles at the vertices are given, and the other two are $x$ and $y = 80^\circ - x$. Ceva's theorem in sines is one equation in $x$. We guess its solution from a table of sines, and the lemma proves that the guess is the only one.

::: proof
The point $P$ is inside, so by @thm:lgt-sine-ceva,
$$ \frac{\sin 10^\circ}{\sin 40^\circ} \cdot \frac{\sin x}{\sin 20^\circ} \cdot \frac{\sin 30^\circ}{\sin(80^\circ - x)} = 1 , \qquad \text{so} \qquad \frac{\sin x}{\sin(80^\circ - x)} = \frac{\sin 40^\circ \sin 20^\circ}{\sin 10^\circ \sin 30^\circ} . $$
We show that $x = 60^\circ$ is a solution, that is, $\sin 40^\circ \sin^2 20^\circ = \sin 10^\circ \sin 30^\circ \sin 60^\circ$. By @eq:lgt-product, $2 \sin 20^\circ \sin 40^\circ = \cos 20^\circ - \tfrac12$. Multiply by $\sin 20^\circ$ and use @thm:dha-double:
$$ \begin{aligned} 2 \sin 40^\circ \sin^2 20^\circ &= \tfrac12 \sin 40^\circ - \tfrac12 \sin 20^\circ \\ &= \tfrac12 \bigl( \sin(30^\circ + 10^\circ) - \sin(30^\circ - 10^\circ) \bigr) = \cos 30^\circ \sin 10^\circ . \end{aligned} $$
The last step is @eq:afm-addition. As $\cos 30^\circ = \sin 60^\circ$ and $\tfrac12 = \sin 30^\circ$, this is the identity. By @lem:lgt-one-angle with $\varphi = 80^\circ$ there is no other solution. So $\angle PBC = 60^\circ$ and $\angle PCB = 20^\circ$.
:::

The triangle has the angles $50^\circ$, $80^\circ$ and $50^\circ$, so $\lvert BA \rvert = \lvert BC \rvert$. The proof in sines needs no extra point, only an identity of sines.

::: check chk:lgt-sine-ceva
1. The triangle $ABC$ is acute. Use @thm:lgt-sine-ceva to prove that its altitudes meet at one point.
2. A point $P$ inside $ABC$ has $\angle PAB = \angle PBC = \angle PCA = \theta$. Show that $\sin^3 \theta = \sin(A - \theta) \sin(B - \theta) \sin(C - \theta)$.
3. Where does the proof of @lem:lgt-one-angle use $\varphi < 180^\circ$?
:::
