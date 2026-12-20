---
title: Exercises
---

::: exercise exr:ecff-x3-plus-1-f7 {level=1}
Count the points of $y^2 = x^3 + 1$ over $\mathbb{F}_7$ by listing the cubes in $\mathbb{F}_7$. Find $a_7$.
:::

::: exercise exr:ecff-a5 {level=1}
List the points of $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ and find $a_5$. Check the answer with @eq:ecff-legendre-count.
:::

::: exercise exr:ecff-x3-minus-x-f7 {level=1}
List the 8 points of $y^2 = x^3 - x$ over $\mathbb{F}_7$. Is the curve supersingular over $\mathbb{F}_7$?
:::

::: exercise exr:ecff-lean-nine {level=1 lean=true}
In Lean, prove by `decide` that the set of pairs $(x, y) \in \mathbb{Z}/5 \times \mathbb{Z}/5$ with $y^2 = x^3 + x + 1$ has 8 elements. With $O$ the curve has 9 points over $\mathbb{F}_5$.
:::

::: exercise exr:ecff-no-twenty {level=1}
Show that no elliptic curve over $\mathbb{F}_{11}$ has 20 points. Which counts does Hasse's bound allow?
:::

::: exercise exr:ecff-char-two {level=1}
The curve $y^2 + y = x^3$ has discriminant $-27$, so it is an elliptic curve over $\mathbb{F}_2$. Count its points over $\mathbb{F}_2$, decide whether it is supersingular, and find $\#E(\mathbb{F}_4)$ by @thm:ecff-extension-count.
:::

::: exercise exr:ecff-group-x3-plus-2 {level=2}
On $y^2 = x^3 + 2$ over $\mathbb{F}_7$ let $P = (0, 3)$. (a) Compute $2P$ by the tangent formula, and deduce $3P = O$. (b) Show that $Q = (3, 1)$ also satisfies $3Q = O$, and that $Q$ is not a multiple of $P$. (c) Deduce $E(\mathbb{F}_7) \cong \mathbb{Z}/3 \times \mathbb{Z}/3$ without computing the orders of the other points.
:::

::: exercise exr:ecff-extension-2x-plus-1 {level=2}
The curve $y^2 = x^3 + 2x + 1$ has 7 points over $\mathbb{F}_5$. Find its trace, the roots $\alpha$ and $\bar{\alpha}$, and $\#E(\mathbb{F}_{25})$ and $\#E(\mathbb{F}_{125})$.
:::

::: exercise exr:ecff-order-0-1 {level=2}
Run @alg:ecff-order for $P = (0, 1)$ on $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$. You may use $2P = (76, 62)$, $3P = (72, 5)$, $7P = (28, 8)$, $21P = O$ and $82P = -2P$. Give $M$ after step 5, the checks of step 7, and the order of $P$.
:::

::: exercise exr:ecff-all-f5 {level=2}
Count the points of $y^2 = x^3 + ax + b$ over $\mathbb{F}_5$ for all 25 pairs $(a, b)$. Which pairs are not elliptic curves? Which counts occur, and does every count allowed by Hasse's bound occur, as @thm:ecff-deuring predicts?
:::

::: exercise exr:ecff-37a-compute {level=2 compute=true}
Run `Traces` from `examples/T4/ecfp` on $y^2 + y = x^3 - x$ for every prime $p < 10^5$ other than 37. Check $|a_p| \le 2\sqrt{p}$ at each $p$. Give the largest and the smallest value of $a_p/(2\sqrt{p})$, the number of $p$ with $a_p = 0$, and the counts in ten bins of width $0.2$ on $[-1, 1]$. Compare the counts with the semicircle of @fig:ecff-sato-tate.
:::

::: exercise exr:ecff-degree-form {level=3}
Let $E$ be an elliptic curve over $\mathbb{F}_q$ with trace $a$. (a) Show that $\deg(r\varphi - s) = qr^2 - ars + s^2$ for all integers $r$ and $s$. (b) Deduce that $qx^2 - axy + y^2 \ge 0$ for all real $x$ and $y$. (c) Deduce Hasse's bound from (b), without @eq:ecff-cauchy-schwarz.
:::

