---
title: Waves in the primes
---

Here are the first values of the difference $\psi(x) - x$.

| $x$ | $10$ | $20$ | $30$ | $40$ | $50$ | $60$ | $70$ | $80$ | $90$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\psi(x) - x$ | $-2.17$ | $-0.73$ | $-1.52$ | $-3.79$ | $-0.51$ | $-2.47$ | $-3.46$ | $-0.54$ | $-0.53$ | $-5.95$ |

No rule is visible. We now add a few waves to the function $x$, and we ask later where they come from.

## One wave

Take the first zero $\rho = \frac12 + i\gamma_\rho$ of $\zeta(s)$ above the real axis, with $\gamma_\rho = 14.134725$, and its conjugate $\bar\rho$. For $x > 0$ the numbers $\frac{x^\rho}{\rho}$ and $\frac{x^{\bar\rho}}{\bar\rho}$ are conjugate, so their sum is real. Write $\rho = |\rho| e^{i\alpha}$ and $x^\rho = \sqrt x \, e^{i\gamma_\rho \log x}$. Then
$$ \frac{x^\rho}{\rho} + \frac{x^{\bar\rho}}{\bar\rho} = \frac{2 \sqrt x}{|\rho|} \cos( \gamma_\rho \log x - \alpha ) , \qquad \alpha = \arg \rho = \arctan 2\gamma_\rho . $$ {#eq:anxf-wave}
This is a wave in the variable $\log x$. Its period is $\frac{2\pi}{\gamma_\rho}$, and its size is $\frac{2}{|\rho|}$ times $\sqrt x$. The angle $\alpha$ is a little less than $\frac\pi2$. So the wave is close to $\frac{2\sqrt x}{\gamma_\rho} \sin(\gamma_\rho \log x)$.

| zero | $\gamma_\rho$ | amplitude $\frac{2}{\lvert \rho \rvert}$ | period in $\log x$ |
| --- | --- | --- | --- |
| 1 | $14.134725$ | $0.1414$ | $0.4445$ |
| 2 | $21.022040$ | $0.0951$ | $0.2989$ |
| 3 | $25.010858$ | $0.0799$ | $0.2512$ |

If $x$ grows by the factor $e^{0.4445} = 1.56$, then the first wave goes once up and down. @fig:anxf-waves shows the three waves and their sum.

::: figure fig:anxf-waves {fig=t3-anxf-waves width=0.95}
Upper part: the first three waves of @eq:anxf-wave divided by $\sqrt x$, against $\log x$: first (solid), second (dashed) and third (dotted). Lower part: minus the sum of the three waves (thick blue curve) and $\frac{\psi(x) - x}{\sqrt x}$ (thin black line with jumps).
:::

::: example ex:anxf-first-wave (Ten waves at x = 20.5)
We start with the smooth function
$$ x - \log 2\pi - \tfrac12 \log\Big( 1 - \frac{1}{x^2} \Big) , $$ {#eq:anxf-smooth-part}
which this chapter will explain. At $x = 20.5$ it is $18.6633$. The first wave has the amplitude $0.1414 \cdot \sqrt{20.5} = 0.6402$. Its angle is $14.134725 \cdot 3.0204 - 1.5354 = 41.157$, and the cosine of this number is $-0.950$. So the wave is $-0.608$, and we subtract it.

| waves subtracted | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| result | $18.6633$ | $19.2717$ | $18.9985$ | $18.9389$ | $19.1537$ | $19.3905$ | $19.6556$ |

The true value is $\psi(20.5) = \log 232\,792\,560 = 19.2657$. The first wave repairs almost the whole error. The next ones are smaller and go up and down around the true value.
:::

## The question

The curves in @fig:anxf-opening are the function @eq:anxf-smooth-part minus the first 10 and 50 waves. They follow all jumps of $\psi(x)$, up to a certain sharpness. A sum of ten continuous functions cannot jump, but it becomes steep near the primes.

Where do the waves come from? Chapter 1 has the bridge: $\sum \Lambda(n) n^{-s} = -\frac{\zeta'}{\zeta}(s)$. A zero $\rho$ of $\zeta(s)$ is a pole of the right side. If we can write $\psi(x)$ as an integral of $-\frac{\zeta'}{\zeta}(s)$, then the residue theorem turns each pole into a term. The pole at $s = 1$ gives the main term $x$, and the zeros give the waves.

This plan has three parts. Section 7.2 finds the integral. Sections 7.3 and 7.4 count the zeros and find paths that pass between them. Section 7.5 moves the integral. The rest of the chapter uses the result.

::: check chk:anxf-opening
1. What are the period in $\log x$ and the amplitude of the wave of a zero with $\gamma_\rho = 100$?
2. The first wave of $\frac{\psi(x) - x}{\sqrt x}$ has a maximum near $x = 20.05$. Near which larger $x$ is its next maximum?
3. Suppose that a zero had $\beta_\rho = 0.9$. How would the size of its wave grow with $x$?
:::
