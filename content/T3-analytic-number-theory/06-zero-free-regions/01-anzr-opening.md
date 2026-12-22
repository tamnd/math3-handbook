---
title: How near can a zero come?
---

## What one zero costs

Suppose that $\zeta(s)$ had a zero $\rho = \beta + i\gamma$. By Section 3.3 a zero on the line $\sigma = 1$ would make a wave in $\psi(x)$ of the same order as $x$. A zero with $\beta < 1$ makes a wave of size $\frac{x^\beta}{|\rho|}$, and Chapter 7 proves this. Compared with the main term $x$, its size is $\frac{x^{\beta - 1}}{|\rho|}$. The table has the factor $x^{\beta - 1}$, and you can check it by hand.

| $\beta$ | $x = 10^6$ | $x = 10^{12}$ | $x = 10^{24}$ |
|---|---|---|---|
| $\frac12$ | $0.001$ | $0.000001$ | $10^{-12}$ |
| $0.9$ | $0.2512$ | $0.0631$ | $0.00398$ |
| $0.99$ | $0.8710$ | $0.7586$ | $0.5754$ |
| $1$ | $1$ | $1$ | $1$ |

Each single wave with $\beta < 1$ dies out in the end. But there are infinitely many zeros. If their real parts came arbitrarily near to $1$ with no control, there would be no moment after which all waves are small. This is why the theorem on the line $\sigma = 1$ gives an asymptotic formula and no error term.

## A region is enough

The factor $\frac{1}{|\rho|}$ helps. A zero at a large height makes a small wave, even if it is near the line. So it is enough to know that the zeros stay away from the line at small heights, and we can allow them to come nearer as $|\gamma|$ grows.

Let $c > 0$, and suppose that every zero has $\beta \le 1 - \frac{c}{\log|\gamma|}$. For the zeros with $|\gamma| \le T$ the factor $x^{\beta - 1}$ is at most $x^{-c/\log T} = e^{-c \log x/\log T}$. For the zeros above $T$ we have $\frac{1}{|\rho|} < \frac1T$. The two bounds are equal for $\log T = \sqrt{c \log x}$. Then both are
$$ e^{-\sqrt{c \log x}} . $$ {#eq:anzr-error-shape}
This is a rough count, since it treats the sum over the zeros like one zero. Chapter 7 does it with care, and the shape stays. The next table has the values for $c = \frac{1}{5.69693}$, a constant from Section 6.3.

| $x$ | $10^{10}$ | $10^{20}$ | $10^{50}$ | $10^{100}$ | $10^{1000}$ |
|---|---|---|---|---|---|
| $e^{-\sqrt{c \log x}}$ | $0.134$ | $0.0582$ | $0.0112$ | $0.00173$ | $1.86 \cdot 10^{-9}$ |
| $x^{-1/2}$ | $10^{-5}$ | $10^{-10}$ | $10^{-25}$ | $10^{-50}$ | $10^{-500}$ |

The error goes to $0$ faster than any power of $\frac{1}{\log x}$, but slower than any power of $\frac1x$. The second row is what the zeros on $\sigma = \frac12$ would give.

## Knowledge and proof

The first $100$ zeros with $\gamma > 0$ go up to $\gamma = 236.5242$, and all of them have the real part $\frac12$. So nobody has seen a zero near the line $\sigma = 1$. The best that is proved for all heights is a thin strip whose width goes to $0$.

At the height $236.5$ the strip of Kadiri has the width $0.0321$, and the one that we prove has the width $0.0000446$. The gap from there to $\frac12$ is the subject of the rest of the book.

::: check chk:anzr-opening
1. For which $\beta$ is $x^{\beta - 1} = \frac1{10}$ at $x = 10^{12}$?
2. Suppose that all zeros satisfy $\beta \le 0.99$. Which power of $x$ replaces @eq:anzr-error-shape?
3. Can $c$ in $\beta \le 1 - \frac{c}{\log|\gamma|}$ be larger than $1.4$, if you know the zero $\frac12 + 14.1347i$?
:::
