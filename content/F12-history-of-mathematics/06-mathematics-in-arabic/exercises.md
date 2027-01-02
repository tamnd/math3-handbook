---
title: Exercises
---

::: exercise exr:arab-reduce {level=1}
Bring $3x^2 - 2x + 1 = 2x^2 + 4x - 4$ into one of the six kinds by al-jabr and al-muqabala (@def:arab-jabr). Name each step, name the kind, and find both roots by @prop:arab-rules.
:::

::: exercise exr:arab-third-kind {level=1 source=rosen1831}
Al-Khwarizmi's example of the third kind is $3x + 4 = x^2$ [@rosen1831, p. 12]. Check that 4 is a root and find the other root. Then show that $x^2 = bx + c$ with $b, c > 0$ always has exactly one positive root.
:::

::: exercise exr:arab-four-terms {level=1}
List the seven kinds of equation that contain all four terms $x^3$, $x^2$, $x$ and a number, each with positive coefficients on its two sides.
:::

::: exercise exr:arab-double-root {level=1}
Show that $x^3 + 16 = 12x$ is the boundary case of @thm:arab-tusi. Factor $x^3 - 12x + 16$, and find all three roots.
:::

::: exercise exr:arab-k24 {level=1}
Compute $k_{24}$ from $k_{12}$ by @eq:arab-kashi-double. Then compute the inner perimeter $24\sqrt{120^2 - k_{24}^2}$ and divide it by the diameter 120. Compare the error with the bound of @prop:arab-kashi-error.
:::

::: exercise exr:arab-third-figure {level=2 source=rosen1831}
Give a proof by a figure, in the style of @thm:arab-two-roots, that the positive root of $x^2 = bx + c$ is $\frac b2 + \sqrt{(b/2)^2 + c}$. Start from a square of side $x$, and cut from it a rectangle of sides $b$ and $x$.
:::

::: exercise exr:arab-two-roots-sum {level=2}
Let $x_1 < x_2$ be the two roots of $x^2 + c = bx$ in @thm:arab-two-roots. Prove $x_1 + x_2 = b$ and $x_1 x_2 = c$ from the rule. Then say what happens to the figure when $c = b^2/4$.
:::

::: exercise exr:arab-khayyam-hyperbola {level=2}
Take $x^3 + 3 = 4x$. Use @thm:arab-tusi to show that it has two positive roots, and find both of them exactly. For each root, give the point on the parabola $x^2 = py$ that lies on the hyperbola of @prop:arab-khayyam-second.
:::

::: exercise exr:arab-squares-number {level=2 source=woepcke1851}
Let $a, c > 0$. Prove that $x^3 + c = ax^2$ has two positive roots, one double root or none, as $27c$ is less than, equal to or greater than $4a^3$. Woepcke reports that other geometers who wrote in Arabic worked from the maximum of $(a - x)x^2$, and a text that he adds states this limit [@woepcke1851, pp. xvii-xviii]. Check the case $x^3 + 32 = 6x^2$.
:::

::: exercise exr:arab-kashi-sexagesimal {level=2 source=hogendijk2007}
With a program and exact fractions, convert al-Kashi's value $6;16,59,28,1,34,51,46,14,50$ to a decimal fraction [@hogendijk2007, p. 195]. Find its difference from $2\pi$, and compare it with one unit of the ninth place in base sixty.
:::

::: exercise exr:arab-third-trinomial {level=3}
Let $b, c > 0$, $p = \sqrt b$ and $q = c/b$. Show that the positive roots of $x^3 = bx + c$ are the numbers $x > 0$ for which $(x, x^2/p)$ lies on the hyperbola $y^2 = x(x + q)$. Then prove that $x^3 = bx + c$ has exactly one positive root.
:::

::: exercise exr:arab-count-split {level=3}
Section 6.5 sorts the kinds with $n = 4$ terms by the number $k$ of terms that occur. Prove that the kinds with exactly $k$ terms number $\binom nk (2^{k-1} - 1)$. Then sum over $k$ with the binomial theorem, and get @eq:arab-count again.
:::

::: exercise exr:arab-iteration-rate {level=3}
Let $r = \sin 1^\circ$ and let $x_k$ be the iterates of @prop:arab-kashi-iteration. Prove that $(x_{k+1} - r)/(x_k - r)$ tends to $4r^2$. Compute $4r^2$, and compare it with the errors given in Section 6.8.
:::

::: exercise exr:arab-tusi-third-root {level=3}
Let $c < 2m^3$ in @thm:arab-tusi, and let $u < v$ be the two positive roots. Prove that the third root is $-(u + v)$, and that $u^2 + uv + v^2 = b$. Deduce $v > m$ from these two facts.
:::

::: exercise exr:arab-khayyam-errors {level=4 source=woepcke1851}
Woepcke writes that Khayyam discusses the number of positive roots with "une justesse parfaite", except for two errors, and that he does not count negative roots [@woepcke1851, p. xvi]. Take $x^3 + c = bx$. Describe how the parabola and the hyperbola of @prop:arab-khayyam-second meet for $x > 0$ in each case of @thm:arab-tusi. Then explain why a drawing with no computation cannot tell a double root from two close roots.
:::
