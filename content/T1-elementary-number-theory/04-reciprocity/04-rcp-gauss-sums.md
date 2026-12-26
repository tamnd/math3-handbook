---
title: Gauss sums
---

The second proof of the law needs a new object. Let $p$ be an odd prime and $\zeta = e^{2\pi i/p} = \cos(2\pi/p) + i \sin(2\pi/p)$. Then $\zeta^p = 1$, so $\zeta^a$ depends only on $a$ modulo $p$, and $1, \zeta, \dots, \zeta^{p-1}$ are the corners of a regular polygon with $p$ sides on the unit circle. For an integer $m$ with $p \nmid m$, the sum of the geometric series gives
$$
\sum_{a=0}^{p-1} \zeta^{am} = \frac{\zeta^{pm} - 1}{\zeta^m - 1} = 0.
$$

::: definition def:rcp-gauss-sum
Let $p$ be an odd prime. The **Gauss sum** modulo $p$ is the complex number
$$
g = \sum_{a=1}^{p-1} \left(\frac{a}{p}\right) \zeta^a.
$$
It is the value $g = G(\zeta)$ of the polynomial $G(x) = \sum_{a=1}^{p-1} \left(\frac{a}{p}\right) x^a$, whose coefficients are $\pm 1$.
:::

::: lean def:rcp-gauss-sum
:::

So $g$ adds the corners $\zeta^a$ for the residues $a$ and subtracts them for the nonresidues.

::: example ex:rcp-gauss-five
For $p = 5$ the residues are 1 and 4, so $g = \zeta - \zeta^2 - \zeta^3 + \zeta^4$. Since $\zeta^4 = \overline{\zeta}$ and $\zeta^3 = \overline{\zeta^2}$, this is $2 \cos 72^\circ - 2 \cos 144^\circ$. With $\cos 72^\circ = (\sqrt 5 - 1)/4$ and $\cos 144^\circ = -(\sqrt 5 + 1)/4$,
$$
g = \frac{\sqrt 5 - 1}{2} + \frac{\sqrt 5 + 1}{2} = \sqrt 5.
$$
@fig:rcp-gauss-sum-five draws the four terms as vectors.
:::

::: figure fig:rcp-gauss-sum-five {fig=t1-rcp-gauss-sum-five width=0.5}
The Gauss sum for $p = 5$. The terms $\zeta$ and $\zeta^4$ (blue) are corners of the regular pentagon, and $-\zeta^2$, $-\zeta^3$ (orange) are corners turned by $180^\circ$. Added head to tail, the four vectors end at $\sqrt 5 \approx 2.236$ on the real axis.
:::

For $p = 13$ the residues 1, 3, 4, 9, 10, 12 come in pairs $a$, $13 - a$, since $-1$ is a residue. So
$$
g = 2\bigl(\cos\tfrac{2\pi}{13} + \cos\tfrac{6\pi}{13} + \cos\tfrac{8\pi}{13}\bigr) - 2\bigl(\cos\tfrac{4\pi}{13} + \cos\tfrac{10\pi}{13} + \cos\tfrac{12\pi}{13}\bigr) \approx 3.6056,
$$
and $\sqrt{13} \approx 3.6056$. @fig:rcp-gauss-sum shows the twelve terms. In both examples $g^2 = p$. For $p = 3$, $g = \zeta - \zeta^2 = i\sqrt 3$, and $g^2 = -3$. The general rule is the main result of this section.

::: figure fig:rcp-gauss-sum {fig=t1-rcp-gauss-sum width=0.6}
The twelve terms $\left(\frac{a}{13}\right) \zeta^a$ of the Gauss sum modulo 13, added head to tail. The terms for $a$ and $13 - a$ are mirror images, so the path is symmetric in the vertical line through its midpoint. It ends at $\sqrt{13}$.
:::

## Substitutions

Congruences of polynomials modulo $x^p - 1$ keep track of the rule $\zeta^p = 1$. Two polynomials $A$ and $B$ with integer coefficients are congruent modulo $x^p - 1$ if $A - B = (x^p - 1) U$ for a polynomial $U$ with integer coefficients. Since $x^p - 1$ divides $x^m - x^{m-p}$ for $m \geq p$, every power $x^m$ is congruent to $x^r$, with $r$ the remainder of $m$ modulo $p$. Substituting $x = \zeta$ in such a congruence gives an equation, since $\zeta^p - 1 = 0$.

