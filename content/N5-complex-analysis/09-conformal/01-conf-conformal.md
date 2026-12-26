---
title: Conformal maps
---

Let $\gamma_1$ and $\gamma_2$ be two curves through a point $a$, with $\gamma_1(0) = \gamma_2(0) = a$ and nonzero velocities $v_1 = \gamma_1'(0)$ and $v_2 = \gamma_2'(0)$. The angle from $\gamma_1$ to $\gamma_2$ at $a$ is the angle from $v_1$ to $v_2$, that is, an argument of $\frac{v_2}{v_1}$. It is a number modulo $2\pi$, and it has a sign: the angle from $\gamma_2$ to $\gamma_1$ is its negative.

## Maps that keep angles

Let $U \subseteq \mathbb{C}$ be open and let $f \colon U \to \mathbb{C}$ be differentiable at $a$ as a map of $\mathbb{R}^2$. Its derivative is a real linear map $Df(a)$, with the [[jacobian-matrix]] as its matrix. By the chain rule the curve $f \circ \gamma_j$ has the velocity $Df(a) v_j$ at $f(a)$. So the angles at $a$ are kept when the linear map $Df(a)$ keeps the angles between vectors.

::: definition def:conf-conformal (Conformal map)
Let $U \subseteq \mathbb{C}$ be open. A function $f \colon U \to \mathbb{C}$ is *conformal at* $a \in U$ if $f$ is differentiable at $a$ as a map of $\mathbb{R}^2$ and the linear map $Df(a)$ is invertible. Also, for all nonzero $v_1, v_2 \in \mathbb{C}$ the angle from $Df(a) v_1$ to $Df(a) v_2$ is the angle from $v_1$ to $v_2$. A **conformal map** on $U$ is a function that is conformal at every point of $U$.
:::

::: lean def:conf-conformal
:::

The angle in the definition has a sign. A map that keeps the size of each angle and reverses its sign, such as $z \mapsto \bar z$, is not conformal in this sense. Some books call such maps anticonformal.

::: theorem thm:conf-holomorphic-conformal (Holomorphic maps are conformal) {lean="none: the statement uses conformal maps that keep the oriented angles, which this library has not defined yet"}
Let $U$ be open, let $f \colon U \to \mathbb{C}$ be differentiable at $a \in U$ as a map of $\mathbb{R}^2$, and let $Df(a)$ be invertible. Then $f$ is conformal at $a$ exactly when $f$ is complex differentiable at $a$. In that case $f'(a) \ne 0$, and $Df(a)$ is the multiplication by $f'(a)$, a rotation by $\arg f'(a)$ followed by a scaling by $|f'(a)|$.
:::

::: proof
Write $L = Df(a)$. If $f$ is complex differentiable at $a$, then $L v = f'(a) v$ for all $v$ (@thm:hol-cauchy-riemann), and $f'(a) \ne 0$ since $L$ is invertible. Then $\frac{L v_2}{L v_1} = \frac{v_2}{v_1}$, so the angles are kept.

Conversely, let $L$ keep angles, and put $w = L(1) \ne 0$. The angle from $1$ to $i$ is $\frac{\pi}{2}$, so $\frac{L(i)}{w}$ has the argument $\frac{\pi}{2}$, and $L(i) = t i w$ for some $t > 0$. The angle from $1$ to $1 + i$ is $\frac{\pi}{4}$. Since $L(1 + i) = w (1 + ti)$, the number $1 + ti$ has the argument $\frac{\pi}{4}$, so $t = 1$. Then $L(x + iy) = x w + y i w = w (x + iy)$ for real $x$ and $y$. So $L$ is the multiplication by $w$, and $f$ is complex differentiable at $a$ with $f'(a) = w$ (@def:hol-complex-differentiable).
:::

So a [[holomorphic-function]] is conformal at each point where its derivative is not $0$. @fig:conf-angles shows the map $z \mapsto z^2$ near $a = 1 + 0.5i$. The two lines through $a$ go to two parabolas through $a^2$, and the parabolas meet at the same angle as the lines.

