---
title: Essential singularities
---

Near a removable singularity a function stays bounded, and near a pole it tends to $\infty$. Near an essential singularity neither happens, and much more is true. The values come near every complex number.

## The theorem of Casorati and Weierstrass

The first result on these points is the **Casorati-Weierstrass theorem**.

::: theorem thm:laur-casorati-weierstrass (Casorati-Weierstrass theorem)
Let $f$ have an essential singularity at $a$, and let $f$ be holomorphic on $D'(a, r)$. Then for each $s$ with $0 < s \le r$, the set of values $f(D'(a, s))$ is dense in $\mathbb{C}$.
:::

::: proof
Suppose not. Then there are $s$, a point $w \in \mathbb{C}$ and $\varepsilon > 0$ with $|f(z) - w| \ge \varepsilon$ for all $z \in D'(a, s)$. The function $h = 1/(f - w)$ is holomorphic on $D'(a, s)$, and $|h| \le 1/\varepsilon$. By @thm:laur-riemann-removable, $a$ is a removable singularity of $h$. The function $h$ has no zeros on $D'(a, s)$, so it is not identically $0$.

If the extension has $h(a) \ne 0$, then $f = w + 1/h$ is holomorphic near $a$, and $a$ is removable for $f$. If $h(a) = 0$, then $h$ has a zero of finite order $m$ at $a$. By @prop:laur-reciprocal, $f - w = 1/h$ has a pole of order $m$ at $a$, and so does $f$, since $f$ and $f - w$ have the same principal part. In both cases $a$ is not an essential singularity, which contradicts the hypothesis.
:::

::: lean thm:laur-casorati-weierstrass
:::

Together with @thm:laur-riemann-removable and @thm:laur-pole-order, the theorem sorts the singularities by the behaviour of $|f|$ near $a$. The point $a$ is removable when $f$ is bounded near $a$, a pole when $|f(z)| \to \infty$, and essential when $f(z)$ has no limit in $\mathbb{C} \cup \{\infty\}$ as $z \to a$.

## The function $e^{1/z}$

For $e^{1/z}$ much more is true than density. Each nonzero value is taken, and infinitely often, in each punctured disc about $0$.

::: example ex:laur-exp-values (The values of $e^{1/z}$ near $0$)
Let $w \ne 0$. The equation $e^{1/z} = w$ holds when $1/z = \operatorname{Log} w + 2\pi i k$ for an integer $k$ (@def:cps-principal-log). So the solutions are
$$ z_k = \frac{1}{\operatorname{Log} w + 2\pi i k} , \qquad |z_k| \le \frac{1}{2\pi |k| - \pi} \quad (k \ne 0) , $$
since $|\operatorname{Im} \operatorname{Log} w| \le \pi$. They tend to $0$, so each punctured disc $D'(0, s)$ contains infinitely many of them. The value $0$ is never taken, since $e^{1/z} \ne 0$.
:::

@fig:laur-essential shows why $|e^{1/z}|$ takes each positive value near $0$. With $z = x + iy$ we have $|e^{1/z}| = e^{\operatorname{Re}(1/z)}$ and $\operatorname{Re}(1/z) = x/(x^2 + y^2)$. For $t \ne 0$ the level set $\operatorname{Re}(1/z) = t$ is the circle $|z - \frac{1}{2t}| = \frac{1}{2|t|}$ without the point $0$. Each of these circles passes through $0$. On the imaginary axis $|e^{1/z}| = 1$.

::: figure fig:laur-essential {fig=n5-laur-essential width=0.5}
The curves where $|e^{1/z}| = e^t$ for $t = \pm 1, \pm 2, \pm 4$, and the imaginary axis, where $t = 0$. They are circles through $0$, tangent to the imaginary axis, with centres $\frac{1}{2t}$ and radii $\frac{1}{2|t|}$. The circles with $t > 0$ lie to the right. Each punctured disc about $0$ meets all of them.
:::

@fig:laur-casorati shows the points where $e^{1/z}$ takes two given values. The points for the value $2i$ lie on the circle $\operatorname{Re}(1/z) = \ln 2$ of @fig:laur-essential, and the points for $-1$ lie on the imaginary axis.

::: figure fig:laur-casorati {fig=n5-laur-casorati width=0.5}
The points $z_k$ with $e^{1/z_k} = 2i$ (dots) and with $e^{1/z_k} = -1$ (hollow dots), for $1 \le |k| \le 8$, together with the circles $|z| = 0.1$ and $|z| = 0.05$ and an arc of the circle $\operatorname{Re}(1/z) = \ln 2$. The points with $e^{1/z} = -1$ are $1/((2k + 1)\pi i)$ on the imaginary axis. Each disc about $0$ contains all but finitely many of the points.
:::

## Picard's theorem

In 1879 and 1880 Émile Picard proved that the example $e^{1/z}$ shows the general case. We state his theorem without proof. The proofs need tools that this book does not build, such as the modular function or the theorems of Bloch and Montel.

::: theorem thm:laur-picard (Picard's great theorem) {lean="none: the great theorem of Picard is not in Mathlib"}
Let $f$ have an essential singularity at $a$. Then in each punctured disc about $a$ where $f$ is holomorphic, $f$ takes every complex value infinitely often, with at most one exception.
:::

The function $e^{1/z}$ omits the value $0$, so one exception can occur. A related statement is Picard's little theorem: a nonconstant entire function takes every complex value with at most one exception. The function $e^z$ omits $0$. @exr:laur-little-picard proves the little theorem for entire functions of finite order, with a factorization theorem of Chapter 11.

::: check chk:laur-essential
1. Find all $z$ with $e^{1/z} = 1$, and the ones with $|z| < 0.01$.
2. Let $f$ have an essential singularity at $a$. Show that there are points $z_n \to a$ with $f(z_n) \to 0$.
3. Show that $\sin(1/z)$ has an essential singularity at $0$, and find points $z_n \to 0$ with $\sin(1/z_n) = 2$.
:::
