---
title: Rounding errors
---

A transform of length $2^{20}$ takes some $10^8$ operations in floating-point arithmetic, and nearly each of them rounds. Do the errors grow until nothing is left? No: the relative error grows only like the number of stages, $\log_2 N$.

We use the model of C3 (@lem:bks-gamma-rules). Each real operation returns the exact result times $1 + \delta$ with $\lvert \delta \rvert \le u$, where $u$ is the [[unit-roundoff|unit roundoff]], and $\gamma_n = \frac{nu}{1 - nu}$. Nothing overflows or underflows. The twiddle factors are computed too, and we must say how well. We assume that each computed factor $\hat w$ of an exact factor $w$ satisfies $\lvert \hat w - w \rvert \le \mu$. If the real and the imaginary part are the exact ones, correctly rounded, then $\mu = u$ is allowed.

::: theorem thm:fftp-rounding (Error of the radix-2 transform) {lean="none: Mathlib has no model of floating point arithmetic with unit roundoff, so the error bound for the radix-2 transform has no statement there"}
Let $N = 2^t$, let $2u < 1$, and let $\hat X$ be the result of the radix-2 transform of $x$ in this arithmetic, with twiddle factors in error by at most $\mu$. Let
$$ \eta = (1 + \mu)(1 + \sqrt2\, \gamma_2)(1 + u) - 1 . $$ {#eq:fftp-eta}
If $t\eta < 1$, then
$$ \lVert \hat X - X \rVert_2 \le \big( (1 + \eta)^t - 1 \big)\, \lVert X \rVert_2 \le \frac{t \eta}{1 - t\eta}\, \lVert X \rVert_2 . $$ {#eq:fftp-round}
For $\mu = u$ we have $\eta \approx (2 + 2\sqrt2)\, u \approx 4.83\, u$. So the relative error is at most about $4.83\, u \log_2 N$.
:::

::: proof
By @thm:fagr-fft the transform orders the entries of $x$ and then goes through $t$ stages. Each stage is a set of $\frac N2$ [[butterfly-operation|butterflies]] $(a, b) \mapsto (a + wb, a - wb)$ with $\lvert w \rvert = 1$, and each number enters one of them. We have
$$ \lvert a + wb \rvert^2 + \lvert a - wb \rvert^2 = 2 \lvert a \rvert^2 + 2 \lvert b \rvert^2 , $$ {#eq:fftp-butterfly}
so a stage is $\sqrt2$ times a unitary map.

*One product.* Let $\hat w = c + is$ and $b = f + ig$. The computed real part of $\hat w b$ is $cf(1 + \theta) - sg(1 + \theta')$ with $\lvert \theta \rvert, \lvert \theta' \rvert \le \gamma_2$, one rounding for the product and one for the sum. The imaginary part is similar. So the two errors are at most $\gamma_2 (\lvert cf \rvert + \lvert sg \rvert)$ and $\gamma_2 (\lvert cg \rvert + \lvert sf \rvert)$. The sum of the squares of the two bounds is
$$ \gamma_2^2 \big( (c^2 + s^2)(f^2 + g^2) + 4 \lvert cfsg \rvert \big) \le 2 \gamma_2^2\, \lvert \hat w \rvert^2 \lvert b \rvert^2 , $$
because $2 \lvert cs \rvert \le c^2 + s^2$ and $2 \lvert fg \rvert \le f^2 + g^2$. So the computed product $q$ satisfies $\lvert q - \hat w b \rvert \le \sqrt2\, \gamma_2 (1 + \mu) \lvert b \rvert$. With $\lvert \hat w b - wb \rvert \le \mu \lvert b \rvert$ we get $\lvert q - wb \rvert \le \zeta \lvert b \rvert$, where $1 + \zeta = (1 + \mu)(1 + \sqrt2\, \gamma_2)$.

*One butterfly.* The pair $(a + q, a - q)$ differs from $(a + wb, a - wb)$ by $(q - wb)(1, -1)$, which has the norm $\sqrt2\, \lvert q - wb \rvert \le \sqrt2\, \zeta\, \lVert (a, b) \rVert$. The two complex sums are rounded in each real part, and this changes the pair by at most $u$ times its norm. That norm is $\sqrt2\, \lVert (a, q) \rVert \le \sqrt2\, (1 + \zeta) \lVert (a, b) \rVert$. The total error of the butterfly is at most $\sqrt2\, (\zeta + u(1 + \zeta)) \lVert (a, b) \rVert = \sqrt2\, \eta\, \lVert (a, b) \rVert$.

*All stages.* Let $v_s$ be the exact vector after $s$ stages and $\hat v_s$ the computed one. The exact stage applied to $\hat v_{s-1} - v_{s-1}$ multiplies its norm by $\sqrt2$. The new error of the stage is at most $\sqrt2\, \eta\, \lVert \hat v_{s-1} \rVert$, by the sum over the butterflies. Since $\lVert v_s \rVert = \sqrt2\, \lVert v_{s-1} \rVert$, the relative errors $\varepsilon_s = \lVert \hat v_s - v_s \rVert / \lVert v_s \rVert$ satisfy
$$ \varepsilon_s \le \varepsilon_{s-1} + \eta (1 + \varepsilon_{s-1}) , \qquad \text{so} \qquad 1 + \varepsilon_s \le (1 + \eta)(1 + \varepsilon_{s-1}) . $$
With $\varepsilon_0 = 0$ this gives $1 + \varepsilon_t \le (1 + \eta)^t \le e^{t\eta} \le \frac{1}{1 - t\eta}$. (For $x = 0$ all is $0$.)
:::

The growth is slow because each number goes through only $t$ stages, and a unitary map does not enlarge the errors that are already there. The sum @eq:fftp-dft in its plain form has chains of $N$ additions, and a bound of the same kind contains $N$ in the place of $\log_2 N$.

In single precision $u = 2^{-24}$. For $N = 2^{16}$ the bound is $4.6 \cdot 10^{-6}$. The proof in [@higham2002, Chapter 24] groups the errors in another way, with $1 + 4\sqrt2$ in the place of $2 + 2\sqrt2$ for $\mu = u$, and the bound becomes $6.3 \cdot 10^{-6}$. @fig:fftp-rounding compares with measured errors for random complex signals. They are about 30 times smaller, $1.6 \cdot 10^{-7}$ at $N = 2^{16}$, because errors of different signs cancel. In double precision, a transform of the length $2^{20}$ has a relative error of at most $1.07 \cdot 10^{-14}$.

::: figure fig:fftp-rounding {fig=c6-fftp-rounding width=0.95}
Relative error of the radix-2 transform in single precision in the 2-norm, for one random complex signal of each length (dots). The solid line is the bound @eq:fftp-round with $\mu = u$. The dashed line is $u \log_2 N$, and the dotted line is $u$. Both axes are logarithmic.
:::

The theorem says that the whole vector is accurate, not each entry. An entry $X[k]$ that is much smaller than the others can have a large relative error. A tone far below $-140$ dB relative to the norm of the whole spectrum can be lost in errors of the relative size $10^{-7}$.

::: pitfall pit:fftp-twiddle-recursion (Twiddle factors by repeated products)
It is tempting to compute $w^{k+1} = w^k \cdot w$ and to save the calls of sine and cosine. Then the error $\mu$ grows with $k$, in the worst case like $ku$. For $k$ up to $\frac N2$ this destroys the bound, since @eq:fftp-eta contains $\mu$ in full. Compute each factor by itself, or by formulas with order $\log_2 k$ products.
:::

::: check chk:fftp-rounding
1. By which factor does the bound grow from $N = 2^{10}$ to $N = 2^{20}$?
2. The inverse transform is the same algorithm with conjugate factors and a division by $N$. Bound the relative error of a transform followed by its inverse, to first order in $u$.
3. The transform of the signal $x[n] = e^{2\pi i n/N}$ is $N$ at bin 1 and $0$ elsewhere. The program prints the modulus $4 \cdot 10^{-4}$ at bin 5, in single precision with $N = 2^{16}$. Does this contradict the theorem?
:::
