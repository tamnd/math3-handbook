---
title: Exercises
---

::: exercise exr:mrdp-odd-composites {level=1}
Show that the set of odd composite numbers is Diophantine. Give one polynomial equation for it.
:::

::: exercise exr:mrdp-order {level=1}
Show that $x \le y$ is a Diophantine relation, and that so are $z = \max(x, y)$ and $z = \min(x, y)$.
:::

::: exercise exr:mrdp-descent {level=1}
The pair $(97, 56)$ solves $x^2 - 3 y^2 = 1$. Apply the descent step of @thm:mrdp-pell-solutions until you reach $(1, 0)$. Which index $n$ does $(97, 56)$ have?
:::

::: exercise exr:mrdp-coprime {level=2}
Show that $\{ (a, b) : \gcd(a, b) = 1 \}$ is Diophantine. Treat $a = 0$ or $b = 0$ separately.
:::

::: exercise exr:mrdp-not-divides {level=2}
Show that the relation "$x$ does not divide $y$" is Diophantine. Take care with $x = 0$.
:::

::: exercise exr:mrdp-double {level=2}
Use the addition formulas to show $x_{2n} = 2 x_n^2 - 1$ and $y_{2n} = 2 x_n y_n$. Compute $x_6(2)$ and $y_6(2)$ from $x_3(2) = 26$ and $y_3(2) = 15$.
:::

::: exercise exr:mrdp-mod-a {level=2}
Show that $x_n(a) \equiv 1 \pmod{a - 1}$ and $x_n(a) \equiv (-1)^n \pmod{a + 1}$ for all $n$.
:::

::: exercise exr:mrdp-power-two {level=2}
Show that the set of numbers that are not powers of $2$ is Diophantine. Then show, with @thm:mrdp-exponential, that the powers of $2$ form a Diophantine set too.
:::

::: exercise exr:mrdp-primes-bounded {level=2}
Show that the primes form a Diophantine set by @cor:mrdp-bounded and @exr:mrdp-not-divides, without Wilson's theorem or @thm:mrdp-mrdp.
:::

::: exercise exr:mrdp-register-small {level=2}
The one-line program $\mathrm{dec}(1, 2)$ is in normal form. For the input $x = 3$ write down $s$, the least $K$ of @alg:mrdp-arithmetize, and the numbers $I$, $R_1$, $Z_1$, $L_1$, $L_2$, $M_1$. Check condition (9) of @prop:mrdp-register.
:::

::: exercise exr:mrdp-pell-units {level=3}
Give a second proof of @thm:mrdp-pell-solutions. Show that a solution $(x, y) \ne (1, 0)$ in $\mathbb{N}^2$ has $x + y \sqrt{d} \ge a + \sqrt{d}$. Then show that $x + y \sqrt{d}$ lies in some interval $[\varepsilon^n, \varepsilon^{n + 1})$ with $\varepsilon = a + \sqrt{d}$, and divide by $\varepsilon^n$.
:::

::: exercise exr:mrdp-gcd-y {level=3}
Show that $\gcd(y_m, y_n) = y_{\gcd(m, n)}$ for the Pell sequence of any $a \ge 2$.
:::

::: exercise exr:mrdp-infinitely-many {level=3}
Show that no algorithm decides whether a polynomial equation with integer coefficients has infinitely many solutions in $\mathbb{N}$.
:::

::: exercise exr:mrdp-positive {level=3}
Show that no algorithm decides whether a polynomial equation with integer coefficients has a solution in positive integers.
:::

::: exercise exr:mrdp-matiyasevich1970 {level=4 source=matiyasevich1970}
Matiyasevich used the Fibonacci numbers $F_0 = 0$, $F_1 = 1$, $F_{n + 2} = F_{n + 1} + F_n$. Show that $F_{n + 1}^2 - F_{n + 1} F_n - F_n^2 = (-1)^n$, and that the solutions in $\mathbb{N}$ of $y^2 - xy - x^2 = \pm 1$ with $x \le y$ are the pairs $(F_n, F_{n + 1})$. Then show that $F_n^2 \mid F_m$ implies $F_n \mid m$ for $n \ge 3$.
:::

::: exercise exr:mrdp-davis1973 {level=3 source=davis1973}
Davis proved that the primes are Diophantine from $p > 1$ and $\gcd((p - 1)!, p) = 1$. Carry this out with @prop:mrdp-binomial. Show that the set of $p$ with $p$ and $p + 2$ both prime is Diophantine. Why does this not decide whether there are infinitely many twin primes?
:::

::: exercise exr:mrdp-compute {level=2 compute=true}
Use the Go package `examples/F5/dioph`.

1. Run `CheckPell(a, 50)` for $2 \le a \le 20$. Which parts of @prop:mrdp-congruences does it check?
2. Run `Arithmetize` on `EvenNormal` with the inputs $0, 2, \dots, 10$, and `Check` each result. How does $s$ depend on $x$?
3. Change one digit of $R_1$ for the input $4$ and run `Check`. Which condition fails?
:::

::: exercise exr:mrdp-lean {level=2 lean=true}
In Lean with Mathlib, prove `(26 : ℤ) ^ 2 - 3 * 15 ^ 2 = 1` by `norm_num`. Then use `Pell.pell_eq` to prove the identity $x_n^2 - 3 y_n^2 = 1$ for every pair `Pell.xn` and `Pell.yn` with $a = 2$.
:::

::: lean exr:mrdp-lean
:::
