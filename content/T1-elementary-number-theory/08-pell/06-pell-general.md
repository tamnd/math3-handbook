---
title: Negative and general Pell equations
---

## The negative equation

The equation $x^2 - d y^2 = -1$ is the **negative Pell equation**. For $d = 2$ it has the solution $(1, 1)$, while for $d = 3$ it has none: a square is $0$ or $1$ modulo 3, so $x^2 \equiv -1 \pmod 3$ is impossible. The continued fraction decides every case.

::: theorem thm:pell-negative (The negative Pell equation)
The equation $x^2 - d y^2 = -1$ has an integer solution if and only if the period of $\sqrt d$ has odd length $k$. Then its least positive solution $\eta = p_{k-1} + q_{k-1}\sqrt d$ satisfies $\eta^2 = \varepsilon$.
:::

::: proof
A solution has $y \neq 0$, so changing signs gives a positive one. By @thm:pell-from-cf the positive solutions of $\pm 1$ are $(p_{jk-1}, q_{jk-1})$ with the sign $(-1)^{jk}$. If $k$ is even every sign is $+1$, and there is no solution of $-1$. If $k$ is odd, $j = 1$ gives the least positive solution $\eta$ of $-1$, and $j = 2$ gives $\varepsilon$. Now $\eta^2 > 1$ has norm $(-1)^2 = 1$, so $\eta^2 = \varepsilon^n$ with $n \geq 1$ by @thm:pell-all-solutions. Since $1 < \eta < \varepsilon$, we get $\eta^2 < \varepsilon^2$, so $n = 1$.
:::

For $d = 61$ this gives $\eta = 29718 + 3805\sqrt{61}$ and $\eta^2 = 1766319049 + 226153980\sqrt{61}$. @fig:pell-period-parity shows the $d \leq 100$ with an odd period. A simple condition rules many out.

::: figure fig:pell-period-parity {fig=t1-pell-period-parity width=0.95}
The numbers $d \leq 100$ for which $x^2 - d y^2 = -1$ has a solution, in orange, and the squares, in grey. The small figure in each cell is the length of the period of $\sqrt d$; it is odd exactly in the orange cells. Every prime $p \equiv 1 \pmod 4$ is orange.
:::

If $x^2 - d y^2 = -1$, then $x^2 \equiv -1$ modulo each prime $p \mid d$. By the supplementary law (@thm:qres-supplements), $-1$ is a square modulo an odd prime $p$ only for $p \equiv 1 \pmod 4$. Also $x^2 \equiv -1 \pmod 4$ is impossible. So a $d$ with $4 \mid d$, or with a prime factor $p \equiv 3 \pmod 4$, has no solution. The converse fails: $d = 34 = 2 \cdot 17$ passes this test, but $\sqrt{34} = [5; \overline{1, 4, 1, 10}]$ has an even period. For a prime $d = p \equiv 1 \pmod 4$ there is always a solution (@exr:pell-prime-negative).

## The general equation

Now let $N \neq 0$ be any integer and consider $x^2 - d y^2 = N$. Multiplying a solution $\beta = x + y\sqrt d$ by a solution $\varepsilon^n$ of Pell's equation gives another, since $N(\beta \varepsilon^n) = N(\beta)$. We call two solutions of norm $N$ equivalent if their quotient is $\pm\varepsilon^n$. Each class contains a solution in a window of bounded size.

::: proposition prop:pell-general-classes (Classes of solutions)
Let $N \neq 0$. Every solution $\alpha > 0$ of $N(\alpha) = N$ in $\mathbb{Z}[\sqrt d]$ is $\beta \varepsilon^n$ for a unique $n \in \mathbb{Z}$ and a unique solution $\beta$ with
$$
\sqrt{|N|} \leq \beta < \varepsilon \sqrt{|N|} .
$$
Such a $\beta = u + v\sqrt d$ has $|u| \leq (\varepsilon + 1)\sqrt{|N|}/2$ and $|v| \leq (\varepsilon + 1)\sqrt{|N|}/(2\sqrt d)$. So there are finitely many classes, and the window gives one solution in each.
:::

::: proof
As in @thm:pell-all-solutions, there is a unique $n$ with $\varepsilon^n \sqrt{|N|} \leq \alpha < \varepsilon^{n+1} \sqrt{|N|}$. Put $\beta = \alpha \varepsilon^{-n}$; it has norm $N$ and lies in the window. Then $|\beta'| = |N|/\beta$ lies in $(\sqrt{|N|}/\varepsilon, \sqrt{|N|}]$. So $|u| = |\beta + \beta'|/2$ and $|v| = |\beta - \beta'|/(2\sqrt d)$ are at most $(\varepsilon + 1)\sqrt{|N|}/2$ and $(\varepsilon + 1)\sqrt{|N|}/(2\sqrt d)$. Two solutions in the window that differ by a factor $\varepsilon^j$ have $j = 0$, since the window is shorter than a factor $\varepsilon$.
:::

To find all solutions, list the finitely many $(u, v)$ allowed by the bounds, keep those of norm $N$, and multiply each by $\pm\varepsilon^n$. If the list is empty, the equation has no solution.

::: example ex:pell-general-7 (The equation $x^2 - 2y^2 = 7$)
Here $\varepsilon = 3 + 2\sqrt 2 \approx 5.83$ and $\sqrt 7 \approx 2.65$, so $|v| \leq 6.83 \cdot 2.65/(2\sqrt 2) < 6.4$. Trying $v = 0, \dots, 6$, the numbers $7 + 2v^2$ are squares only for $v = 1$ and $v = 3$. The window $[2.65, 15.42)$ contains $3 + \sqrt 2 \approx 4.41$ and $5 + 3\sqrt 2 \approx 9.24$, but not $3 - \sqrt 2$ or $5 - 3\sqrt 2$. So there are two classes, and every solution is $\pm(3 + \sqrt 2)\varepsilon^n$ or $\pm(5 + 3\sqrt 2)\varepsilon^n$. @fig:pell-general shows them.
:::

::: figure fig:pell-general {fig=t1-pell-general width=0.7}
The right branch of $x^2 - 2y^2 = 7$ with its lattice points. The class of $3 + \sqrt 2$ is blue and the class of $5 + 3\sqrt 2$ is orange; the window representatives $(3, 1)$ and $(5, 3)$ are drawn larger. Moving up the branch, the colours alternate.
:::

The conjugate of a class is a class too: $3 - \sqrt 2 = (5 + 3\sqrt 2)\varepsilon^{-1}$, so here the two classes are conjugate to each other. For $N = \pm 1$ there is one class, by @thm:pell-all-solutions. Chapter 9 meets other equations of degree 2, and T2 explains the classes through ideals in quadratic fields.

::: check chk:pell-general
1. Show that $x^2 - 7y^2 = -1$ has no solution in two ways: modulo 7, and with the period of $\sqrt 7$.
2. Is $\sqrt{17}$ of odd period? Find the least positive solution of $x^2 - 17y^2 = -1$.
3. Find the window bound on $|v|$ for $x^2 - 3y^2 = -2$.
:::
