---
title: Trisecting the angle
---

An angle $\theta$ is given by three points: the vertex 0, the point 1 on one side, and the point $e^{i\theta}$ on the other. The angle is constructible when $e^{i\theta}$ is a constructible number. Since $e^{i\theta} = \cos\theta + i\sin\theta$ and $\sin\theta = \pm\sqrt{1 - \cos^2\theta}$, this happens exactly when $\cos\theta$ is constructible (@prop:rcc-coordinates).

## The triple-angle formula

Expand $(\cos\theta + i\sin\theta)^3 = \cos 3\theta + i\sin 3\theta$ and take real parts. With $c = \cos\theta$ and $\sin^2\theta = 1 - c^2$,
$$ \cos 3\theta = c^3 - 3c\sin^2\theta = 4c^3 - 3c . $$ {#eq:rcc-triple}
So to trisect an angle $3\theta$ is to solve the cubic $4c^3 - 3c = \cos 3\theta$ for $c = \cos\theta$. For $3\theta = 90^\circ$ the cubic is $4c^3 - 3c = 0$, with the root $c = \cos 30^\circ = \sqrt 3/2$. For $3\theta = 60^\circ$ it is $4c^3 - 3c = \frac12$.

::: proposition prop:rcc-cos20 (The cosine of 20 degrees)
The number $x = 2\cos 20^\circ$ is a root of $x^3 - 3x - 1$, and this polynomial is irreducible over $\mathbb{Q}$. So $\cos 20^\circ$ has degree 3 over $\mathbb{Q}$.
:::

::: proof
Put $\theta = 20^\circ$ in @eq:rcc-triple: $4c^3 - 3c = \cos 60^\circ = \frac12$. Multiply by 2 and write $x = 2c$; then $x^3 - 3x - 1 = 0$. A rational root of this monic polynomial is an integer dividing 1. But $1 - 3 - 1 = -3$ and $-1 + 3 - 1 = 1$, so there is none, and the cubic is irreducible by @thm:irrt-degree-three. Since $\mathbb{Q}(\cos 20^\circ) = \mathbb{Q}(x)$, both have degree 3.
:::

::: lean prop:rcc-cos20
:::

The three roots of $x^3 - 3x - 1$ are $2\cos 20^\circ$, $2\cos 140^\circ$ and $2\cos 260^\circ$, since each of these angles has triple $60^\circ$ up to a multiple of $360^\circ$. @fig:rcc-trisect shows the angle and the cubic.

::: figure fig:rcc-trisect {fig=a5-rcc-trisect width=0.95}
Left: the angle of $60^\circ$ at 0, with the point $e^{i\pi/3}$ on the unit circle, and its third, $20^\circ$, with $e^{i\pi/9}$. Right: the graph of $x^3 - 3x - 1$ with its three real roots $2\cos 20^\circ \approx 1.879$, $2\cos 140^\circ \approx -1.532$ and $2\cos 260^\circ \approx -0.347$. None of them is rational, so all have degree 3.
:::

::: theorem thm:rcc-trisection (The angle of 60 degrees cannot be trisected) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
The angle of $60^\circ$ is constructible, but the angle of $20^\circ$ is not. So no construction with ruler and compass trisects every angle.
:::

::: proof
The point $e^{i\pi/3} = \frac12 + \frac{\sqrt 3}{2}i$ is constructible; it is the third corner of the equilateral triangle on the segment from 0 to 1. If the angle of $20^\circ$ were constructible, then $\cos 20^\circ$ would be constructible, and by @thm:rcc-wantzel its degree would be a power of 2. By @prop:rcc-cos20 its degree is 3. A construction that trisects every angle would trisect the angle of $60^\circ$, which is given by the constructible points 0, 1 and $e^{i\pi/3}$, and so it would construct $e^{i\pi/9}$ from 0 and 1.
:::

This proves @thm:cns-impossible (b) of S16.

## Angles that can be trisected

The theorem is about one construction for all angles. Many single angles can be trisected.

- The angle of $90^\circ$: its third, $30^\circ$, is constructible, with $\cos 30^\circ = \sqrt 3/2$.
- The angle of $180^\circ$: its third is $60^\circ$.
- Every angle $3\theta$ with $\theta$ constructible, such as $3 \cdot 15^\circ = 45^\circ$ (@ex:rcc-tower-15).

If an angle $\varphi$ is given, the question is whether $\cos(\varphi/3)$ lies at the top of a tower of quadratic extensions of $\mathbb{Q}(\cos\varphi)$ and not of $\mathbb{Q}$. For $\varphi = 60^\circ$ the two fields agree. @exr:rcc-trisect-criterion shows that $\varphi$ can be trisected exactly when $4x^3 - 3x - \cos\varphi$ is reducible over $\mathbb{Q}(\cos\varphi)$. For a transcendental $\cos\varphi$, the cubic is irreducible over $\mathbb{Q}(\cos\varphi)$, so most angles cannot be trisected.

## A marked ruler

With one more tool, every angle can be trisected. S16 gave the construction from the Book of Lemmas attributed to Archimedes (@rem:cns-neusis). @fig:rcc-neusis draws it again.

::: figure fig:rcc-neusis {fig=a5-rcc-neusis width=0.7}
Archimedes' trisection with a marked ruler. The angle $3x$ is at the centre $O$ of a circle of radius $r$, with $B$ on the circle. A ruler through $B$ carries two marks $C$ and $D$ at distance $r$. Slide it until $D$ lies on the line through $O$ and $C$ on the circle. Then the angle at $D$ is $x$.
:::

::: remark rem:rcc-neusis-cubic (Why the marked ruler is outside the rules)
The step "slide until $D$ lies on the line" is not a meeting of lines and circles drawn before. In coordinates it solves a cubic equation, namely @eq:rcc-triple for $\cos x$. So the marked ruler escapes the degree count of @prop:rcc-new-point-degree, and it can double the cube as well. The theorems of this chapter are about the unmarked ruler.
:::

::: check chk:rcc-trisect
1. Use @eq:rcc-triple to show that $2\cos 40^\circ$ is a root of $x^3 - 3x + 1$.
2. Can the angle of $45^\circ$ be trisected? The angle of $30^\circ$?
3. The angle $3\theta$ has $\cos 3\theta = -\frac{9}{16}$. Check that $c = \frac34$ solves $4c^3 - 3c = -\frac{9}{16}$. Is $\theta$ constructible?
:::
