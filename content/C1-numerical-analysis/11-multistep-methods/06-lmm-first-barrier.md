---
title: The first Dahlquist barrier
---

A $k$-step method has $2k + 1$ free coefficients, and order $p$ asks for $p + 1$ linear conditions (@thm:lmm-order-conditions). So there are implicit methods of order $2k$ and explicit methods of order $2k - 1$. For $k = 2$ the explicit one is the method of @prop:lmm-unstable-example, which is useless. This is not an accident.

## The barrier

::: theorem thm:lmm-first-barrier (First Dahlquist barrier) {lean="none: the proof needs a power series at the point 1 and the root condition, and it is long"}
A zero-stable linear $k$-step method has the order
$$ p \le k + 2 \ \text{ if } k \text{ is even} , \qquad p \le k + 1 \ \text{ if } k \text{ is odd} , \qquad p \le k \ \text{ if the method is explicit} . $$
:::

This bound is the **first Dahlquist barrier** [@dahlquist1956]. It halves the order that the counting of coefficients allows. @fig:lmm-barrier compares the two bounds and places the methods of this chapter. The Adams-Bashforth methods reach the explicit bound $p = k$. The $k$-step Adams-Moulton methods have the order $k + 1$, the bound for odd $k$, and the Milne-Simpson method has $k = 2$ and $p = 4$, the bound for even $k$.

::: figure fig:lmm-barrier {fig=c1-lmm-barrier width=0.8}
The highest order $p$ of a $k$-step method against $k$. Without stability the bound is $2k$ (grey dashed). The first Dahlquist barrier for zero-stable methods (black staircase) is $k + 1$ for odd $k$ and $k + 2$ for even $k$, and $k$ for explicit methods (lower line). Dots: Adams-Bashforth and BDF on $p = k$ (BDF up to $k = 6$), Adams-Moulton on $p = k + 1$, Milne-Simpson at $(2, 4)$, and the unstable explicit method of order 3 (hollow ring) above the explicit bound.
:::

## Proof for one and two steps

*One step.* Consistency gives $\rho(\zeta) = \zeta - 1$, so $\alpha = (-1, 1)$. By @eq:lmm-constants, $C_1 = 1 - \beta_0 - \beta_1$, $C_2 = \frac{1}{2} - \beta_1$ and $C_3 = \frac{1}{6} - \frac{1}{2} \beta_1$. Order 2 needs $\beta_1 = \frac{1}{2}$, and then $C_3 = -\frac{1}{12} \ne 0$. So $p \le 2 = k + 1$, and the trapezoidal method reaches it. An explicit method has $\beta_1 = 0$, so $C_2 = \frac{1}{2}$ and $p \le 1$.

*Two steps.* Consistency gives $\rho(1) = 0$, so $\rho(\zeta) = (\zeta - 1)(\zeta - a)$ for a real $a$, and $\alpha = (a, -1 - a, 1)$. The root condition holds if and only if $-1 \le a < 1$. The three conditions $C_1 = C_2 = C_3 = 0$ are linear in $\beta_0, \beta_1, \beta_2$, and their solution is
$$ \beta_2 = \frac{5 + a}{12} , \qquad \beta_1 = \frac{2 (1 - a)}{3} , \qquad \beta_0 = -\frac{1 + 5a}{12} , $$
as one checks by putting it into @eq:lmm-constants. So for each $a$ there is exactly one method of order at least 3. For it
$$ C_4 = \frac{-(1 + a) + 16}{24} - \frac{\beta_1 + 8 \beta_2}{6} = \frac{15 - a}{24} - \frac{16}{24} = -\frac{1 + a}{24} . $$
So the order is 4 if and only if $a = -1$. This is the Milne-Simpson method, and its $C_5 = -\frac{1}{90} \ne 0$. Every zero-stable 2-step method has the order at most 4 $= k + 2$. For an explicit method, $\beta_2 = 0$ forces $a = -5$, and this method is not zero-stable (@exr:lmm-explicit-two). $\square$

## The idea of the general proof

