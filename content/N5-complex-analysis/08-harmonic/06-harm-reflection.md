---
title: The converse and reflection
---

Harmonic functions have the mean value property. This section proves the converse, and uses it to extend harmonic and holomorphic functions across a line.

## Mean values make a function harmonic

::: theorem thm:harm-mean-value-converse (Converse of the mean value theorem) {lean="none: rests on thm:harm-dirichlet-disc"}
Let $u$ be continuous on an open set $U$ with the mean value property. Then $u$ is harmonic on $U$.
:::

::: proof
Let $\bar D(a, r) \subseteq U$. By @thm:harm-dirichlet-disc, moved to the disc $D(a, r)$, there is a function $w$ that is continuous on $\bar D(a, r)$, harmonic on $D(a, r)$ and equal to $u$ on the circle. Put $h = u - w$. It is continuous on $\bar D(a, r)$, $0$ on the circle, and has the mean value property on $D(a, r)$, since $u$ and $w$ have it.

Let $M$ be the maximum of $h$ on $\bar D(a, r)$, and suppose $M > 0$. Then the set $E = \{ z \in D(a, r) : h(z) = M \}$ is not empty, and it is closed in $D(a, r)$. It is also open. At $b \in E$, the mean of $M - h \ge 0$ over each small circle about $b$ is $0$, so $h = M$ on a small disc about $b$. Since $D(a, r)$ is connected, $E = D(a, r)$, and by continuity $h = M$ on the circle. This contradicts $h = 0$ there. So $h \le 0$, and in the same way $h \ge 0$. Thus $u = w$ on $D(a, r)$, and $u$ is harmonic there.
:::

The theorem gives a second proof that a locally uniform limit of harmonic functions is harmonic: the mean value property passes to the limit. It also makes harmonicity easy to check across a line, where the derivatives of a function are not known in advance.

## Reflection of harmonic functions

Let $U$ be a region that is symmetric about the real axis: $z \in U$ exactly when $\bar z \in U$. Put $U^+ = \{ z \in U : \operatorname{Im} z > 0 \}$, $U^- = \{ z \in U : \operatorname{Im} z < 0 \}$ and $I = U \cap \mathbb{R}$. @fig:harm-reflection shows such a region.

::: figure fig:harm-reflection {fig=n5-harm-reflection width=0.5}
A region $U$ that is symmetric about the real axis. The upper part $U^+$ and the lower part $U^-$ are mirror images, and they meet along the segment $I$ of the real axis, drawn thick. A point $z \in U^+$ and its mirror point $\bar z \in U^-$ are marked. The reflected function at $\bar z$ is $-v(z)$ for a harmonic $v$, and $\overline{f(z)}$ for a holomorphic $f$.
:::

::: theorem thm:harm-schwarz-reflection (Schwarz reflection principle) {lean="none: rests on thm:harm-mean-value-converse"}
Let $U$, $U^+$, $U^-$ and $I$ be as above.

1. Let $v$ be continuous on $U^+ \cup I$, harmonic on $U^+$, and $0$ on $I$. Then $V$ with $V = v$ on $U^+ \cup I$ and $V(z) = -v(\bar z)$ on $U^-$ is harmonic on $U$.
2. Let $f$ be continuous on $U^+ \cup I$, holomorphic on $U^+$, and real on $I$. Then $F$ with $F = f$ on $U^+ \cup I$ and $F(z) = \overline{f(\bar z)}$ on $U^-$ is holomorphic on $U$.
:::

::: proof
1. The two parts of $V$ are $0$ on $I$, so $V$ is continuous on $U$. On $U^-$ the function $V$ is harmonic, since the reflection $(x, y) \mapsto (x, -y)$ does not change the Laplacian. So $V$ has the mean value property at the points of $U^+$ and $U^-$. Let $a \in I$ and $D(a, \rho) \subseteq U$. For $0 < r < \rho$ the point $a + re^{-it}$ is the mirror point of $a + re^{it}$, so $V(a + re^{-it}) = -V(a + re^{it})$. The integral of $V(a + re^{it})$ over $(\pi, 2\pi)$ cancels the integral over $(0, \pi)$, and the mean is $0 = V(a)$. By @thm:harm-mean-value-converse, $V$ is harmonic on $U$.

2. The function $F$ is holomorphic on $U^+$, and on $U^-$ by @exr:harm-reflection-proof. Let $a \in I$ and $D = D(a, \rho) \subseteq U$. Part 1 applies to $v = \operatorname{Im} f$ and gives a harmonic $V$ on $U$ with $V(\bar z) = -V(z)$. By @thm:harm-conjugate-exists there is a holomorphic $h$ on $D$ with $\operatorname{Re} h = V$. Put $G = ih$, so that $\operatorname{Im} G = V$.

On $D \cap U^+$, $G - f$ is holomorphic with imaginary part $0$, so it is a real constant (@prop:hol-modulus-constant). Change $G$ by this constant; then $G = f$ on $D \cap U^+$. The function $\tilde G(z) = \overline{G(\bar z)}$ is holomorphic on $D$ with $\operatorname{Im} \tilde G(z) = -V(\bar z) = V(z)$. So $G - \tilde G$ is a real constant on $D$, and at $z = a$ it is $2i \operatorname{Im} G(a) = 2i V(a) = 0$. Thus $G(z) = \overline{G(\bar z)}$ on $D$. On $D \cap U^-$ this gives $G(z) = \overline{f(\bar z)} = F(z)$, and on $D \cap I$ we get $G = F$ by continuity. So $F = G$ is holomorphic on $D$.
:::

Part 2 is the **reflection principle** in its usual form. A holomorphic function on one side of a segment that is real on the segment extends across it. In Chapter 9 Möbius maps send the real axis to circles, and the principle then reflects functions across arcs of circles.

::: example ex:harm-reflect-real (Functions real on the real axis)
Let $f$ be entire and real on $\mathbb{R}$. Then $g(z) = \overline{f(\bar z)}$ is entire by part 2 and equal to $f$ on $\mathbb{R}$. By the [[identity-theorem]], $f(\bar z) = \overline{f(z)}$ for all $z$. For $f = \sin$ this gives $\sin \bar z = \overline{\sin z}$. So the zeros of such a function and its values come in conjugate pairs.
:::

A second example shows why the hypothesis "real on $I$" is used. The function $f(z) = \sqrt z$, with the principal branch, is continuous on the closed upper half plane and holomorphic on the open one. It is real on $[0, \infty)$ but not on $(-\infty, 0)$. The principle extends it across the positive real axis, to the principal branch on the slit plane, but not across the negative real axis.

::: check chk:harm-reflection
1. Let $v = \operatorname{Im}(z^2) = 2xy$ on the upper half plane. What is the reflected function $V$ on the lower half plane?
2. Let $f$ be holomorphic on the upper half disc $\{ z \in \mathbb{D} : \operatorname{Im} z > 0 \}$, continuous up to $(-1, 1)$ and real there. Show that if $f$ has infinitely many zeros on $[-1/2, 1/2]$, then $f = 0$.
3. Why can the mean value property not be checked at points of $I$ with the derivatives of $V$?
:::
