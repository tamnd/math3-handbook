---
title: Exercises
---

::: exercise exr:cfr-expand-rationals {level=1}
Expand $355/113$, $89/55$ and $-17/5$ as continued fractions, and list the convergents of each.
:::

::: exercise exr:cfr-sqrt-small {level=1}
Expand $\sqrt 3$ and $\sqrt 7$ with the recurrence of @prop:cfr-sqrt-algorithm. List their convergents $p/q$ with $q < 50$, and compute $p^2 - d q^2$ for each.
:::

::: exercise exr:cfr-linear {level=1}
Use the convergents of $43/19$ to find all integer solutions of $43x - 19y = 5$. Then find all integer solutions of $89x + 55y = 1$.
:::

::: exercise exr:cfr-value {level=2}
Find the value of $[1; \overline{2, 3}]$ in the form $(P + \sqrt d)/Q$.
:::

::: exercise exr:cfr-constant {level=2}
Let $a \geq 1$ be an integer. Prove that $[a; a, a, \dots] = \bigl(a + \sqrt{a^2 + 4}\bigr)/2$. Which values of $a$ give $\varphi$ and $1 + \sqrt 2$?
:::

::: exercise exr:cfr-sqrt-families {level=2}
Let $a \geq 1$ be an integer. Prove that $\sqrt{a^2 + 1} = [a; \overline{2a}]$ and $\sqrt{a^2 + 2} = [a; \overline{a, 2a}]$. Find a similar formula for $\sqrt{a^2 - 1}$ with $a \geq 2$.
:::

::: exercise exr:cfr-between {level=2}
Let $p_n/q_n$ and $p_{n+1}/q_{n+1}$ be consecutive convergents of $x$, and let $p/q$ with $q \geq 1$ lie strictly between them. Prove that $q > q_{n+1}$. Which fraction between them has the least denominator?
:::

::: exercise exr:cfr-reverse {level=2}
Let $a_0 \geq 1$. Prove that $p_n/p_{n-1} = [a_n; a_{n-1}, \dots, a_0]$ for $n \geq 0$ and $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1]$ for $n \geq 1$. Check both for $67/29$ with $n = 3$.
:::

::: exercise exr:cfr-periods {level=2 compute=true}
Use `Sqrt` to compute the length of the period of $\sqrt d$ for each non-square $d \leq 10^5$. How many of the lengths are odd? Which $d$ has the longest period?
:::

::: exercise exr:cfr-best-converse {level=3}
Let $x$ be irrational. Prove that every best approximation of $x$ is a convergent of $x$. Is $p_0/q_0$ always a best approximation?
:::

::: exercise exr:cfr-two-consecutive {level=3}
Let $x$ be irrational. Prove that of two consecutive convergents $p_n/q_n$ and $p_{n+1}/q_{n+1}$, at least one satisfies $|x - p/q| < 1/(2q^2)$. Use that $x$ lies between them.
:::

::: exercise exr:cfr-gauss-measure {level=3}
Let $x$ be a random number in $(0, 1)$ with $P(x \leq t) = \log_2(1 + t)$ for $0 \leq t \leq 1$. Prove that $1/x - \lfloor 1/x \rfloor$ has the same distribution. Then prove that $P(\lfloor 1/x \rfloor = k) = \log_2\bigl(1 + \frac{1}{k(k + 2)}\bigr)$. Explain why this fits @prop:cfr-gauss-kuzmin.
:::

::: exercise exr:cfr-hurwitz-proof {level=4 source=hurwitz1891}
Prove the first claim of @prop:cfr-hurwitz: of three consecutive convergents of $x$, at least one satisfies $|x - p/q| < 1/(\sqrt 5\, q^2)$. Suppose that $p_n/q_n$ and $p_{n+1}/q_{n+1}$ both fail. Show that $\lambda = q_{n+1}/q_n$ satisfies $\lambda + 1/\lambda \leq \sqrt 5$, so $\lambda < \varphi$. Then show that $p_{n+2}/q_{n+2}$ cannot fail too. Hurwitz's own proof uses Farey fractions.
:::

::: exercise exr:cfr-galois {level=4 source=galois1829}
Prove @prop:cfr-galois in four steps. First, if $x$ is reduced, then so is $x_1$. Second, if $x$ is reduced, then $a_0 = \lfloor -1/x_1' \rfloor$, so $x_1$ fixes $x$. Third, combine this with @thm:cfr-lagrange-periodic. Fourth, for $x = [\overline{a_0; \dots, a_{k-1}}]$, show that $x'$ is a root in $(-1, 0)$ of $q_{k-1} t^2 + (q_{k-2} - p_{k-1}) t - p_{k-2}$, and transpose the matrix product of @sec:cfr-convergents for the reversed period.
:::

::: exercise exr:cfr-niven {level=4 source=niven1947}
Niven's proof that $\pi$ is irrational. Suppose $\pi = a/b$ with positive integers $a$ and $b$. Let $f(x) = x^n (a - bx)^n/n!$ and $F = f - f'' + f^{(4)} - \cdots + (-1)^n f^{(2n)}$. Prove that $f$ and all its derivatives take integer values at 0 and at $\pi$. Prove that $\int_0^\pi f(x) \sin x \, dx = F(\pi) + F(0)$. Then show that this integral lies strictly between 0 and 1 for large $n$.
:::
