---
title: The maximum modulus principle
---

The mean value property @eq:cif-mean-value says that $f(a)$ is the average of $f$ on each small circle about $a$. An average of complex numbers is not larger in modulus than the largest of them, and it equals the largest only when they all agree. This gives the most used inequality of complex analysis.

## The principle

::: theorem thm:cif-maximum-modulus (Maximum modulus principle)
Let $U$ be a region and $f$ holomorphic on $U$. If $|f|$ has a local maximum at a point $a \in U$, then $f$ is constant on $U$.
:::

::: proof
Let $|f(z)| \le |f(a)|$ for $z \in D(a, R) \subseteq U$. For $0 < r < R$, @eq:cif-mean-value gives
$$ |f(a)| \le \frac{1}{2\pi} \int_0^{2\pi} |f(a + re^{it})| \, dt \le |f(a)| . $$
So the middle integral equals $|f(a)|$, and the continuous function $|f(a)| - |f(a + re^{it})| \ge 0$ has the integral $0$. So it vanishes for all $t$, and $|f| = |f(a)|$ on each circle $C(a, r)$. Thus $|f|$ is constant on the disc $D(a, R)$, and $f$ is constant on it by @prop:hol-modulus-constant. By @thm:cif-identity, $f$ is constant on $U$.
:::

::: lean thm:cif-maximum-modulus
:::

This is the **maximum modulus principle**. A nonconstant holomorphic function has no largest modulus inside its region. For a bounded region it gives the place where the largest value is: on the boundary.

::: corollary cor:cif-maximum-boundary (The maximum is on the boundary)
Let $U$ be a bounded region, and let $f$ be continuous on the closure $\bar U$ and holomorphic on $U$. Then $|f|$ attains its largest value on $\bar U$ at a point of the boundary $\partial U$. If it also attains it at a point of $U$, then $f$ is constant.
:::

::: proof
The closure $\bar U$ is closed and bounded, so compact (@thm:cpt-heine-borel), and $|f|$ attains its largest value at some point $b$ of $\bar U$ (@thm:mcont-extreme-value). If $b \in U$, then $|f|$ has a local maximum at $b$, and $f$ is constant on $U$ by @thm:cif-maximum-modulus. By continuity it is constant on $\bar U$, and the largest value is attained on $\partial U$ as well, which is not empty because $U$ is bounded and $\mathbb{C}$ is connected.
:::

::: lean cor:cif-maximum-boundary
:::

So a bound on the boundary is a bound inside: if $|f| \le M$ on $\partial U$, then $|f| \le M$ on $U$. This is how most inequalities for holomorphic functions are proved, from Schwarz's lemma in Chapter 9 to the growth theorems of Chapter 11.

::: example ex:cif-maximum-square (The maximum on a square)
Let $f(z) = z^2 - 1$ on the closed square $Q = [-1.5, 1.5]^2$. @fig:cif-maximum shows the level curves of $|f|$, which are the ovals of Cassini $|z - 1||z + 1| = c$. On the edge $x = 1.5$, $|f|^2 = |2.25 - y^2 - 1 + 3yi|^2 = (1.25 - y^2)^2 + 9y^2$, which grows with $|y|$. On the edge $y = 1.5$, $|f|^2 = (x^2 - 3.25)^2 + 9x^2$ grows with $|x|$, and the other two edges are the same by symmetry. So the largest value of $|f|$ on $Q$ is at the four corners, $|(1.5 + 1.5i)^2 - 1| = |{-1} + 4.5i| = \sqrt{21.25} \approx 4.61$.
:::

::: figure fig:cif-maximum {fig=n5-cif-maximum width=0.45}
The level curves $|z^2 - 1| = c$ on the square $[-1.5, 1.5]^2$ for $c = 0.5$ (two small ovals about $\pm 1$), $c = 1$ (the lemniscate through $0$), and $c = 1.5$, $2$, $3$. The largest value $4.61$ of $|z^2 - 1|$ on the square is at the four corners, marked by dots. The smallest value $0$ is at the zeros $\pm 1$, inside.
:::

## The minimum modulus principle

The smallest value of $|f|$ can lie inside the region, as the zeros $\pm 1$ in @fig:cif-maximum show. If $f$ has no zeros, the principle applied to $1/f$ excludes this.

::: corollary cor:cif-minimum-modulus (Minimum modulus principle)
Let $U$ be a region and $f$ holomorphic on $U$ with no zero in $U$. If $|f|$ has a local minimum at a point of $U$, then $f$ is constant.
:::

::: proof
The function $1/f$ is holomorphic on $U$, and $|1/f|$ has a local maximum where $|f|$ has a local minimum. Apply @thm:cif-maximum-modulus.
:::

::: lean cor:cif-minimum-modulus
:::

The minimum principle gives a second proof of @thm:cif-fta. Let $p$ be a nonconstant polynomial. Since $|p(z)| \to \infty$ as $|z| \to \infty$, the smallest value of $|p|$ on a large closed disc is attained inside it. By @cor:cif-minimum-modulus, $p$ must have a zero there.

The real part of $f$ obeys the same principle. If $u = \operatorname{Re} f$ had a local maximum at $a$, then $|e^f| = e^u$ would have one too, and $e^f$ would be constant, so $f$ would be constant on the region. Chapter 8 proves the maximum principle for all harmonic functions.

::: check chk:cif-maximum
1. Find the largest value of $|e^z|$ on the closed square $[0, 1] \times [0, 1]$, and where it is attained.
2. Let $f$ be holomorphic on a neighbourhood of $\bar{\mathbb{D}}$, with $|f| \le 1$ on the circle and $f(0) = 1$. Show that $f = 1$.
3. Give a function holomorphic on $\mathbb{D}$ and continuous on $\bar{\mathbb{D}}$ whose modulus has a local minimum at $0$, and explain why it does not contradict @cor:cif-minimum-modulus.
:::