The general proof maps the unit disc to a half-plane. Put $\zeta = (1 + z)/(1 - z)$, which maps $\lvert \zeta \rvert < 1$ to $\operatorname{Re} z < 0$ and $\zeta = 1$ to $z = 0$, and let
$$ r(z) = \Big( \frac{1 - z}{2} \Big)^{k} \rho \Big( \frac{1 + z}{1 - z} \Big) , \qquad s(z) = \Big( \frac{1 - z}{2} \Big)^{k} \sigma \Big( \frac{1 + z}{1 - z} \Big) . $$
Both are polynomials of degree at most $k$. The method has order $p$ if and only if $\rho(e^{h}) - h \sigma(e^{h}) = O(h^{p + 1})$, by @eq:lmm-expansion with $y = e^{t}$, and in the new variable this reads
$$ \frac{r(z)}{\log \frac{1 + z}{1 - z}} - s(z) = O(z^{p}) . $$
Zero-stability puts the roots of $r$ in the closed left half-plane, so all coefficients of $r$ have one sign, and $\rho(1) = 0$ gives $r(0) = 0$. The power series of $z / \log \frac{1 + z}{1 - z}$ is $\frac{1}{2} - \mu_2 z^{2} - \mu_4 z^{4} - \dots$ with all $\mu_{2j} > 0$. The coefficient of $z^{p}$ on the left side is then a sum of terms of one sign, and it cannot vanish for $p$ beyond the barrier [@hairer1993, Section III.3]. The same proof shows that a method of order $k + 2$ has all roots of $\rho$ on the unit circle.

## Methods on the barrier

A method of the highest order $k + 2$ pays with roots on the circle. The Milne-Simpson method has the parasitic root $-1$. On $y' = \lambda y$ the method becomes $\rho(\zeta) - h \lambda \sigma(\zeta)$ in place of $\rho$, and this root moves to about $-1 + h \lambda / 3$. For $\lambda < 0$ it has a size above 1, and the parasitic solution grows like $e^{\lvert \lambda \rvert t/3}$ while the true solution $e^{\lambda t}$ decays. The method is convergent, so on a fixed interval the effect vanishes as $h \to 0$, but on long intervals it takes over. This is called [weak instability]{.idx}. The explicit midpoint rule shows the same (@exr:lmm-leapfrog). Codes do not use such methods for decaying problems.

## The backward differentiation formulas

BDF$k$ has order $k$, below the barrier, and its strength is elsewhere (Chapter 12). But it is zero-stable only for small $k$.

::: proposition prop:lmm-bdf-zero-stable (Zero-stability of BDF) {lean="none: the proof needs the roots of six polynomials for k at most 6 and a different argument for k at least 7, and it is long"}
BDF$k$ is zero-stable for $k \le 6$ and not zero-stable for $k \ge 7$.
:::

::: proof
For $k \le 6$ we compute the roots of $\rho$ from the exact coefficients. The root 1 is simple, and the largest size of the other roots is $\frac{1}{3}$, $0.426$, $0.561$, $0.709$ and $0.863$ for $k = 2, \dots, 6$, with a wide margin to 1 in each case. For $k = 7$ and $8$ the same computation finds roots of the sizes $1.022$ and $1.184$. For all $k \ge 7$ the claim is a theorem of Cryer [@cryer1972].
:::

@fig:lmm-bdf-roots shows the largest parasitic root against $k$. For BDF3, for example, $\rho(\zeta) = (\zeta - 1)(\zeta^{2} - \frac{7}{11} \zeta + \frac{2}{11})$, and the two complex roots have the size $\sqrt{2/11} \approx 0.426$. This is why stiff codes stop at order 5 or 6.

::: figure fig:lmm-bdf-roots {fig=c1-lmm-bdf-roots width=0.75}
The largest size of the roots of $\rho$ other than 1, for BDF1 to BDF8 against the number of steps $k$. The values rise from 0 for BDF1 to $0.863$ for BDF6, and cross the unit circle (dashed) at $k = 7$ with $1.022$; the points for $k = 7$ and $8$ are in the accent colour.
:::

::: check chk:lmm-first-barrier
1. What is the highest order of a zero-stable explicit method with 3 steps, and of an implicit one?
2. Which $a$ in the two-step family above gives the 2-step Adams-Moulton method?
3. Can a zero-stable 3-step method have order 5?
:::
