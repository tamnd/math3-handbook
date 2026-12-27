---
title: A closed form that is not exact
---

On a polydisc each $\bar\partial$-closed form of type $(0, 1)$ is $\bar\partial u$ for some $u$. Remove one point from $\mathbb{C}^2$, and this is false. By @cor:hart-isolated no holomorphic function sees this point.

Write $N = \lvert z \rvert^2 + \lvert w \rvert^2$, and let
$$ f = \frac{\bar z \, d\bar w - \bar w \, d\bar z}{(\lvert z \rvert^2 + \lvert w \rvert^2)^2} \qquad \text{on } \Omega = \mathbb{C}^2 \setminus \{0\} . $$ {#eq:hart-form}

::: proposition prop:hart-punctured (A closed form that is not exact) {lean="none: not in Mathlib"}
The form $f$ is smooth on $\Omega = \mathbb{C}^2 \setminus \{0\}$ and $\bar\partial f = 0$. There is no function $u$ of class $C^1$ on $\Omega$ with $\bar\partial u = f$. This is also true on each set $B(0, \varepsilon) \setminus \{0\}$ with $\varepsilon > 0$.
:::

::: proof
*Two identities.* We have $\bar\partial N = z \, d\bar z + w \, d\bar w$. So on $\Omega$
$$ \bar\partial \Bigl( \frac{\bar w}{N} \Bigr) = \frac{N \, d\bar w - \bar w (z \, d\bar z + w \, d\bar w)}{N^2} = \frac{\lvert z \rvert^2 \, d\bar w - z \bar w \, d\bar z}{N^2} = z f , $$ {#eq:hart-first}
$$ \bar\partial \Bigl( \frac{- \bar z}{N} \Bigr) = \frac{- N \, d\bar z + \bar z (z \, d\bar z + w \, d\bar w)}{N^2} = \frac{- \lvert w \rvert^2 \, d\bar z + w \bar z \, d\bar w}{N^2} = w f . $$ {#eq:hart-second}

*The form is closed.* By @prop:hsev-dbar $z \, \bar\partial f = \bar\partial (z f) = \bar\partial\bar\partial (\bar w / N) = 0$, and in the same way $w \, \bar\partial f = 0$. At each point of $\Omega$ one of $z$ and $w$ is not 0, so $\bar\partial f = 0$.

*It is not exact.* Suppose that $u \in C^1$ and $\bar\partial u = f$ on $B(0, \varepsilon) \setminus \{0\}$. Put $h = z u - \bar w / N$. By @eq:hart-first $\bar\partial h = z f - z f = 0$, so $h$ is holomorphic on $B(0, \varepsilon) \setminus \{0\}$. By @cor:hart-isolated it extends to the ball, so it is bounded near 0. But on the line $z = 0$
$$ h(0, w) = - \frac{\bar w}{\lvert w \rvert^2} = - \frac1w , $$
and this is not bounded for $w \to 0$.
:::

For $z \ne 0$ the function $\frac{\bar w}{zN}$ is a solution, by @eq:hart-first. For $w \ne 0$ the function $- \frac{\bar z}{wN}$ is one, by @eq:hart-second. These two sets cover $\Omega$, so the equation has a solution near each point. What fails is to glue the two.

The next example needs @sec:hart-reinhardt.

::: example ex:hart-one-over-zw (The function that measures the failure)
Where $zw \ne 0$ the difference of the two solutions is
$$ \frac{\bar w}{zN} + \frac{\bar z}{wN} = \frac{\lvert w \rvert^2 + \lvert z \rvert^2}{zwN} = \frac{1}{zw} . $$ {#eq:hart-difference}
To glue, we must change the first solution by a holomorphic function $g_1$ on $\{ z \ne 0 \}$ and the second one by $g_2$ on $\{ w \ne 0 \}$, such that $\frac{1}{zw} = g_2 - g_1$. Look at the Laurent coefficient with $\nu = (-1, -1)$. For $\frac{1}{zw}$ it is 1. The Reinhardt domain $\{ z \ne 0 \}$ contains points with $w = 0$, so by part 2 of @thm:hart-laurent the coefficient of $g_1$ is 0. The same is true for $g_2$. So the gluing is impossible. This is a second proof of @prop:hart-punctured for $\Omega$.
:::

In $n$ variables the same form has the type $(0, n - 1)$, see @exr:hart-bochner. So the equation on a domain says something about the shape of the domain. Chapters 5 and 6 find the domains on which it always has a solution.

::: check chk:hart-punctured
1. Compute $f$ at the points $(1, 0)$ and $(0, 1)$.
2. Is $z f$ exact on $\Omega$? Is $z^2 w f$?
3. Is there a solution of $\bar\partial u = f$ on the set $\{ (z, w) : \lvert z - 2 \rvert < 1 \}$? Give one.
:::