::: proposition prop:rcp-shift (Gauss sums with a factor)
Let $p \nmid b$. Then $G(x^b) \equiv \left(\frac{b}{p}\right) G(x)$ modulo $x^p - 1$. Hence
$$
\sum_{a=1}^{p-1} \left(\frac{a}{p}\right) \zeta^{ab} = \left(\frac{b}{p}\right) g.
$$
:::

::: proof
$G(x^b) = \sum_a \left(\frac{a}{p}\right) x^{ab}$, and $x^{ab} \equiv x^{c}$ with $c \equiv ab \pmod p$, $0 < c < p$. As $a$ runs through $1, \dots, p - 1$, so does $c$, since $b$ is a unit. By @prop:qres-multiplicative, $\left(\frac{c}{p}\right) = \left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$, so $\left(\frac{a}{p}\right) = \left(\frac{b}{p}\right)\left(\frac{c}{p}\right)$. Hence $G(x^b) \equiv \left(\frac{b}{p}\right) \sum_c \left(\frac{c}{p}\right) x^c$. For the second claim, put $x = \zeta$.
:::

## The square of a Gauss sum

Let $\Phi_p(x) = 1 + x + x^2 + \dots + x^{p-1}$. Then $(x - 1) \Phi_p(x) = x^p - 1$, and $\Phi_p(\zeta) = 0$, by the sum above with $m = 1$.

::: theorem thm:rcp-gauss-sum-square (The square of a Gauss sum)
Let $p$ be an odd prime. Then
$$
G(x)^2 \equiv \left(\frac{-1}{p}\right) \bigl(p - \Phi_p(x)\bigr) \pmod{x^p - 1}, \qquad g^2 = \left(\frac{-1}{p}\right) p.
$$
:::

::: proof
Write $\varepsilon = \left(\frac{-1}{p}\right)$. Expand $G(x)^2 = \sum_{a, b} \left(\frac{ab}{p}\right) x^{a+b}$ and reduce the exponents modulo $p$. The coefficient of $x^m$, for $0 \leq m < p$, becomes $c_m = \sum_{a} \left(\frac{a(m - a)}{p}\right)$, a sum over all $a$ modulo $p$, since the terms with $a \equiv 0$ or $a \equiv m$ are 0.

For $m = 0$: $\left(\frac{-a^2}{p}\right) = \varepsilon$ for each of the $p - 1$ units $a$, so $c_0 = \varepsilon (p - 1)$.

For $m \not\equiv 0$: put $a = mt$. As $a$ runs through the classes modulo $p$, so does $t$, and $a(m - a) = m^2 t(1 - t)$. So
$$
c_m = \sum_t \left(\frac{t(1 - t)}{p}\right) = \varepsilon \sum_t \left(\frac{t^2 - t}{p}\right) = \varepsilon \sum_t \left(\frac{4t^2 - 4t}{p}\right) = \varepsilon \sum_t \left(\frac{(2t - 1)^2 - 1}{p}\right).
$$
As $t$ runs through the classes, so does $2t - 1$, so @prop:qres-quadratic-sum with $a = -1$ gives $c_m = -\varepsilon$. Hence
$$
G(x)^2 \equiv \varepsilon (p - 1) - \varepsilon (x + x^2 + \dots + x^{p-1}) = \varepsilon \bigl(p - \Phi_p(x)\bigr).
$$
Put $x = \zeta$ and use $\Phi_p(\zeta) = 0$ to get $g^2 = \varepsilon p$.
:::

So $g = \pm\sqrt p$ for $p \equiv 1 \pmod 4$ and $g = \pm i \sqrt p$ for $p \equiv 3 \pmod 4$. Gauss knew this in 1801, but the sign took him four more years. He proved in 1805 that the sign is always $+$, and he published the proof in 1811. The examples $p = 3, 5, 13$ above agree. The square root $\sqrt{\pm p}$ is now written as a sum of roots of unity, and this is the fact that the next section turns into a proof of the law.

::: check chk:rcp-gauss-sums
1. Write the Gauss sum modulo 7 as a sum of powers of $\zeta$, and say what $g^2$ is.
2. For $p = 5$ and $b = 2$, check @prop:rcp-shift: write out $\sum_a \left(\frac{a}{5}\right) \zeta^{2a}$.
3. Find the coefficient $c_m$ of the proof for $p = 5$ and $m = 1$ by listing the terms.
:::
