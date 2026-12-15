---
title: Exercises
---

::: exercise exr:pell-small {level=1}
Find the fundamental solution of $x^2 - d y^2 = 1$ for $d = 2, 3, 5, 6, 7$ by trying $y = 1, 2, 3, \dots$ Then check each answer against the period of $\sqrt d$ and @thm:pell-from-cf.
:::

::: exercise exr:pell-next {level=1}
Use the fundamental solutions for $d = 2$ and $d = 5$ to find the next three positive solutions of each equation.
:::

::: exercise exr:pell-identity {level=1}
Verify the identity of @prop:pell-composition by multiplying out. Then compose $(9, 4)$ with itself for $d = 5$, and compose the solution $(2, 1)$ of $x^2 - 5y^2 = -1$ with itself.
:::

::: exercise exr:pell-13-29 {level=2}
Use the expansions $\sqrt{13} = [3; \overline{1, 1, 1, 1, 6}]$ and $\sqrt{29} = [5; \overline{2, 1, 1, 2, 10}]$ to find the least positive solutions of $x^2 - d y^2 = -1$ and $x^2 - d y^2 = 1$ for both values of $d$. Check that the second is the square of the first.
:::

::: exercise exr:pell-near-isosceles {level=2}
Find all right triangles with integer sides whose legs are consecutive integers $a$ and $a + 1$. Show that the hypotenuse $c$ satisfies $(2a + 1)^2 - 2c^2 = -1$, and list the first four triangles.
:::

::: exercise exr:pell-recurrence-3 {level=2}
Show that the positive solutions of $x^2 - 3y^2 = 1$ satisfy $x_{n+1} = 4x_n - x_{n-1}$ and $y_{n+1} = 4y_n - y_{n-1}$. Then show that $y_n$ is even exactly when $n$ is even.
:::

::: exercise exr:pell-no-negative {level=2}
Show that $x^2 - d y^2 = -1$ has no solution for $d = 3, 6, 7, 11, 12, 21, 34$. For which of them does a congruence suffice, and for which do you need the period?
:::

::: exercise exr:pell-brahmagupta-two {level=2}
Brahmagupta's rule. Suppose $a^2 - d b^2 = -2$. Show that $x = a^2 + 1$ and $y = ab$ solve $x^2 - d y^2 = 1$. State and prove the rule for $a^2 - d b^2 = 2$. Use it with $9^2 - 83 \cdot 1^2 = -2$, and with the triple $(221, 27, -2)$ of the chakravala for $d = 67$.
:::

::: exercise exr:pell-classes-3 {level=2}
Show that every solution of $x^2 - 3y^2 = -2$ is $\pm(1 + \sqrt 3)(2 + \sqrt 3)^n$ for an integer $n$. How many classes does $x^2 - 3y^2 = 6$ have?
:::

::: exercise exr:pell-prime-negative {level=3}
Let $p \equiv 1 \pmod 4$ be prime and let $(x_1, y_1)$ be the fundamental solution of $x^2 - p y^2 = 1$. Show that $x_1$ is odd. Factor $(x_1 - 1)(x_1 + 1) = p y_1^2$ and show that $x_1 \pm 1 = 2s^2$ and $x_1 \mp 1 = 2p t^2$ for one choice of the sign, with positive integers $s$ and $t$. Rule out one choice by the minimality of $(x_1, y_1)$, and conclude from the other that $s^2 - p t^2 = -1$.
:::

::: exercise exr:pell-chakravala-start {level=3}
Show that the first triple of the chakravala satisfies $|k| < \sqrt d$. Then show that the step of @prop:pell-chakravala also gives $\gcd(b', k') = 1$, so that the next step can be taken.
:::

::: exercise exr:pell-square-triangular {level=3}
Let $u_n$ be the $n$-th square triangular number, with $u_0 = 0$, $u_1 = 1$, $u_2 = 36$. Prove that $u_{n+1} = 34u_n - u_{n-1} + 2$. Use @ex:pell-triangular and @prop:pell-recurrence.
:::

::: exercise exr:pell-group {level=3}
Let $\eta$ be a solution of $x^2 - d y^2 = -1$ with $\eta > 1$ least. Prove that the solutions of $x^2 - d y^2 = \pm 1$ are exactly $\pm\eta^n$ for $n \in \mathbb{Z}$, and that $x^2 - d y^2 = -1$ holds exactly for odd $n$.
:::

::: exercise exr:pell-cattle {level=4 source=lenstra2002}
Follow Lenstra's account of the cattle problem. Solve the seven linear conditions and show that $4657$ must divide $m$. Derive the equation $h^2 - D t^2 = 1$ of @sec:pell-cattle. Explain why the least solution of the cattle problem comes from the fundamental solution of this equation. Then explain why $u^n$, with $u$ the fundamental solution for $D_0 = 4729494$, needs $n$ to be a multiple of 2329.
:::

::: exercise exr:pell-williams {level=4 source=williams1965}
Read how Williams, German and Zarnke solved the cattle problem in 1965, and compare their method with Amthor's as described in @sec:pell-cattle. Why is running the continued fraction of $\sqrt D$ through its full period of 203254 terms a poor plan? Estimate how many 36-bit words an integer with 206545 decimal digits needs.
:::

::: exercise exr:pell-table {level=2 compute=true}
Use the Go function `Fundamental` to compute the fundamental solution for every non-square $d \leq 1000$. Which $d$ gives the largest $x_1$, and how many digits has it? For how many $d \leq 1000$ is the period of $\sqrt d$ odd? Compare the time with `Chakravala`.
:::