::: figure fig:conf-angles {fig=n5-conf-angles width=0.66 panels=2}
(a) The horizontal line through $a = 1 + 0.5i$ and the line through $a$ at the angle $\frac{\pi}{3}$. (b) Their images under $z \mapsto z^2$, which are parabolas through $a^2 = 0.75 + i$. Their tangents at $a^2$ have the directions $\arg f'(a) = 0.464$ and $0.464 + \frac{\pi}{3}$, so they meet at the angle $\frac{\pi}{3}$.
:::

At a zero of $f'$ the angles are not kept. If $f(z) - f(a)$ has a zero of order $m \ge 2$ at $a$, then $f(z) - f(a) = (z - a)^m g(z)$ with $g(a) \ne 0$ (@prop:cif-factor). A curve that leaves $a$ in the direction $v$ goes to a curve that leaves $f(a)$ in the direction $g(a) v^m$, and every angle at $a$ is multiplied by $m$. For $z \mapsto z^2$ at $0$ the angle between the two axes, $\frac{\pi}{2}$, becomes the angle $\pi$ between the positive and the negative real axis.

## Conformal equivalence

A conformal map need not be injective: the exponential is conformal on $\mathbb{C}$, and it has the period $2\pi i$. To compare two regions we ask for a map that is also a bijection.

::: definition def:conf-equivalent (Conformal equivalence)
Two regions $U$ and $V$ are **conformally equivalent** if there is a bijective holomorphic map $f \colon U \to V$ with $f'(z) \ne 0$ for all $z \in U$. Such a map is a conformal map of $U$ onto $V$. A conformal map of $U$ onto itself is an *automorphism* of $U$.
:::

::: lean def:conf-equivalent
:::

Chapter 7 proves that an injective holomorphic function has a derivative with no zeros, so the condition $f' \ne 0$ follows from the others. Here we keep it in the definition.

::: proposition prop:conf-inverse (The inverse is holomorphic)
Let $f \colon U \to V$ be a conformal map of $U$ onto $V$. Then $f^{-1} \colon V \to U$ is holomorphic, and $(f^{-1})'(f(z)) = \frac{1}{f'(z)}$. So conformal equivalence is symmetric, and it is transitive, since compositions of conformal maps are conformal.
:::

::: proof
Let $b = f(a)$. The derivative $f'$ is continuous (@cor:cif-smooth), so $f$ is of class $C^1$ as a map of $\mathbb{R}^2$, and $Df(a)$ is the multiplication by $f'(a) \ne 0$, which is invertible. By the inverse function theorem (@thm:inverse-function) $f$ has a $C^1$ inverse near $b$, and this inverse is $f^{-1}$, since $f$ is injective. Its derivative at $b$ is the inverse of $Df(a)$, the multiplication by $\frac{1}{f'(a)}$. A real linear map that is the multiplication by a complex number satisfies the Cauchy-Riemann equations, so $f^{-1}$ is complex differentiable at $b$ with the derivative $\frac{1}{f'(a)}$.
:::

::: lean prop:conf-inverse
:::

::: example ex:conf-plane-disc (The plane and the disc)
The plane $\mathbb{C}$ and the unit disc $\mathbb{D}$ are not conformally equivalent. A holomorphic map $f \colon \mathbb{C} \to \mathbb{D}$ is a bounded entire function, so it is constant by Liouville's theorem (@thm:cif-liouville), and it is not a bijection. Yet $z \mapsto \frac{z}{1 - |z|}$ is a homeomorphism of $\mathbb{D}$ onto $\mathbb{C}$.
:::

This chapter finds explicit maps of half planes, strips, sectors, half discs and polygons onto the disc. Chapter 10 proves the Riemann mapping theorem: every simply connected region other than $\mathbb{C}$ is conformally equivalent to $\mathbb{D}$.

::: check chk:conf-conformal
1. Where is $f(z) = z^3 - 3z$ conformal? At a point where it is not, by which factor does it multiply angles?
2. Is $f(z) = z |z|^2$ conformal at $1$? Use its derivative as a map of $\mathbb{R}^2$.
3. Show that the strip $\{ z : 0 < \operatorname{Im} z < \pi \}$ and the upper half plane are conformally equivalent, with @prop:cps-exp-strip.
:::
