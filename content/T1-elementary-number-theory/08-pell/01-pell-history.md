---
title: The equation and its history
---

::: definition def:pell-equation (Pell's equation)
Let $d$ be a positive integer that is not a square. **Pell's equation** is $x^2 - d y^2 = 1$, to be solved in integers $x$ and $y$. A solution is positive if $x > 0$ and $y > 0$.
:::

::: lean def:pell-equation
:::

The trivial solutions are $(\pm 1, 0)$. If $d$ were a square $c^2$, then $(x - cy)(x + cy) = 1$ would allow only these. If $d < 0$, then only finitely many pairs make $x^2 + |d| y^2 = 1$. So the interesting case is a positive $d$ that is not a square. Then $x^2 - d y^2 = 1$ says $x/y$ is a fraction close to $\sqrt d$:
$$
\frac{x}{y} - \sqrt d = \frac{1}{y(x + y\sqrt d)} .
$$
For $d = 2$ the solution $(17, 12)$ gives $17/12 = 1.41666\ldots$, while $\sqrt 2 = 1.41421\ldots$. This is why the equation is tied to the continued fraction of $\sqrt d$.

Small cases yield to trial. For $d = 3$ the least positive solution is $(2, 1)$, for $d = 7$ it is $(8, 3)$, and for $d = 13$ it is $(649, 180)$. Trial gets nowhere for $d = 61$: the least positive solution is
$$
x = 1766319049, \qquad y = 226153980 .
$$
@fig:pell-sizes later shows how irregular the size of the least solution is.

## A long history

@fig:pell-history puts the main events on a time line. Brahmagupta, in his Brahmasphutasiddhanta of 628, found how to combine two solutions of $x^2 - d y^2 = k$ and $x^2 - d y^2 = k'$ into a solution for $kk'$ [@oconnor2002pe]. With this composition he solved many cases, and he had rules that finish the work once a solution with $k = \pm 2$ or $\pm 4$ is known. In 1150 Bhaskara II gave the cyclic method, the chakravala, and solved $x^2 - 61y^2 = 1$ with it [@oconnor2002pe]. He used it with confidence, almost certainly from experience and without a proof that it always ends.

::: figure fig:pell-history {fig=t1-pell-history width=0.95}
A time line of Pell's equation, not to scale. The dates for Brahmagupta, Bhaskara II and Fermat follow [@oconnor2002pe]; the others follow [@lenstra2002].
:::

In Europe the equation appeared as a challenge. In 1657 Fermat asked the English mathematicians to solve $x^2 - d y^2 = 1$ in general, with $d = 61$ and $d = 109$ among his examples [@oconnor2002pe; @lenstra2002]. William Brouncker found a method that is in substance the continued fraction method of @sec:pell-from-cf. Wallis published the letters in 1658. Euler later named the equation after John Pell, who had nothing to do with it; he seems to have confused Pell with Brouncker [@lenstra2002]. The name stuck.

Neither the Indian authors nor Brouncker proved that a solution always exists. Lagrange gave the first proof in a paper written in 1768 and printed in 1773 [@lagrange1773a; @lenstra2002]. His proof is the continued fraction argument of @thm:pell-existence. In the same years Lessing found a Greek poem with the cattle problem, credited to Archimedes, whose answer hides a Pell equation with a 15-digit $d$. @sec:pell-cattle tells that story.

::: check chk:pell-history
1. Find the least positive solution of $x^2 - 6y^2 = 1$ by trying $y = 1, 2, 3$.
2. Why has $x^2 - 4y^2 = 1$ only the solutions $(\pm 1, 0)$?
3. Use $(17, 12)$ to bound $|17/12 - \sqrt 2|$ from above.
:::
