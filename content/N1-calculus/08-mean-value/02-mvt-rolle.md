---
title: Rolle's theorem
---

A differentiable function that starts and ends at the same height must turn somewhere, and at the turn its tangent line is horizontal. This is Rolle's theorem. Its proof joins two results: the extreme value theorem gives a point where the function turns, and Fermat's rule gives the horizontal tangent there.

::: theorem thm:rolle (Rolle's theorem)
Let $f$ be continuous on $[a, b]$ and differentiable on $(a, b)$, with $a < b$ and $f(a) = f(b)$. Then there is a $c \in (a, b)$ with $f'(c) = 0$.
:::

::: proof
By @thm:extreme-value, $f$ has a maximum value $M$ and a minimum value $m$ on $[a, b]$. If $M = m$, then $f$ is constant, and $f'(c) = 0$ for each $c \in (a, b)$. If $M > m$, then $M$ or $m$ differs from the common value $f(a) = f(b)$. Say $M$ does, and let $f(c) = M$. Then $c$ is not $a$ or $b$, so $c \in (a, b)$. The maximum at $c$ is a local maximum, and $f$ is differentiable at $c$. By @thm:fermat-extremum, $f'(c) = 0$. The case of $m$ is the same.
:::

::: lean thm:rolle
:::

In @fig:mvt-rolle the theorem gives two points.

::: figure fig:mvt-rolle {fig=n1-rolle width=0.8}
The graph of $f(x) = 1 + \tfrac15 x(x - 2.6)(x - 4)$ on $[0, 4]$, with $f(0) = f(4) = 1$. Rolle's theorem gives at least one point with a horizontal tangent. This function has two, a local maximum near $1.03$ and a local minimum near $3.37$, marked with their tangent lines in colour.
:::

The theorem needs all its hypotheses. On $[-1, 1]$ the function $|x|$ has equal values at the ends, but its derivative is $-1$ or $1$ and never 0; it fails to be differentiable at 0. On $[0, 1]$ the function with $f(x) = x$ for $x < 1$ and $f(1) = 0$ is differentiable on $(0, 1)$ with $f' = 1$; it fails to be continuous at 1. The theorem says that a point $c$ exists, but not where it is. In @fig:mvt-rolle the two points are the roots of a quadratic equation, but for most functions they have no formula.

Rolle's theorem counts roots. If $f(r) = f(s) = 0$ with $r < s$, then $f'$ has a root between $r$ and $s$. So between two roots of $f$ lies a root of $f'$, and if $f'$ has no root on an interval, then $f$ has at most one root there.

::: example ex:mvt-one-root (Exactly one root)
The equation $x^5 + x - 1 = 0$ has exactly one real root. Let $f(x) = x^5 + x - 1$. Then $f(0) = -1 < 0 < 1 = f(1)$, so by @thm:intermediate-value $f$ has a root in $(0, 1)$. If $f$ had two roots $r < s$, then Rolle's theorem would give a $c$ with $f'(c) = 0$. But $f'(x) = 5x^4 + 1 \ge 1$ for all $x$. So the root is unique.
:::

Rolle found his theorem in this setting, as a tool for the roots of polynomial equations; the notes say more. @exr:mvt-poly-roots uses it to prove that a polynomial of degree $n$ has at most $n$ real roots.

::: pitfall pit:mvt-rolle-converse
Rolle's theorem does not say that $f(a) = f(b)$ when $f'(c) = 0$ for some $c$. The function $x^3 - 3x$ on $[0, 2]$ has $f'(1) = 0$, but $f(0) = 0$ and $f(2) = 2$. The theorem goes only from equal values to a horizontal tangent.
:::

::: check chk:mvt-rolle
1. Check the hypotheses of Rolle's theorem for $x^2 - 2x$ on $[0, 2]$, and find all points $c$ that it gives.
2. Prove that $x^3 + 2x + 1 = 0$ has exactly one real root.
3. Let $f(x) = 1 - x^{2/3}$ on $[-1, 1]$. Then $f(-1) = f(1) = 0$. Is there a $c$ with $f'(c) = 0$? Which hypothesis of Rolle's theorem fails?
:::
