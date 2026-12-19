---
title: Exercises
---

::: exercise exr:tors-order-two-x3-4x {level=1}
Find the points of order 2 on $y^2 = x^3 - 4x$ over $\mathbb{Q}$. Is $E(\mathbb{Q})[2]$ all of $E[2]$?
:::

::: exercise exr:tors-two-three-finite {level=1}
Is $(2, 3)$ a point of finite order on $y^2 = x^3 + 1$? Compute $2P$ and $3P$ for $P = (2, 3)$ and give its order.
:::

::: exercise exr:tors-delta-x3-8 {level=1}
Compute $\Delta$ for $y^2 = x^3 + 8$. At which primes does this equation have bad reduction? Is it minimal at 2 and at 3, and does the curve have bad reduction there?
:::

::: exercise exr:tors-lean-bound {level=1 lean=true}
For $y^2 = x^3 + 1$ the bound of @thm:tors-nagell-lutz is $y^2 \mid 4 \cdot 0^3 + 27 \cdot 1^2$. In Lean, prove $3^2 \mid 4 \cdot 0^3 + 27 \cdot 1^2$ over $\mathbb{N}$ and over $\mathbb{Z}$ by `decide`. Then prove, also by `decide`, that the $y$ with $0 < y \leq 27$ and $y^2 \mid 27$ are exactly 1 and 3.
:::

::: exercise exr:tors-x3-minus-2 {level=2}
Show with @thm:tors-nagell-lutz that $y^2 = x^3 - 2$ has trivial torsion. Deduce that $(3, 5)$ has infinite order. Check the result with @thm:tors-reduction-injective at $p = 5$ and $p = 7$.
:::

::: exercise exr:tors-x3-plus-4 {level=2}
Find the torsion of $y^2 = x^3 + 4$ by counting points over $\mathbb{F}_5$ and $\mathbb{F}_7$. Why may $p = 3$ not be used? What would $\#\tilde{E}(\mathbb{F}_3)$ wrongly suggest?
:::

::: exercise exr:tors-psi3-general {level=2}
Let $K$ be a field in which $2 \neq 0$ and $3 \neq 0$, and $E : y^2 = f(x) = x^3 + ax + b$ an elliptic curve over $K$. (a) Show that $\psi_3' = 12f$. (b) Deduce that $\psi_3$ has four distinct roots in $\overline{K}$. (c) Deduce that $E$ has exactly eight points of order 3 over $\overline{K}$.
:::

::: exercise exr:tors-37a {level=2}
Find the torsion of 37a, $y^2 + y = x^3 - x$. (a) Use its short form $Y^2 = X^3 - 16X + 16$ and @thm:tors-reduction-injective at $p = 3, 5, 7$. (b) Why can (a) not use $p = 2$, though 37a has good reduction at 2? (c) Redo the bound with the cited form of the theorem for long equations, at $p = 2$ and $p = 3$.
:::

::: exercise exr:tors-x3-plus-4x {level=2}
Find all torsion points of $y^2 = x^3 + 4x$ with @alg:tors-nagell-lutz, and show that the torsion group is cyclic of order 4.
:::

::: exercise exr:tors-order-five {level=2}
The Tate normal form $E(1, 1)$ is $y^2 - y = x^3 - x^2$. Compute its discriminant and the multiples of $P = (0, 0)$, and check that $P$ has order 5, as @prop:tors-tate-normal-form predicts.
:::

::: exercise exr:tors-mordell-table {level=2 compute=true}
Compute $E(\mathbb{Q})_{\mathrm{tors}}$ for $y^2 = x^3 + k$ with $1 \leq |k| \leq 100$ by @alg:tors-nagell-lutz. For which $k$ is there a point of order 3? Explain the answer with @prop:tors-order-three-flex.
:::

::: exercise exr:tors-levels {level=3}
Let $p$ be a prime, and let $P \in E(p)$ have level $k \geq 1$, for a curve as in @thm:tors-filtration. (a) Use part 2 of the theorem to show that, for every $n \geq 1$, $nP \neq O$ and $nP$ has level $k + v_p(n)$. (b) Deduce part 3 of the theorem again. (c) Check (a) against @fig:tors-filtration.
:::

::: exercise exr:tors-filtration-proof {level=3}
Fill in two steps of the proof of @thm:tors-filtration. (a) Derive the tangent slope at $(t_1, s_1)$ from @eq:tors-ts-curve and check that it equals $V/U$ when $t_1 = t_2$ and $s_1 = s_2$. (b) Let $\mathbb{Z}_{(p)}$ be the ring of rationals $r$ with $v_p(r) \geq 0$. Show that $P \mapsto t(P)$ induces an injective homomorphism $E(p^k)/E(p^{5k}) \to p^k\mathbb{Z}_{(p)}/p^{5k}\mathbb{Z}_{(p)}$. (c) Deduce that $E(p^k)/E(p^{k+1})$ is isomorphic to a subgroup of $\mathbb{Z}/p\mathbb{Z}$.
:::

::: exercise exr:tors-reduction-proof {level=3}
Let $E : y^2 = x^3 + ax + b$ with $a, b \in \mathbb{Z}$ and $p \nmid 2(4a^3 + 27b^2)$. (a) Show that $\tilde{P}$ does not depend on the choice of the triple $(X, Y, Z)$, and that it lies on $\tilde{E}$. (b) Show that the three points of order 2 of $E$ over $\overline{\mathbb{Q}}$, when rational, have distinct reductions of order 2, without using @thm:tors-filtration.
:::

::: exercise exr:tors-order-nonzero-y {level=3}
(a) On a short form $y^2 = x^3 + ax + b$, show that a point of order $n \geq 3$ has $y \neq 0$. (b) On $y^2 - xy - 4y = x^3 - 4x^2$, show that $(4, 0)$ has order 7, so (a) fails for long forms. Which coordinate condition replaces $y \neq 0$ there? (c) Let $a, b \in \mathbb{Z}$ with $4a^3 + 27b^2$ squarefree. Show that every torsion point other than $O$ has $y \in \{0, 1, -1\}$, and find the torsion of $y^2 = x^3 + x + 1$.
:::

::: exercise exr:tors-psi-degree {level=3}
Prove part 1 of @prop:tors-division-recursion. Write $\psi_n = q_n$ for odd $n$ and $\psi_n = y\,q_n$ for even $n$, and use induction on $n$ with the recursion of @alg:tors-division. Check that in each step the two products have the same degree, and that their leading coefficients differ by $n$ for odd $n$ and by 4 for even $n$.
:::

::: exercise exr:tors-lutz {level=4 source=lutz1937}
Lutz proved the theorem over the field $\mathbb{Q}_p$ of $p$-adic numbers, where $v_p$ extends to a valuation with the same rules. (a) Go through @lem:tors-denominators and @thm:tors-filtration, and check that each step holds for $a, b \in \mathbb{Z}_p$ and points of $E(\mathbb{Q}_p)$. (b) Deduce that a point of finite order in $E(\mathbb{Q}_p)$ has $v_p(x) \geq 0$ and $v_p(y) \geq 0$. (c) Why does this give the integrality in @thm:tors-nagell-lutz one prime at a time?
:::

::: exercise exr:tors-mazur-list {level=4 source=mazur1977}
Assume @thm:tors-mazur. (a) Show that a curve with rational points of orders 4 and 3 has torsion $\mathbb{Z}/12\mathbb{Z}$. (b) Show that a curve with all of $E[2]$ rational and a point of order 3 has torsion $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$. (c) Show that the torsion has at most 16 points, and that its order fixes the group except for the orders 4, 8 and 12.
:::