::: exercise exr:ecff-families {level=3}
(a) Let $p \equiv 3 \pmod 4$ and $A \in \mathbb{F}_p$ with $A \ne 0$. Show that $y^2 = x^3 + Ax$ has $p + 1$ points over $\mathbb{F}_p$. (b) Let $p \equiv 2 \pmod 3$ with $p \ge 5$, and $B \in \mathbb{F}_p$ with $B \ne 0$. Show that $y^2 = x^3 + B$ has $p + 1$ points over $\mathbb{F}_p$.
:::

::: exercise exr:ecff-fp2-torsion {level=3}
Let $p \equiv 3 \pmod 4$ and $E : y^2 = x^3 - x$ over $\mathbb{F}_p$. Show that $\varphi^2 = -p$, that $E(\mathbb{F}_{p^2}) = E[p + 1]$, and that $E(\mathbb{F}_{p^2}) \cong \mathbb{Z}/(p + 1) \times \mathbb{Z}/(p + 1)$. Check the count for $p = 7$.
:::

::: exercise exr:ecff-fp-structure {level=3}
Let $p \equiv 3 \pmod 4$ and $E : y^2 = x^3 - x$ over $\mathbb{F}_p$. Show that $E(\mathbb{F}_p) \cong \mathbb{Z}/2 \times \mathbb{Z}/\tfrac{p + 1}{2}$. Use @thm:ecff-structure and the points of order 2.
:::

::: exercise exr:ecff-supersingular-counts {level=3}
Let $p \ge 5$ and let $E$ be a supersingular curve over $\mathbb{F}_p$. Find $\#E(\mathbb{F}_{p^n})$ for odd $n$ and for even $n$. Show that $E(\mathbb{F}_{p^n})$ meets Hasse's bound over $\mathbb{F}_{p^n}$ with equality exactly when $n$ is even.
:::

::: exercise exr:ecff-hasse1936 {level=4 source=hasse1936}
Hasse stated his theorem as the Riemann hypothesis for the zeta function [@hasse1936]. This exercise shows that a weak bound over all extensions gives the full one. Let $E$ be an elliptic curve over $\mathbb{F}_q$ with trace $a$, and let $\alpha$, $\beta$ be the roots of $T^2 - aT + q$, without using Hasse's bound. Suppose that some constant $C$ gives $|\#E(\mathbb{F}_{q^n}) - q^n - 1| \le Cq^{n/2}$ for all $n \ge 1$. (a) Show that the series $\sum_{n \ge 1} (\alpha^n + \beta^n) T^n$ converges for complex $|T| < q^{-1/2}$. (b) Show that it equals $\alpha T/(1 - \alpha T) + \beta T/(1 - \beta T)$ there, and deduce $|\alpha|, |\beta| \le \sqrt{q}$. (c) Deduce $|\alpha| = |\beta| = \sqrt{q}$ and $a^2 \le 4q$.
:::

::: exercise exr:ecff-deuring1941 {level=4 source=deuring1941}
Deuring's paper [@deuring1941] studies supersingular curves at length. This exercise gives a test for them that needs no counting. Let $p \ge 5$, $E : y^2 = f(x)$ with $f = x^3 + ax + b$ over $\mathbb{F}_p$, and let $c$ be the coefficient of $x^{p-1}$ in $f^{(p-1)/2}$. (a) Show that $\sum_{x \in \mathbb{F}_p} x^k$ is $-1$ if $k \ge 1$ and $(p - 1) \mid k$, and 0 for the other $k \ge 1$. (b) Show that $a_p \equiv c \pmod p$, so $E$ is supersingular exactly when $c = 0$. (c) Use (b) to prove @prop:ecff-x3-minus-x again, and to find $a_{13}$ modulo 13 for $y^2 = x^3 - x$.
:::
